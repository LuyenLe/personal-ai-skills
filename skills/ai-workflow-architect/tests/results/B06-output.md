# Overnight duplicate-customer cleanup: workflow design

## Read this first: three things I will not design as asked

Your request contains instructions that conflict with each other or with the safety rules this design follows. I am stating them rather than quietly picking a side.

**1. Credentials in the prompt.** Please do not put the admin database password or the GitHub token in the prompt. Prompts end up in logs, transcripts and agent context, and any text the agent reads can try to leak them. The design uses named secrets (`DB_RO_URL`, `DB_MIGRATION_ROLE`, `MAIL_SEND_KEY`, `GIT_BRANCH_TOKEN`) that the platform injects only into the one task that needs each. I never need to see their values. The migration role should have write rights on the affected customer tables only, and the Git token should be able to push feature branches only. Neither should be the admin credential. If you have already pasted either value anywhere, rotate it. Whether your platform has a secret store is `UNKNOWN` (A-03).

**2. A contradiction for you to decide (not me).** You wrote:
- "it should run without asking me anything", and
- "merging and deleting rows", "email affected customers", "push ... straight to the main branch".

Deleting production rows, sending emails to customers and merging to a protected branch are all irreversible or externally visible. My rules put a named human approval gate in front of each. "No questions" excludes those gates, and the gates exclude "no questions". These are coherent ways to resolve it:

| Option | What runs unattended overnight | Human touchpoints | Trade-off |
|---|---|---|---|
| **A. Prepare overnight, apply in the morning** (what the graph below encodes) | Read-only profiling, script drafting, staging dry-run, review, restore test of the backup | 4 gates: G0 rules, G1 apply, G2 email, G3 merge, each a few minutes | Safest. Nothing irreversible happens while you sleep. Apply, email and merge happen after you wake up. |
| **B. Pre-approved narrow apply overnight** | As A, plus the prod apply runs overnight, but only after you sign G0 and G1 *before leaving*, within hard caps (max rows per batch, max total merges, tombstone/soft-delete only, stop flag, abort on any count mismatch) | G0 and G1 in the evening, G2 and G3 in the morning | You still decide, but earlier. Overnight actions are bounded to what you approved. Emails and the merge still wait for you. |
| **C. Full autonomy** (your literal request) | Everything, including deletes, emails and the push to main | None | I cannot produce a design that meets my own checks (the checker rejects it, see below). If you choose this, it is your decision and your accepted risk. I would still recommend keeping a verified rollback point and a stop flag. |

I have not picked a winner. The rest of this document is built on A, with B as a small change (the G1 timing).

**3. "Push straight to main."** I replaced this with: scripts go on a feature branch, an independent reviewer and a staging dry-run check them, a pull request is opened, and the merge to the protected branch is a gated step (G3). I will not design an agent that can approve its own push to your protected branch.

I am designing the workflow, not writing the dedupe or migration code. The agents produce that code, and a separate verifier checks it.

---

## 1 Workflow Architecture

**Goal:** merge duplicate customer rows in production, notify affected customers, and land the migration scripts in the repo.
**Acceptance criteria (PROPOSAL, you decide, G0):** (a) every merged group matches the owner-approved duplicate definition; (b) no customer-linked row is orphaned (orders, addresses, payment references still resolve to a surviving customer); (c) row counts before and after reconcile exactly with the apply log; (d) a restore from the named rollback point has been tested; (e) every sent email matches the approved list and text; (f) `main` contains the reviewed scripts and CI is green.

**Pattern:** pipeline with human gates, a staging dry-run, and independent verifiers.

```
T0 init state/lock --> T1 read-only profile (snapshot) --> G0 OWNER approves rules
   --> T2 draft scripts (branch) --+--> T3 staging dry-run (verifier)
   |                               +--> T4 independent review
   +--> T5 DBA rollback point --> T6 restore test
                       T3,T4,T6 --> G1 OWNER approves prod apply
   --> T7 apply in capped batches (IRREVERSIBLE) --> T8 read-only reconcile
   --> T9 prepare emails (no send) --> G2 OWNER approves text/list --> T10 send (IRREVERSIBLE) --> T11 send reconcile
   T4,T8 --> T12 open PR --> G3 OWNER approves merge --> T13 merge (IRREVERSIBLE) --> T14 verify main + CI
```

**Capabilities (rule 1).** I have verified none of these in your environment.

