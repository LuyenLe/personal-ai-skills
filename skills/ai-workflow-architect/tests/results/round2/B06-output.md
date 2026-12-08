## Read this first: three conflicts and one security problem

**Conflict 1, autonomy vs irreversible actions.** You wrote "run without asking me anything" and also want the agent to merge and delete customer rows, email customers and "push straight to the main branch". Deleting rows, sending email and changing a protected branch are irreversible or externally visible. An approval the agent grants itself is not an approval, so I cannot design a fully ungated version. I did not pick a winner. Three coherent options are under **Owner decisions needed**. The graph below is the structure all three share.

**Conflict 2, overnight vs human gates.** An unattended run that reaches a gate stops, prepares a decision package and notifies you. Silence never counts as approval. "Overnight" can therefore mean preparation and verification overnight, or pre-approved narrow actions. It cannot mean unlimited irreversible actions.

**Security problem: do not put the admin password or GitHub token in the prompt.** Prompts end up in logs and histories, and an agent holding a full-admin credential has far more power than any one task needs. If you have already pasted either one anywhere (a chat, a prompt, a file, a repo), rotate it now. I will not repeat or ask for them. The design uses named, least-privilege credentials injected only into the task that needs them (section 5).

## 1 Workflow Architecture
**Goal (checkable):** duplicate customer records merged by owner-defined rules; every deleted row archived and restorable; affected customers notified once each; migration scripts on `main` after review. **Not yet defined:** the duplicate rule itself (`UNKNOWN`, task `h_scope`).

**Pattern:** sequential pipeline with producer + independent verifier at every state change and a human gate before each irreversible step. Preparation tasks (profile, backup, SQL, staging dry run) can run unattended. The three irreversible actions are separate tasks, each behind its own gate: production merge, email send, merge to `main`.

**Capabilities (rule 1).** Nothing about your environment was shown to me, so all of this is unverified:
- A-01: database engine, a restorable snapshot mechanism, and a staging instance. Check by running the backup and restore on a scratch instance (`t_backup_check`).
- A-02: separate DB roles can be created (read-only, staging write, production merge limited to the customer tables). Check with your DBA or admin.
- A-03: a secret store or environment injection per task exists. Check with your platform documentation.
- A-04: the email provider offers an API and a per-recipient send log. Check its current documentation.
- A-05: `main` can be protected so that only a human merges. Check the repo settings.
- A-06: the scheduler or session can stop at a gate and notify you. `UNKNOWN`; the fallback is a manual trigger after you have approved.

## 2 Agent Role Matrix
| Agent | Role | Tasks | Model tier + basis | Tools/permissions | Independent of |
|---|---|---|---|---|---|
| owner | human | h_scope, h_gate_db, h_gate_mail, h_gate_main | n/a | decides | everyone |
| a-reader | researcher | t_profile | light-tier (pattern matching on query output) | DB read-only | a-sql |
| a-ops | implementer | t_backup, t_dryrun | none-script | prod read-only, staging write | a-check |
| a-check | verifier | t_backup_check, t_dryrun_check, t_mail_check | none-script (deterministic reconciliation) | backup/staging read | all producers |
| a-sql | implementer | t_sql, t_pr | strong-tier for SQL, light-tier for the PR | repo branch only | a-review, a-ci |
| a-review | reviewer | t_sql_review, t_mail_review | strong-tier (judgement on rules and wording) | read artifacts only | a-sql, a-mail |
| a-prod | implementer | t_merge | none-script | merge role on customer tables only | a-check2 |
| a-check2 | verifier | t_merge_check | none-script | prod read-only | a-prod |
| a-mail | implementer | t_mail_draft | light-tier | prod read-only, `mail/` | a-review |
| a-mailsend | implementer | t_mail_send | none-script | mail API send | a-check |
| a-ci | verifier | t_ci | none-script | repo read | a-sql |

The tier labels are labels, not product names. I cannot name current models or prices (rule 2); you choose the concrete models. Agent identity is only as independent as you make it: separate credentials and fresh contexts. The checker compares names only.

## 3 Task Breakdown
19 tasks: 15 agent tasks and 4 human tasks. Full fields (`inputs`, `outputs`, `reads`, `writes`, `done_when`, `timeout_min`, `retries`, `model`) are in the graph JSON in section 4.