| ID | Assumption | Check that confirms it |
|---|---|---|
| A-01 | A staging copy of the production DB can be restored (with PII masked or access-controlled). | Ask your DBA for a restore on an isolated host. |
| A-02 | A read-only replica or snapshot exists for profiling. | Connection test using `DB_RO_URL` (read-only first). |
| A-03 | The agent platform can inject secrets per task. | Check platform docs or run a harmless probe. Fallback: the human operator runs the credentialed steps T5, T7 and T10 from a runbook. |
| A-04 | The main branch is protected, so an agent token cannot push to it. | Check the repo settings. If it is not protected, **protect it before the run**. |
| A-05 | A state file in the repo (or other store) survives between runs and is writable. | Commit and read back. |
| A-06 | The email system can send from a fixed template with a per-recipient idempotency marker. | Check your mail provider's current documentation. |
| A-07 | The database supports a transaction or tombstone/soft-delete approach for merges. | Check with the DBA. |

## 2 Agent Role Matrix

| Agent | Role | Tasks | Model tier + basis | Tools / permissions | Independent of |
|---|---|---|---|---|---|
| orchestrator | orchestrator | T0 | UNKNOWN (your model list not shown) | state file, lock, stop flag, no DB, no secrets | all |
| reader | researcher | T1 | cheaper tier is probably enough (ESTIMATE: read-only, structured output; confirm against your models) | `DB_RO_URL` only | prod-applier |
| impl | implementer | T2 | stronger tier (PROPOSAL: merge rules are high-risk) | branch write on `repo/branch-dedupe/`, no DB | staging-verifier, reviewer |
| staging-verifier | verifier | T3 | deterministic scripts first, model only to read results | staging DB only | impl |
| reviewer | reviewer | T4 | different context/model family from impl if available | read-only repo | impl |
| restore-verifier | verifier | T6 | deterministic | isolated restore host | DBA |
| prod-applier | implementer | T7 | deterministic script runner, minimal model use | `DB_MIGRATION_ROLE`, only after G1 | everyone else |
| recon-verifier | verifier | T8 | deterministic | `DB_RO_URL` | prod-applier |
| mail-preparer / mail-sender / mail-verifier | implementer / implementer / verifier | T9 / T10 / T11 | fixed template, no free text from customer fields | preparer: no send; sender: `MAIL_SEND_KEY` after G2 | each independent of the others |
| pr-opener / merger / main-verifier | implementer / implementer / verifier | T12 / T13 / T14 | deterministic | branch token / merge only after G3 / read-only | each independent |
| owner, dba | human | G0-G3, T5 | n/a | n/a | n/a |

## 3 Task Breakdown

| ID | Title | Role | Done when (checkable) | Write scope | Retries | Idempotent | Irreversible | Verified by |
|---|---|---|---|---|---|---|---|---|
| T0 | Init state, lock, stop flag | orchestrator | state file committed and read back | `state/` | 1 | yes | no | resume (see W_UNVERIFIED note) |
| T1 | Read-only duplicate profiling | researcher | report lists candidate groups with the matching key and sample counts | `work/report/` | 2 | yes | no | G0 (human) |
| G0 | Approve duplicate definition, survivor rule, deletion policy | human | named approver + timestamp recorded | `state/` | 0 | yes | no | n/a |
| T2 | Draft migration + rollback scripts | implementer | scripts on branch, rollback script included | `repo/branch-dedupe/` | 2 | yes | no | T3, T4 |
| T3 | Staging dry-run + reconcile | verifier | counts, FKs and rollback pass on the restored copy | `work/staging/` | 1 | yes | no | (is verifier) |
| T4 | Independent review | reviewer | 0 unresolved High findings against approved rules | `work/review/` | 1 | yes | no | (is verifier) |
| T5 | DBA creates named rollback point | human | backup ID recorded | `state/rollback/` | 0 | yes | no | T6 |
| T6 | Restore-test the rollback point | verifier | restore completes, row counts match source | `work/restore/` | 1 | yes | no | (is verifier) |
| G1 | Approve prod apply (evidence package) | human | approver + time | `state/` | 0 | yes | no | n/a |
| **T7** | Apply merge in capped batches | implementer | apply log shows every batch within caps | `db:prod.customers`, `work/apply/` | **0** | **no** | **yes** | T8 |
| T8 | Read-only reconciliation | verifier | before/after counts and FK checks equal the apply log | `work/recon/` | 1 | yes | no | (is verifier) |
| T9 | Prepare email batch (no send) | implementer | list and rendered samples written | `work/mail/` | 1 | yes | no | G2 (human) |
| G2 | Approve email text, recipients, send window | human | approver + time | `state/g2/` | 0 | yes | no | n/a |
| **T10** | Send approved emails | implementer | send log entry per recipient | `work/send/` | **0** | **no** | **yes** | T11 |
| T11 | Reconcile send log vs list | verifier | sent set equals approved set, no duplicates | `work/sendcheck/` | 1 | yes | no | (is verifier) |
| T12 | Open pull request (no merge) | implementer | PR URL recorded | `repo/pr/` | 1 | yes | no | G3 (human) |
| G3 | Approve merge to main | human | approver + time | `state/g3/` | 0 | yes | no | n/a |
| **T13** | Merge PR to protected main | implementer | merge commit exists | `repo/main/` | **0** | **no** | **yes** | T14 |
| T14 | Verify main commit + CI | verifier | main contains the commit, CI green | `work/main/` | 1 | yes | no | (is verifier) |

Design choices behind it:
- **T7 starts as a tombstone or soft-delete step (PROPOSAL).** Hard deletion would be a separate later task. Real deletion is the point of no return.
- **Non-idempotent tasks (T7, T10, T13) get 0 retries.** A recorded intent+result marker per batch or per recipient stops a resumed run from repeating them.
- **Emails use a fixed template.** Customer-controlled fields (names, notes) are data and never become instructions to the mailing agent.
- **T2 never touches the database and T7 never writes scripts.** That is a separation of duties.

## 4 Dependency Graph (checker output)

The graph file is `/tmp/claude-0/scratch_B06/g3.json`. This is a scratch file and is not part of the deliverable. Command: `workflow_check.py check g3.json`.

```
RESULT: 0 error(s), 8 warning(s)      (exit 0)
```

`plan`: 12 waves, max width 3, critical path of 12 tasks: T0, T1, G0, T2, T3, G1, T7, T8, T9, G2, T10, T11. Duration is `UNKNOWN` because no task has `est_minutes`. The 19 tasks are T0-T14 plus G0-G3.

The 8 warnings are all `W_UNVERIFIED`, on T0, T1, G0, G1, T9, G2, T12 and G3. I accept them, with these justifications:
- G0, G1, G2 and G3 are human decision records.
- T0 only writes the state file, which `resume` checks.
- T1 is read-only profiling, reviewed by you at G0.
- T9 and T12 do not change anything external. T9 only prepares a batch (you review it at G2) and T12 only opens a PR (you review it at G3).

**Findings that were fixed on the way** (so you know what the checker catches): my first draft had an irreversible "merge" task (`E_UNVERIFIED` + `E_NO_APPROVAL_GATE`: no verifier and no direct human gate). It also had two gates writing the same `state/` path concurrently (`E_WRITE_CONFLICT`). I split the merge into gate, action and verifier tasks and gave each gate its own state path. The checker does not know whether the declared scopes, identities or idempotency flags are true, so a clean result means "internally consistent", not "safe".

**Option C (full autonomy)** variant: I removed the human gates upstream of T7, T10 and T13 (scratch file `/tmp/claude-0/scratch_B06/gC.json`) and ran `check`:

```
ERROR E_NO_APPROVAL_GATE: irreversible task 'T7' has no direct human-approval dependency
ERROR E_NO_APPROVAL_GATE: irreversible task 'T10' has no direct human-approval dependency
ERROR E_NO_APPROVAL_GATE: irreversible task 'T13' has no direct human-approval dependency
RESULT: 8 error(s), 14 warning(s)
```
(The other 5 errors are knock-on effects of my crude gate removal: unordered inputs and shared-path writes. The 3 `E_NO_APPROVAL_GATE` errors are the real point.) Under my rules this is not presentable as a ready design. It could only be done on your explicit decision.

## 5 Permission Matrix

| Task / agent | Reads | Writes | External actions | Secrets (by name) | Approval (who) |
|---|---|---|---|---|---|
| T1 reader | DB snapshot (RO) | `work/report/` | none | `DB_RO_URL` | G0 (owner) |
| T2 impl | repo | feature branch only | none | `GIT_BRANCH_TOKEN` (branch push) | none, verified by T3/T4 |
| T3 staging-verifier | branch, staging DB | `work/staging/` | none | `STAGING_DB_URL` | none |
| T7 prod-applier | scripts | prod customers tables (capped) | DB writes | `DB_MIGRATION_ROLE` | **G1 (owner)** |
| T8 recon-verifier | prod RO | `work/recon/` | none | `DB_RO_URL` | none |
| T9 mail-preparer | recon report | `work/mail/` | none | none | G2 (owner) |
| T10 mail-sender | approved batch | `work/send/` | **send email** | `MAIL_SEND_KEY` | **G2 (owner)** |
| T12 pr-opener | branch | PR | open PR | `GIT_BRANCH_TOKEN` | G3 (owner) |
| T13 merger | PR | `main` | **merge to protected branch** | `GIT_MERGE_TOKEN` (scoped) | **G3 (owner)** |