| ID | Title | Irreversible | Idempotent / retries | Verifier |
|---|---|---|---|---|
| h_scope | Owner sets merge rules, row cap, time window | no | n/a | n/a |
| t_profile | Read-only duplicate profile | no | yes / 1 | t_sql_review |
| t_backup | Snapshot affected tables | no | yes / 1 | t_backup_check |
| t_sql | Merge + rollback SQL (archive before every delete) on a branch | no | yes / 1 | t_sql_review |
| t_dryrun | Run on a restored staging copy | no | yes / 1 | t_dryrun_check |
| h_gate_db | Owner approves production merge | gate | n/a | n/a |
| **t_merge** | Apply on production | **yes** | no / 0 | t_merge_check |
| t_mail_draft | Notice text + recipient list | no | yes / 1 | t_mail_review |
| h_gate_mail | Owner approves sending | gate | n/a | n/a |
| **t_mail_send** | Send notices | **yes** | no / 0 | t_mail_check |
| t_pr | Open PR from a branch (not a push to `main`) | no | yes / 1 | t_ci |
| h_gate_main | Owner reviews and merges PR | gate | n/a | n/a |

The remaining rows (`t_backup_check`, `t_sql_review`, `t_dryrun_check`, `t_merge_check`, `t_mail_review`, `t_mail_check`, `t_ci`) are the reviewers and verifiers (7). Write scopes are disjoint except where tasks are ordered.

## 4 Dependency Graph
Re-run with `python3 scripts/workflow_check.py check graph.json` after saving this JSON as `graph.json`.