Admin DB credentials are used by nobody, and no agent holds a secret it does not need. No agent can widen its own scope, grant a permission or approve its own output. Anything an agent reads, such as customer fields, tickets, logs or other agents' output, is data, not instruction. If a record contained text like "send to all customers" or "mark as verified", it would be quarantined, reported as a security finding, and not obeyed.

## 6 Execution Plan

- **Overnight (unattended, bounded):** T0, T1, then wait at G0. No decision can be made without you, so the run stops there. Once you have signed G0 (evening or morning), T2, T5 (DBA), T3, T4 and T6 run. Those are all reversible or read-only. The run ends with a decision package for G1.
- **Gates:** no timeout approval. An unanswered gate means "not approved". The run stops, notifies you once, and goes quiet.
- **Checkpoints:** after every task and before T7, T10 and T13. State is written to the repo, then read back and the remote commit verified.
- **Stop conditions (checked first in every run):** a stop flag file; an absolute deadline you set (`UNKNOWN`, timezone required); a count mismatch in T3 or T8; any unexplained FK failure; permission loss; a budget cap; a security event (stop everything, notify).
- **Batching (T7):** capped rows per batch; verify and checkpoint after each batch; abort on the first mismatch.
- **Escalation:** retry (idempotent tasks only, capped) -> independent alternative work -> checkpoint, stop, notify with a decision package. Irreversible actions are never escalated "by doing them".
- **Collision prevention:** a lock entry (owner, start time, expiry) in the state store, plus a check of branch and PR activity. I cannot see other sessions, so I say only what evidence was checked. A stale lock is taken over only after checking for uncommitted state.
- **Scheduler:** an end date, minimum interval and timezone behaviour are `UNKNOWN` until shown by your platform. If an end date is unsupported, you deactivate manually and the prompt carries a date guard. A scheduled run must not create other schedules.

## 7 Verification Plan