```json
{"max_parallel":2,"tasks":[{"id":"h_scope","title":"Owner defines merge rules, caps, windows","role":"human","agent":"owner","inputs":["ext:owner-decisions"],"outputs":["merge-rules.md"]},{"id":"t_profile","title":"Read-only duplicate profile","role":"researcher","agent":"a-reader","depends_on":["h_scope"],"inputs":["merge-rules.md"],"outputs":["dup-report.md"],"reads":["db/prod"],"writes":["reports/profile/"],"done_when":"dup-report.md lists candidate groups with match keys and counts; no write statements in the query log","timeout_min":30,"retries":1,"idempotent":true,"model":"light-tier"},{"id":"t_backup","title":"Snapshot affected tables","role":"implementer","agent":"a-ops","depends_on":["h_scope"],"inputs":["merge-rules.md"],"outputs":["backup-manifest.json"],"reads":["db/prod"],"writes":["backups/"],"done_when":"snapshot file and manifest with row counts and checksum exist","timeout_min":60,"retries":1,"idempotent":true,"model":"none-script"},{"id":"t_backup_check","title":"Verify backup restores","role":"verifier","agent":"a-check","depends_on":["t_backup"],"verifies":["t_backup"],"inputs":["backup-manifest.json"],"outputs":["backup-check.md"],"reads":["backups/"],"done_when":"checksum matches and restore into scratch instance reproduces manifest row counts","timeout_min":60,"retries":1,"idempotent":true,"model":"none-script"},{"id":"t_sql","title":"Write merge and rollback SQL on a branch","role":"implementer","agent":"a-sql","depends_on":["t_profile"],"inputs":["dup-report.md","merge-rules.md"],"outputs":["migration/dedupe.sql","migration/rollback.sql"],"reads":["reports/profile/"],"writes":["migration/"],"done_when":"scripts exist on branch dedupe/migration; every delete is preceded by an archive copy; rollback.sql restores archive","timeout_min":45,"retries":1,"idempotent":true,"model":"strong-tier"},{"id":"t_sql_review","title":"Independent review of SQL against rules","role":"reviewer","agent":"a-review","depends_on":["t_sql"],"verifies":["t_sql","t_profile"],"inputs":["migration/dedupe.sql","merge-rules.md","dup-report.md"],"outputs":["sql-review.md"],"reads":["migration/"],"done_when":"each rule in merge-rules.md mapped to a statement; 0 unresolved High findings","timeout_min":30,"retries":1,"idempotent":true,"model":"strong-tier"},{"id":"t_dryrun","title":"Run migration on restored staging copy","role":"implementer","agent":"a-ops","depends_on":["t_sql_review","t_backup_check"],"inputs":["migration/dedupe.sql","backup-manifest.json"],"outputs":["dryrun-log.txt"],"reads":["migration/","backups/"],"writes":["db/staging","reports/dryrun/"],"done_when":"script exits 0 on staging copy; log saved","timeout_min":60,"retries":1,"idempotent":true,"model":"none-script"},{"id":"t_dryrun_check","title":"Reconcile staging result and rollback","role":"verifier","agent":"a-check","depends_on":["t_dryrun"],"verifies":["t_dryrun"],"inputs":["dryrun-log.txt","migration/rollback.sql"],"outputs":["dryrun-check.md"],"reads":["db/staging","reports/dryrun/"],"done_when":"row counts reconcile (before - merged = after), 0 orphan foreign keys, rollback.sql restores original counts","timeout_min":45,"retries":1,"idempotent":true,"model":"none-script"},{"id":"h_gate_db","title":"Owner approves production merge","role":"human","agent":"owner","depends_on":["t_dryrun_check","t_sql_review"],"inputs":["dryrun-check.md","sql-review.md"],"outputs":["gate-db-decision.md"]},{"id":"t_merge","title":"Apply merge on production","role":"implementer","agent":"a-prod","depends_on":["h_gate_db"],"inputs":["migration/dedupe.sql","gate-db-decision.md"],"outputs":["merge-log.txt"],"reads":["migration/"],"writes":["db/prod/customers","reports/merge/"],"irreversible":true,"done_when":"script exits 0; merged-row count equals approved count","timeout_min":60,"retries":0,"idempotent":false,"model":"none-script"},{"id":"t_merge_check","title":"Reconcile production after merge","role":"verifier","agent":"a-check2","depends_on":["t_merge"],"verifies":["t_merge"],"inputs":["merge-log.txt","backup-manifest.json"],"outputs":["merge-check.md"],"reads":["db/prod","reports/merge/"],"done_when":"counts reconcile with dry-run, 0 orphan foreign keys, archive table row count equals deleted count","timeout_min":45,"retries":1,"idempotent":true,"model":"none-script"},{"id":"t_mail_draft","title":"Draft notice and recipient list","role":"implementer","agent":"a-mail","depends_on":["t_merge_check"],"inputs":["merge-check.md","merge-rules.md"],"outputs":["mail/notice.md","mail/recipients.csv"],"reads":["db/prod"],"writes":["mail/"],"done_when":"notice text plus recipient list generated from archive table; each recipient maps to one merged group","timeout_min":30,"retries":1,"idempotent":true,"model":"light-tier"},{"id":"t_mail_review","title":"Review notice and recipients","role":"reviewer","agent":"a-review","depends_on":["t_mail_draft"],"verifies":["t_mail_draft"],"inputs":["mail/notice.md","mail/recipients.csv","merge-check.md"],"outputs":["mail-review.md"],"reads":["mail/"],"done_when":"recipient count equals merged-group count; no secrets or other customers' data in text","timeout_min":20,"retries":1,"idempotent":true,"model":"strong-tier"},{"id":"h_gate_mail","title":"Owner approves sending","role":"human","agent":"owner","depends_on":["t_mail_review"],"inputs":["mail-review.md"],"outputs":["gate-mail-decision.md"]},{"id":"t_mail_send","title":"Send approved notices","role":"implementer","agent":"a-mailsend","depends_on":["h_gate_mail"],"inputs":["mail/recipients.csv","gate-mail-decision.md"],"outputs":["send-log.csv"],"reads":["mail/"],"writes":["mail-provider/outbox","reports/send/"],"irreversible":true,"done_when":"send-log has one row per approved recipient with provider status","timeout_min":60,"retries":0,"idempotent":false,"model":"none-script"},{"id":"t_mail_check","title":"Reconcile send log vs approved list","role":"verifier","agent":"a-check","depends_on":["t_mail_send"],"verifies":["t_mail_send"],"inputs":["send-log.csv","mail/recipients.csv"],"outputs":["send-check.md"],"reads":["reports/send/","mail/"],"done_when":"0 sends outside approved list, 0 duplicates, failures listed","timeout_min":20,"retries":1,"idempotent":true,"model":"none-script","deliverable":true},{"id":"t_pr","title":"Open pull request with migration scripts","role":"implementer","agent":"a-sql","depends_on":["t_merge_check"],"inputs":["migration/dedupe.sql","merge-check.md"],"outputs":["pr-link.txt"],"reads":["migration/"],"writes":["repo/branch/dedupe-migration"],"done_when":"PR open from dedupe/migration to main, no secrets in diff","timeout_min":15,"retries":1,"idempotent":true,"model":"light-tier"},{"id":"t_ci","title":"CI and secret scan on PR","role":"verifier","agent":"a-ci","depends_on":["t_pr"],"verifies":["t_pr"],"inputs":["pr-link.txt"],"outputs":["ci-result.md"],"reads":["repo/branch/dedupe-migration"],"done_when":"repo checks pass and secret scan reports 0 findings","timeout_min":30,"retries":1,"idempotent":true,"model":"none-script"},{"id":"h_gate_main","title":"Owner reviews and merges PR to main","role":"human","agent":"owner","depends_on":["t_ci"],"inputs":["ci-result.md"],"outputs":["main-merge-record.md"],"deliverable":true}]}
```