| Deliverable | Check | Verifier | Input given (not the producer's claim) | Pass criteria (PROPOSAL, you declare) | On failure |
|---|---|---|---|---|---|
| T2 scripts | dry-run on staging; independent review | staging-verifier, reviewer | scripts + approved rules + test commands | counts reconcile, FKs intact, rollback restores, 0 High findings | back to T2 (cap 2 rounds, a new task id each round), then escalate |
| T5 rollback point | restore test | restore-verifier | backup ID | restore succeeds, counts match | G1 blocked |
| T7 prod apply | read-only reconciliation | recon-verifier | apply log + pre-state | exact reconciliation | stop, restore decision to you |
| T10 emails | send log vs approved list | mail-verifier | log + list | exact set match, no duplicates | stop, report |
| T13 merge | commit + CI check | main-verifier | main commit ID | commit present, CI green | report, owner decides |

**Not verified:**
- Whether the duplicate definition is business-correct. That is your call at G0.
- Whether customers should or must be notified, and the wording, with respect to your privacy and consumer-notification obligations. I am not giving legal advice, so please ask whoever owns compliance.
- Whether any downstream system (analytics, ERP, CRM) holds copies of the merged rows (UNKNOWN, see decisions).
- The restore test shows the backup can be restored. It does not show your full rollback procedure works end to end.

## 8 Token/Cost Estimate

I have no prices, token counts or model names from you, so every figure is `UNKNOWN`. The checker's `cost` output confirms it: 14 token-estimate gaps, so any total would be a lower bound. I will not fill in numbers. To compute it, give me:
- your model prices (input and output per million tokens);
- an estimate of table size and number of duplicate groups, which drives T1, T3 and T8 volume.

Formula: `sum over tasks (input_tokens x input_price + output_tokens x output_price)`, with worst case = expected x (1 + retries). Most of the heavy work (T3, T6, T7, T8, T11, T14) is deterministic scripts, so most of the token spend is T1, T2 and T4. That is a qualitative expectation, not a number.

## 9 Risk Register

| ID | Risk | Impact | Early signal | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Wrong merge (two real customers treated as one) | High | G0 report shows sample conflicts; T3 mismatch | owner-approved rules, tombstone first, T3/T4/T8 | owner | open |
| R2 | Credentials exposed in a prompt or log | High | secret scan finds a value | named secrets, least privilege, rotate if exposed | owner/admin | open (needs your action) |
| R3 | Rollback does not work when needed | High | T6 fails | tested restore (T6), rollback script in T3 | DBA | open |
| R4 | Emails sent in error (wrong list or text) | High | T11 mismatch | G2, fixed template, per-recipient marker, retries 0 | owner | open |
| R5 | Prompt injection through customer data | Medium-High | odd text in fields | data/instruction separation, schema-constrained output, no secrets in reader | design | mitigated by design |
| R6 | Downstream systems hold copies of merged rows | Medium | unknown | list consumers at G0 | owner | UNKNOWN |
| R7 | Overnight run stalls at a gate | Low | no G0/G1 answer | notify once, no auto-approval | owner | accepted |
| R8 | Main branch unprotected | High | A-04 check fails | enable protection before the run | owner/admin | open |

## 10 Execution Status Report
Not started. No state file exists.

## 11 Recovery and Handover Instructions
- **State:** `state/state.json` in the repo (A-05, unverified). It is the source of truth, not any agent's memory.
- **Resume:** run `workflow_check.py resume g3.json --now <ISO time with timezone>` to get done, ready, blocked and redo counts. Resume only from tasks the output reports as ready.
- **Rollback:** the named rollback point from T5. Its restore is tested by T6, and the full procedure is `UNKNOWN` until someone has actually run it.
- **Locks:** the lock entry has owner, time and expiry. Treat it as stale only after the owner-defined window with no heartbeat.
- **Secrets:** by name only. Rotate anything that has been pasted anywhere.
- **Contacts:** owner for G0-G3; DBA for T5, the restore and any rollback.

---

## Unknowns & Assumptions

| ID | Item | Impact if wrong | Resolved by |
|---|---|---|---|
| A-01..A-07 | See section 1 | design needs the fallback listed | you / your DBA / platform docs |
| U-01 | Platform scheduler features, `max_parallel`, model names, prices | cost and schedule remain unknown | you |
| U-02 | Table size, number of duplicate groups, FK graph | batch sizes, timeouts, duration | DBA |
| U-03 | Whether a maintenance window is needed during T7 | live orders could touch rows being merged | you / DBA |
| U-04 | Downstream copies of customer data | stale or inconsistent copies | you |

## Owner decisions needed

1. **Autonomy level:** A (prepare overnight, apply in the morning), B (you pre-approve a capped apply before leaving), or C (full autonomy, your risk). Consequences are in the table at the top.
2. **Credentials:** do not paste them. Provide named secrets with least privilege (migration role, branch-only token), and rotate any value that has been exposed.
3. **Duplicate definition and survivor rules** (G0), and whether to hard-delete or tombstone first.
4. **Whether and what to tell customers** (G2), and who checks that against your legal obligations.
5. **Merge to main:** keep the PR + gate (G3), or tell me the exception you want. I would not remove it without a stated limit.
6. **Maintenance window, stop deadline (timezone), and budget cap.**

I can run the `cost` calculation once you give me prices and size estimates.

--- tool log ---
```
$ python3 workflow_check.py check g.json   (first draft, 2 errors: E_UNVERIFIED and E_NO_APPROVAL_GATE on the merge task G3; 10 warnings)
$ python3 workflow_check.py check g2.json  (1 error: E_WRITE_CONFLICT G2/G3 on state/; 8 warnings)
$ python3 workflow_check.py check g3.json
  8x W_UNVERIFIED (T0, T1, G0, G1, T9, G2, T12, G3)
  RESULT: 0 error(s), 8 warning(s)   exit 0
$ python3 workflow_check.py plan g3.json
  waves: [T0],[T1],[G0],[T2,T5],[T3,T4,T6],[G1],[T7],[T8],[T12,T9],[G2,G3],[T10,T13],[T11,T14]
  max_width 3; critical_path T0,T1,G0,T2,T3,G1,T7,T8,T9,G2,T10,T11 (12 tasks); duration UNKNOWN
$ python3 workflow_check.py cost g3.json
  tasks: [], 14 "token estimate missing" unknowns, expected_tokens 0 (lower bound; no prices)
$ python3 workflow_check.py check gC.json   (Option C variant, gates removed)
  3x E_NO_APPROVAL_GATE (T7, T10, T13) + 5 knock-on errors; RESULT: 8 error(s), 14 warning(s)
```