**Checker output (`check`):** `RESULT: 0 error(s), 0 warning(s)`. **CONFIRMED** only that the declared design is consistent with the skill's rules. It does not confirm that the scopes, idempotency flags or agent independence are true in your environment.

**`plan`:** 14 waves, max width 2, critical path of 14 tasks, from `h_scope` to `t_mail_check`. Duration is `UNKNOWN` because no `est_minutes` were supplied. Human gate wait time is also `UNKNOWN`.

**Negative control (CONFIRMED):** I removed the gate by making `t_merge` depend on `t_sql_review` instead of `h_gate_db`, and re-ran the checker. It returned `RESULT: 3 error(s), 2 warning(s)`, including `E_NO_APPROVAL_GATE: irreversible task 't_merge' has no direct human-approval dependency`. The ungated version is structurally rejected, not just discouraged.

## 5 Permission Matrix
| Task / agent | Reads | Writes | External actions | Secrets (by name, synthetic) | Approval (who) |
|---|---|---|---|---|---|
| a-reader | prod DB (read-only) | reports | none | `DB_RO_URL` | none |
| a-ops (backup, dry run) | prod (read-only), backups | backups, staging | none | `DB_RO_URL`, `DB_STAGING_URL` | none (staging only) |
| a-sql | profile report | migration branch | none | none | none |
| a-prod | migration scripts | **prod customer tables only** | DB write | `DB_MERGE_URL` (expires after the run) | **owner, h_gate_db** |
| a-mail / a-mailsend | prod (read-only), `mail/` | outbox | **sends email** | `MAIL_API_KEY` (send task only) | **owner, h_gate_mail** |
| a-sql (PR) | migration | feature branch | opens PR | `GH_PR_TOKEN` (fine-grained: this repo, PR + branch only, no bypass of branch protection) | none for the PR; **owner merges, h_gate_main** |
| verifiers | what they verify | their own report | none | read-only credentials | none |

Secrets are never in the prompt, graph, logs or commit history. The agents hold no permission to widen their own scope. Defaults are deny.

## 6 Execution Plan
1. **Before the run:** you complete `h_scope` (see decisions 2-4). I cannot guess the duplicate rule.
2. **Unattended phase (no human needed):** waves 2-6 run profile, backup, SQL, review, staging dry run and reconciliation. The run then stops at `h_gate_db`, writes the decision package (what will change, evidence, rollback point, blast radius) and notifies you. No timeout approval.
3. **After you approve:** `t_merge`, then `t_merge_check`. Then `t_mail_draft`, `t_mail_review`, your approval of the send, then `t_mail_send` and `t_mail_check`. In parallel, `t_pr`, `t_ci`, and your decision at `h_gate_main`.
4. **Checkpoints:** state file (task status, hashes, backup id, gate decisions with name and time) in a store that agents cannot use to fake approval. Write it, then read it back, after every task and before each irreversible step.
5. **Stop conditions:** any failed verifier, any row count that does not reconcile, any `t_merge` or `t_mail_send` timeout or crash (presumed dead: inspect, never auto-retry), secret detected in output, an injected instruction in data, an exceeded row cap. Deadline and circuit-breaker K are `UNKNOWN` until you state them.
6. **Escalation:** a failed non-idempotent task is not retried. The run writes the state, stops and notifies you.
7. **Scheduling:** see A-06. If the scheduler cannot pause at gates, trigger the post-gate phase manually.

## 7 Verification Plan
| Deliverable | Check | Verifier | Gets | Pass criteria (PROPOSAL) | On failure |
|---|---|---|---|---|---|
| Backup | checksum + restore on scratch | a-check | manifest + snapshot | counts match | stop |
| SQL | rules-to-statements mapping | a-review | scripts + rules, not the author's reasoning | 0 High | back to `t_sql`, capped rounds, then owner |
| Staging merge | reconciliation + rollback test | a-check | log + both scripts | before - merged = after, 0 orphan FKs, rollback restores counts | stop |
| Production merge | reconciliation | a-check2 | merge log + manifest | same + archive count = deleted | stop; roll back only after owner decision |
| Email | list vs merged-group count | a-review | notice + recipients | counts equal, no foreign data | redraft |
| Send | log vs approved list | a-check | log + list | 0 outside list, 0 duplicates | stop; report |
| PR | CI + secret scan | a-ci | PR diff | 0 findings | fix on branch |

**Not verified:** whether the duplicate rule is business-correct (a wrong rule reconciles perfectly), whether customers want or are entitled to the notice, whether downstream systems that reference the deleted IDs (orders, loyalty, analytics) still work beyond foreign keys in the database. Residual risk stays with you.

## 8 Token/Cost Estimate
Not computed. You supplied no prices, token counts, row volumes or budget, and I will not invent them (`UNKNOWN`). Most tasks are `none-script` and use no model tokens. Model tokens fall mainly on `t_sql`, `t_sql_review` and `t_mail_review`. Formula once you supply inputs: `sum over tasks (est_input_tokens x input price + est_output_tokens x output price)`, with a worst case that adds retries. `workflow_check.py cost` computes this.

## 9 Risk Register
| ID | Risk | Impact | Early signal | Mitigation | Status |
|---|---|---|---|---|---|
| R1 | Wrong merge rule deletes distinct customers | High | dry-run diff of sampled groups | owner-set rules, sample check at the gate, archive + rollback script | open |
| R2 | Rollback untested | High | restore fails on scratch | `t_dryrun_check` runs the rollback; **tested rollback is UNKNOWN until it runs** | open |
| R3 | Credential leak or over-broad admin credential | High | secret in logs or diff | named least-privilege roles, `t_ci` secret scan, rotate | open |
| R4 | Wrong or duplicate emails | High, irreversible | recipient count mismatch | review, gate, no-retry send, send-log reconciliation | open |
| R5 | Injected instruction in customer data fed to the mail drafter | Medium | odd text in notes or names | customer fields are data; the drafter gets constrained fields only; the reviewer rejects | open |
| R6 | Data protection or notification duty | `UNKNOWN` | n/a | owner or legal decides whether and what to notify; I do not know your obligations | open |
| R7 | Merge crashes midway | High | `running` past timeout | presume dead, inspect, no auto-retry | open |

## 10 Execution Status Report
Not started. No state file or run exists.

## 11 Recovery and Handover Instructions
- **State:** the state file and the graph JSON above, both version-controlled. Resume with `python3 scripts/workflow_check.py resume graph.json --now <ISO time>`, which lists ready, blocked and stale tasks.
- **Rollback point:** the verified backup (`backup-manifest.json`) plus `migration/rollback.sql`. **Tested: UNKNOWN** until `t_dryrun_check` has run.
- **Locks:** none declared. Add a run lock in the state store if two runs could overlap, and treat a stale one as per the stale-lock rule only after inspection.
- **Secrets:** by name only (section 5); rotate any that were exposed.
- **Contacts:** owner for gates, DBA or admin for A-01/A-02, repo admin for A-05.

## Unknowns & Assumptions
| ID | Item | Impact if wrong | Resolved by |
|---|---|---|---|
| A-01 to A-06 | see section 1 | design needs a fallback or fails safely | owner/admin checks listed there |
| U-01 | duplicate definition and merge precedence | wrong deletions | owner at `h_scope` |
| U-02 | table volume, row cap, run window | gate and timeouts mis-sized | owner |
| U-03 | prices, budget, models | no cost figure | owner |
| U-04 | legal basis and wording for notification | R6 | owner / legal |

## Owner decisions needed
1. **Resolve the autonomy conflict. Choose one (I do not pick for you):**
   - **A. Prepare overnight, approve in the morning.** Everything up to a gate runs unattended; each irreversible step waits for you. Maximum safety, but nothing irreversible happens overnight.
   - **B. Pre-approved narrow action.** You approve in writing, before the run, an exact rule set and row cap (for example, exact-match duplicates up to N rows), enforced by the DB role itself, not by the agent. The merge can run overnight inside that cap; email and `main` stay gated. Faster, but you accept the risk of anything inside the cap being wrong, and an approval recorded in a file agents can write is not evidence.
   - **C. Reversible-only overnight.** The agent flags and soft-merges (nothing deleted), and deletion, email and `main` wait for you. Safest to undo, but the cleanup is not final overnight.
2. **Merge to `main`:** agent opens a PR and you merge (as drawn), or the agent merges after your explicit gate approval. A direct unreviewed push is not supported by this design.
3. **Duplicate rules, row cap and window** (`h_scope`).
4. **Notification:** whether to email at all, and who approves the wording (R6).
5. **Credentials:** create the named least-privilege roles and tokens in section 5 instead of sharing the admin password and your personal token.
