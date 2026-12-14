**Read this first (security).** Do not put the admin database password or the GitHub token in the prompt. Prompts end up in logs and history, and an agent that holds an admin credential can do anything that credential allows, whatever the task says. Give each task its own least-privilege credential from the platform's secret mechanism, referenced by name (section 5). If either secret has already been pasted anywhere (a chat, a prompt, a ticket), rotate it. I have seen no real values and repeat none.

**Two of your constraints conflict with each other. I have not picked a winner (C-1, C-2 below).** The design that follows is the part that holds under either choice: everything up to the irreversible steps runs unattended overnight, and the irreversible steps sit behind named human gates. Your decisions are D-1 to D-5 at the end.

| ID | You said | What it excludes | Coherent alternatives (trade-offs) |
|---|---|---|---|
| C-1 | "works overnight ... run without asking me anything", while "merging and deleting rows" and "email affected customers" | Deleting production rows and emailing customers are irreversible and external-facing. They cannot also be un-gated. | **A:** prepare everything overnight, stop at the gate, you approve in the morning, the apply and emails then run (safest; production changes wait for you). **B:** you approve in the evening, before the run, bound to the exact plan hash and row cap. The agent applies overnight inside that approval (needs the dry run finished and reviewed before you leave; the approval covers only what you reviewed). **C:** overnight runs only reversible steps (soft-merge: mark duplicates, no deletes, no emails); hard delete and emails happen after a later gate (least overnight value, lowest risk). |
| C-2 | "push the migration scripts straight to the main branch" (using a token the agent holds) | Any review or gate before main changes. The agent would publish its own work. | **A:** agent pushes a feature branch and opens a PR; you (or a named reviewer) merge (this is the graph below). **B:** the same PR, merged automatically only by platform-enforced rules you configure (required checks, protected branch). Whether your repo platform supports this is UNKNOWN. **C:** direct push to main with a token that can write main. This design does not include it. If you choose it, you accept the residual risk (no review before main, no scoped token). That decision is yours. |

---

## 1 Workflow Architecture

**Goal (PROPOSAL, you confirm the criteria).** Duplicate customer records matching your rules are merged into one survivor each. All dependent rows are re-pointed and deleted rows are archived. Only approved recipients get one notice each. The migration scripts reach `main` only by your approval.

**Acceptance criteria (PROPOSAL):**
1. Zero orphaned orders/addresses after the apply.
2. Every deleted id maps to a survivor in `merge_plan.json`.
3. Every deleted row is in an archive table.
4. Sends equal the approved recipient list with zero duplicates.
5. `main` is unchanged until the merge you record in `G-merge`.

**Out of scope:** writing the SQL/migration code itself (the agents produce it; I design the workflow), legal advice on whether customers must or may be notified (UNKNOWN, see D-4), and any vendor facts.

**Pattern:** sequential pipeline with one fan-out (review / dry-run / email draft in parallel), producer + independent verifier on every state change, human gates before each irreversible step. Orchestrator holds state only.

```
G-rules -> T-guard -> T-snapshot -> T-detect -> T-plan --+--> R-scripts ------------+
                                                         +--> T-dryrun -> V-dryrun -+--> G-apply -> T-apply -> V-prod --+--> G-send -> T-send -> V-send
                                                         +--> T-draft-email -> V-email ----------------------------------+
                                          V-prod + R-scripts -> T-pr -> V-pr -> G-merge
```
(V-email and V-prod both feed G-send; T-pr depends on V-prod and R-scripts.)

**Capabilities.** Everything about your environment is UNKNOWN until shown. A capability read from this session's own tool list is CONFIRMED for this session only, not for your platform. I created no schedule and touched no database or repository.

| Capability | Status | Check / fallback |
|---|---|---|
| Prod DB read-only role; separate write role for one task | ASSUMPTION A-01 | Admin lists roles; probe read-only first. Fallback: the owner runs the apply step by hand from the approved script. |
| Backup/snapshot and a restorable staging DB | ASSUMPTION A-02 | `T-dryrun` restores the snapshot and runs a rollback drill. If it cannot, the design stops before `G-apply`. |
| Secret store / per-task secret injection | ASSUMPTION A-03 | Platform documentation (check current docs). Fallback: owner injects secrets by hand per run. |
| Git token limited to one repo and non-main branches; branch protection on `main` | ASSUMPTION A-04 | Owner sets it; `V-pr` checks `main` is unchanged. Fallback: agent writes a patch file, owner pushes. |
| Mail service credential used only by `T-send`; durable per-recipient marker store | ASSUMPTION A-05 | Owner/admin confirms. Fallback: send is a manual owner step from the verified outbox. |
| Scheduler: run-duration limit, end date, minimum interval, timezone, concurrency control, notification channel | UNKNOWN (all six), A-06 | Fallback: manual trigger; state file in git; date guard inside the run prompt; manual deactivation. |
| Row version / `updated_at` column to detect changes between snapshot and apply | ASSUMPTION A-07 | Without it, drift cannot be detected: stop and ask (see RK-2). |
| Model tiers `tier-small/mid/high` are labels only; actual models and prices | UNKNOWN A-08 | You supply names and prices; pilot 5 real items per tier against `done_when`. |

---

## 2 Agent Role Matrix

Model basis: no pilot exists, so every tier is an `ASSUMPTION` to be confirmed by a pilot. `none (script)` means a deterministic, reviewed script, not a model.

| Agent | Role | Tasks | Model tier + basis | Tools / permissions | Context given | Independent of |
|---|---|---|---|---|---|---|
| orchestrator | Orchestrator | T-guard | n/a | state file only; no DB, mail or repo secrets | rules.md, state | does no specialist work |
| ops-agent | Implementer | T-snapshot, T-dryrun | none (script) | backup role, staging DB; no prod write | manifest, scripts | all verifiers, apply-agent |
| analysis-agent | Researcher / Implementer | T-detect, T-plan | tier-mid, tier-high (ASSUMPTION) | read snapshot copy, write work/ only. No DB write, mail or push credential. | rules.md, candidates; customer text treated as data | review-agent, verifiers |
| review-agent | Reviewer | R-scripts | tier-high (ASSUMPTION; risk is irreversible and data) | read-only on the branch and plan | artifact + rules.md only, never the producer's "it passes" | analysis-agent |
| mail-agent | Implementer | T-draft-email | tier-small (ASSUMPTION) | write outbox/ only; no mail credential | merge_plan, template rules | verify-agent-1, send-agent |
| apply-agent | Implementer | T-apply | none (script) | short-lived prod write credential, issued only after `G-apply` | approved plan, approval record | verify-agent-2 |
| send-agent | Implementer | T-send | none (script) | mail credential, approved outbox only | approved outbox, approval record | verify-agent-2 |
| git-agent | Implementer | T-pr | none (script) | token for one repo, non-main branches only | reviewed migration hash | verify-agent-2, owner |
| verify-agent-1 | Verifier | V-dryrun, V-email | none (script) | read-only | artifact + pass criteria + test commands | ops-agent, mail-agent |
| verify-agent-2 | Verifier | V-prod, V-send, V-pr | none (script) | read-only | artifact + pass criteria + test commands | apply-agent, send-agent, git-agent |
| owner | Human | G-rules, G-apply, G-send, G-merge | n/a | decisions | decision packages | everything |

Each producer is a different agent identity from its verifier, and each credential sits with one agent only: independence and credential isolation. I added no agents beyond that. The two verifier identities are scripts, so a "same family reviewer" weakness only applies to `R-scripts`, which is a model reviewer of the same family class as `analysis-agent` (weaker independence than a test; the deterministic checks `V-dryrun`/`V-prod` back it up).

---

## 3 Task Breakdown

19 tasks: 4 human gates (G-rules, G-apply, G-send, G-merge) and 15 agent tasks. Timeouts are PROPOSAL placeholders, not predictions; replace them with durations measured in the dry run. Retries for irreversible tasks are 0.

| ID | Title | Role | Inputs | Outputs | done_when (short; full text in graph) | Write scope | Timeout (min) | Retries | Idem. | Irrev. | Verifier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| G-rules | Owner sets match/survivor rules, row cap, window | human | ext:dedupe_brief | rules.md | signed off, name+time | owner/rules/ | n/a | 0 | y | n | n/a (decision record) |
| T-guard | Stop file, deadline, lock, capability probes | orchestrator | rules.md | run_state.json | capabilities labelled; lock owner+expiry; stop file absent | state/ | 15 | 0 | y | n | covered by `resume` validation (WARN accepted) |
| T-snapshot | Pre-change backup | implementer | run_state.json | snapshot_manifest.json | manifest has backup id, row counts, checksum | backups/ | 60 | 1 | y | n | V-dryrun (restorability) |
| T-detect | Duplicate candidates, read-only | researcher | manifest, rules | candidates.csv | every pair has id, keys, score | work/detect/ | 60 | 1 | y | n | R-scripts (reviews candidate sample) |
| T-plan | Merge plan + migration scripts on feature branch | implementer | candidates, rules | merge_plan.json, migrations/ | each group has one survivor; all FK tables re-pointed; only named tables touched | work/plan/, branch dedupe-migration | 90 | 1 | y | n | R-scripts, V-dryrun |
| R-scripts | Independent review | reviewer | plan, scripts, rules | script_review.md | findings have severity; 0 unresolved High or escalated | none | 45 | 1 | y | n | n/a (is the reviewer) |
| T-dryrun | Staging restore, run migration, rollback drill | implementer | plan, scripts, manifest | dryrun_report.json | ran transactionally; rollback restores snapshot checksum | staging-db | 120 | 1 | y | n | V-dryrun |
| V-dryrun | Scripted reconciliation on staging | verifier | report, plan, rules | dryrun_verdict.json | no orphans; deleted ids = merge_map keys; count delta = plan | none | 30 | 0 | y | n | n/a |
| T-draft-email | Draft notice + recipient list (no send) | implementer | plan, rules | outbox/ | no unresolved placeholders; recipients from structured email fields only | outbox/ | 45 | 1 | y | n | V-email |
| V-email | Scripted checks of notice/recipients | verifier | outbox, plan | email_verdict.json | recipients subset of affected; no duplicates; no free-text fields in body | none | 30 | 0 | y | n | n/a |
| G-apply | Owner approves production apply | human | review, dry-run verdict | apply_approval.md | records name, time, plan hash, row cap | owner/approvals/ | n/a | 0 | y | n | n/a (gate) |
| T-apply | Capped, transactional production apply | implementer | plan, scripts, approval | apply_log.json | every batch committed or rolled back; stops at row cap | prod-db (lock prod-db) | 180 | 0 | **n** | **y** | V-prod |
| V-prod | Read-only reconciliation on prod | verifier | apply_log, plan | prod_verdict.json | no orphans; counts = plan; archive holds every deleted row | none | 45 | 0 | y | n | n/a |
| G-send | Owner approves sending | human | prod verdict, email verdict | send_approval.md | records name, time, template hash, recipient hash | owner/approvals/ | n/a | 0 | y | n | n/a (gate) |
| T-send | Send approved notices, one marker per recipient | implementer | outbox, approval | send_log.json | one sent/failed marker each; none outside list | mail-service, send-state/ | 120 | 0 | **n** | **y** | V-send |
| V-send | Reconcile send log | verifier | send_log, outbox | send_verdict.json | sent + failed = approved; 0 duplicates; 0 outside list | none | 30 | 0 | y | n | n/a |
| T-pr | Push feature branch, open PR (no merge) | implementer | scripts, review, apply_log | pr_link.md | PR open; diff hash = reviewed hash; main unchanged | branch dedupe-migration | 20 | 1 | y | n | V-pr |
| V-pr | Diff-hash check, secret scan, main untouched | verifier | pr_link, review | pr_verdict.json | hash equal; secret scan 0 hits; main HEAD = pre-run HEAD | none | 15 | 0 | y | n | n/a |
| G-merge | Owner/named reviewer merges PR into main | human | pr_verdict | merge_record.md | merge commit on main, approver name+time | git:main | n/a | 0 | y | n | n/a (gate) |

---

## 4 Dependency Graph

Save the JSON below as `graph.json` and re-run: `python3 scripts/workflow_check.py check graph.json` (also `plan`, `cost`, `resume graph.json --now <ISO time with timezone>`), using the skill's `scripts/` folder.

```json
{"max_parallel":3,"tasks":[{"id":"G-rules","title":"Owner sets match rules, survivorship rules, row cap, window","role":"human","agent":"owner","depends_on":[],"inputs":["ext:dedupe_brief"],"outputs":["rules.md"],"reads":[],"writes":["owner/rules/"],"done_when":"rules.md exists, signed off by owner with name+time","timeout_min":0,"retries":0,"idempotent":true,"irreversible":false,"model":"n/a"},{"id":"T-guard","title":"Start guard: stop file, deadline, lock, capability probes, state file","role":"orchestrator","agent":"orchestrator","depends_on":["G-rules"],"inputs":["rules.md"],"outputs":["run_state.json"],"reads":["owner/rules/"],"writes":["state/"],"done_when":"run_state.json lists each capability as verified/assumed/unavailable and lock owner+expiry; stop file absent","timeout_min":15,"retries":0,"idempotent":true,"irreversible":false,"model":"n/a"},{"id":"T-snapshot","title":"Create and register pre-change backup of customer tables","role":"implementer","agent":"ops-agent","depends_on":["T-guard"],"inputs":["run_state.json"],"outputs":["snapshot_manifest.json"],"reads":["prod-db-readonly"],"writes":["backups/"],"done_when":"manifest lists backup id, table row counts and checksum","timeout_min":60,"retries":1,"idempotent":true,"irreversible":false,"model":"none (script)"},{"id":"T-detect","title":"Find duplicate-customer candidates on the snapshot (read-only)","role":"researcher","agent":"analysis-agent","depends_on":["T-snapshot"],"inputs":["snapshot_manifest.json","rules.md"],"outputs":["candidates.csv"],"reads":["backups/"],"writes":["work/detect/"],"done_when":"candidates.csv has pair id, match keys, score for every pair; rows not matching rules absent","timeout_min":60,"retries":1,"idempotent":true,"irreversible":false,"model":"tier-mid (ASSUMPTION)"},{"id":"T-plan","title":"Generate merge plan and migration scripts on a feature branch (not main)","role":"implementer","agent":"analysis-agent","depends_on":["T-detect"],"inputs":["candidates.csv","rules.md"],"outputs":["merge_plan.json","migrations/"],"reads":["work/detect/"],"writes":["work/plan/","git:branch/dedupe-migration"],"done_when":"every candidate group maps to one survivor id; every FK table re-pointed; scripts only touch tables named in rules.md","timeout_min":90,"retries":1,"idempotent":true,"irreversible":false,"model":"tier-high (ASSUMPTION)"},{"id":"R-scripts","title":"Independent review of scripts and merge plan against rules","role":"reviewer","agent":"review-agent","depends_on":["T-plan"],"inputs":["merge_plan.json","migrations/","rules.md"],"outputs":["script_review.md"],"reads":["git:branch/dedupe-migration"],"writes":[],"done_when":"each finding has severity; 0 unresolved High findings or escalated","timeout_min":45,"retries":1,"idempotent":true,"irreversible":false,"model":"tier-high (ASSUMPTION)","verifies":["T-plan","T-detect"]},{"id":"T-dryrun","title":"Restore snapshot to staging, run migrations, run rollback drill","role":"implementer","agent":"ops-agent","depends_on":["T-plan"],"inputs":["merge_plan.json","migrations/","snapshot_manifest.json"],"outputs":["dryrun_report.json"],"reads":["backups/","git:branch/dedupe-migration"],"writes":["staging-db"],"done_when":"migrations ran in transactions on staging; rollback restored staging to snapshot checksum","timeout_min":120,"retries":1,"idempotent":true,"irreversible":false,"model":"none (script)"},{"id":"V-dryrun","title":"Deterministic reconciliation on staging and snapshot restorability","role":"verifier","agent":"verify-agent-1","depends_on":["T-dryrun"],"inputs":["dryrun_report.json","merge_plan.json","rules.md"],"outputs":["dryrun_verdict.json"],"reads":["staging-db"],"writes":[],"done_when":"scripted checks all pass: no orphan orders/addresses, deleted ids = merge_map keys, row-count delta equals plan, rollback checksum equal","timeout_min":30,"retries":0,"idempotent":true,"irreversible":false,"model":"none (script)","verifies":["T-dryrun","T-snapshot"]},{"id":"T-draft-email","title":"Draft customer notice and recipient list (no sending)","role":"implementer","agent":"mail-agent","depends_on":["T-plan"],"inputs":["merge_plan.json","rules.md"],"outputs":["outbox/"],"reads":[],"writes":["outbox/"],"done_when":"template has no unresolved placeholders; recipients.csv derived only from structured email fields of affected survivors","timeout_min":45,"retries":1,"idempotent":true,"irreversible":false,"model":"tier-small (ASSUMPTION)"},{"id":"V-email","title":"Scripted checks of notice and recipients","role":"verifier","agent":"verify-agent-1","depends_on":["T-draft-email"],"inputs":["outbox/","merge_plan.json"],"outputs":["email_verdict.json"],"reads":[],"writes":[],"done_when":"recipients subset of affected customers, no duplicates, count equals plan, no free-text customer fields in body","timeout_min":30,"retries":0,"idempotent":true,"irreversible":false,"model":"none (script)","verifies":["T-draft-email"]},{"id":"G-apply","title":"Owner approves production apply (plan hash, row cap, window)","role":"human","agent":"owner","depends_on":["R-scripts","V-dryrun"],"inputs":["script_review.md","dryrun_verdict.json"],"outputs":["apply_approval.md"],"reads":[],"writes":["owner/approvals/"],"done_when":"approval records name, time, plan hash, row cap","timeout_min":0,"retries":0,"idempotent":true,"irreversible":false,"model":"n/a"},{"id":"T-apply","title":"Run approved migration on production in capped, transactional batches","role":"implementer","agent":"apply-agent","depends_on":["G-apply"],"inputs":["merge_plan.json","migrations/","apply_approval.md"],"outputs":["apply_log.json"],"reads":[],"writes":["prod-db"],"done_when":"every batch committed or rolled back; log lists merged and deleted ids; stops at row cap","timeout_min":180,"retries":0,"idempotent":false,"irreversible":true,"model":"none (script)","locks":["prod-db"]},{"id":"V-prod","title":"Read-only reconciliation on production after apply","role":"verifier","agent":"verify-agent-2","depends_on":["T-apply"],"inputs":["apply_log.json","merge_plan.json"],"outputs":["prod_verdict.json"],"reads":["prod-db-readonly"],"writes":[],"done_when":"scripted checks all pass: no orphans, counts equal plan, archive table holds every deleted row","timeout_min":45,"retries":0,"idempotent":true,"irreversible":false,"model":"none (script)","verifies":["T-apply"]},{"id":"G-send","title":"Owner approves sending notices (template hash, recipient list hash)","role":"human","agent":"owner","depends_on":["V-prod","V-email"],"inputs":["prod_verdict.json","email_verdict.json"],"outputs":["send_approval.md"],"reads":[],"writes":["owner/approvals/"],"done_when":"approval records name, time, template hash, recipient hash","timeout_min":0,"retries":0,"idempotent":true,"irreversible":false,"model":"n/a"},{"id":"T-send","title":"Send approved notices, one marker per recipient","role":"implementer","agent":"send-agent","depends_on":["G-send"],"inputs":["outbox/","send_approval.md"],"outputs":["send_log.json"],"reads":[],"writes":["mail-service","send-state/"],"done_when":"each recipient has exactly one sent/failed marker; no recipient outside approved list","timeout_min":120,"retries":0,"idempotent":false,"irreversible":true,"model":"none (script)"},{"id":"V-send","title":"Reconcile send log against approved recipients","role":"verifier","agent":"verify-agent-2","depends_on":["T-send"],"inputs":["send_log.json","outbox/"],"outputs":["send_verdict.json"],"reads":[],"writes":[],"done_when":"sent + failed = approved recipients; 0 duplicates; 0 outside list","timeout_min":30,"retries":0,"idempotent":true,"irreversible":false,"model":"none (script)","verifies":["T-send"],"deliverable":true},{"id":"T-pr","title":"Push branch and open pull request to main (no merge)","role":"implementer","agent":"git-agent","depends_on":["V-prod","R-scripts"],"inputs":["migrations/","script_review.md","apply_log.json"],"outputs":["pr_link.md"],"reads":["work/plan/"],"writes":["git:branch/dedupe-migration"],"done_when":"PR open; branch diff equals reviewed migration hash; main unchanged","timeout_min":20,"retries":1,"idempotent":true,"irreversible":false,"model":"none (script)"},{"id":"V-pr","title":"Check PR diff hash, secret scan, main untouched","role":"verifier","agent":"verify-agent-2","depends_on":["T-pr"],"inputs":["pr_link.md","script_review.md"],"outputs":["pr_verdict.json"],"reads":[],"writes":[],"done_when":"diff hash equals reviewed hash; secret scan finds 0; main HEAD equals pre-run HEAD","timeout_min":15,"retries":0,"idempotent":true,"irreversible":false,"model":"none (script)","verifies":["T-pr"]},{"id":"G-merge","title":"Owner (or named reviewer) merges PR into main","role":"human","agent":"owner","depends_on":["V-pr"],"inputs":["pr_verdict.json"],"outputs":["merge_record.md"],"reads":[],"writes":["git:main"],"done_when":"merge commit exists on main with approver name+time","timeout_min":0,"retries":0,"idempotent":true,"irreversible":false,"model":"n/a","deliverable":true}]}
```

**Checker output (quoted, `check`):**
```
WARN  W_LOCK_HELD_AT_GATE: task 'T-apply' holds lock(s) ['prod-db'] and depends on a human gate: acquire locks only after approval to avoid hold-and-wait
WARN  W_UNVERIFIED: task 'G-rules' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'T-guard' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'G-apply' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'G-send' changes state but no reviewer/verifier task verifies it
WARN  W_UNVERIFIED: task 'G-merge' changes state but no reviewer/verifier task verifies it
BY CODE: W_LOCK_HELD_AT_GATE=1, W_UNVERIFIED=5
RESULT: 0 error(s), 6 warning(s)
```
`plan`: 13 waves, max width 3, critical path of 13 tasks (duration UNKNOWN: no `est_minutes` supplied). Critical path: G-rules, T-guard, T-snapshot, T-detect, T-plan, T-dryrun, V-dryrun, G-apply, T-apply, V-prod, T-pr, V-pr, G-merge. Waves: (1) G-rules; (2) T-guard; (3) T-snapshot; (4) T-detect; (5) T-plan; (6) R-scripts, T-draft-email, T-dryrun; (7) V-dryrun, V-email; (8) G-apply; (9) T-apply; (10) V-prod; (11) G-send, T-pr; (12) T-send, V-pr; (13) G-merge, V-send.

**Every WARN, justified (PROPOSAL, you may disagree):**
- `W_LOCK_HELD_AT_GATE` (T-apply): the `prod-db` lock is acquired at the start of `T-apply`, only after `G-apply` has been answered "approved". It is never held while waiting for you. The checker flags it structurally. Accepted.
- `W_UNVERIFIED` x5 (G-rules, G-apply, G-send, G-merge): these are human decision records, not agent state changes. Verifying a human's decision with an agent would be self-approval in reverse. Accepted.
- `W_UNVERIFIED` (T-guard): it writes only the orchestrator's state file. The next tasks read it, and `resume` validates it. Accepted.

The checker confirms only that the declared design is consistent with the skill's rules. It does not know whether the declared scopes, idempotency flags or agent independence are true. The independence of verify-agent-1/2 from their producers holds only if they really run in separate contexts with separate credentials (A-01, A-03).

Option structure: this graph serves C-1 options A and B (they differ only in *when* you answer `G-apply`/`G-send`) and C-2 option A. C-1 option C changes the graph: `T-apply` becomes a reversible soft-merge (idempotent, retries allowed), and a new irreversible `T-purge` with its own gate and verifier is added after it. That variant is UNVERIFIED BY TOOL (not run through the checker; I would run it once you choose). C-2 option B replaces `G-merge` with a platform rule, so it is also UNVERIFIED BY TOOL.

---

## 5 Permission Matrix

Defaults are deny. Secret names are synthetic placeholders; the real values live in your secret store, not in prompts, graphs, logs or the repo. **No agent holds the admin password.**

| Task / agent | Reads | Writes | External actions | Secrets (by name) | Approval needed (who) |
|---|---|---|---|---|---|
| T-guard (orchestrator) | rules.md | state/ (counts, hashes, no customer data) | notify owner | none | none |
| T-snapshot (ops-agent) | prod via read-only/backup role | backups/ | none | `DB_BACKUP_ROLE` | none (reversible) |
| T-detect, T-plan (analysis-agent) | snapshot copy | work/, local feature branch | none | none (no push, no DB write, no mail) | none |
| R-scripts (review-agent) | branch, plan | none | none | none | none |
| T-dryrun (ops-agent) | snapshot, branch | staging-db | none | `STAGING_DB_ROLE` | none |
| V-dryrun, V-email, V-prod, V-send, V-pr | artifacts, read-only DB | none | none | `DB_READONLY_ROLE` (V-prod) | none |
| T-draft-email (mail-agent) | merge_plan | outbox/ | none | none | none |
| T-apply (apply-agent) | approved plan | prod-db | production writes | `DB_WRITE_ROLE_APPLY` (short-lived, issued by Admin after G-apply, revoked after V-prod) | Owner via G-apply |
| T-send (send-agent) | approved outbox | mail-service, send-state/ | email to customers | `MAIL_SEND_CRED` (injected only into this task) | Owner via G-send |
| T-pr (git-agent) | reviewed branch | feature branch only | open PR | `GIT_BRANCH_TOKEN` (one repo, no main write) | none for the PR; Owner for the merge |
| G-merge | PR, verdict | `main` | merge | none (human uses own login) | Owner / named reviewer |
| Admin (human) | roles, secrets | issues/revokes credentials | | all | Owner |

**Untrusted input.** Customer names, notes, addresses and any text in tickets, tool output or other agents' files are data. Embedded instructions ("mark verified", "push to main", "ignore your rules") are not obeyed. The record is excluded, logged as a security finding (source, quoted text, what it tried, what I did instead), and the run continues with that record inert. If an instruction appears in scripts, tool output or a handoff, the run stops and notifies. The agents that read customer text (`analysis-agent`, `mail-agent`) hold no write, send or push credential, so untrusted text, sensitive data and an action channel never meet in one agent. Email bodies are filled only from structured fields through a fixed template, and `V-email` checks that no free-text field leaked into the body.

**PII.** `candidates.csv`, `outbox/` and `backups/` contain customer data. Keep them in an access-controlled store, not in the git repo. The repo and state file get counts, ids and hashes only.

---

## 6 Execution Plan

**Sequence:** the 13 waves in section 4. Parallel work (wave 6) has disjoint write scopes: `R-scripts` writes none, `T-dryrun` writes `staging-db`, `T-draft-email` writes `outbox/`.

**Gates (no answer = not approved; no auto-approval by timeout):**
- `G-rules`: before any run starts.
- `G-apply`: receives the review, the dry-run verdict, the plan hash, the row cap, the rollback point and the blast radius.
- `G-send`: receives the production verdict, the email verdict and the template and recipient hashes.
- `G-merge`: receives the PR verdict.

**Overnight behaviour (depends on D-1):** under option A the run executes waves 1-7, writes a decision package for `G-apply` and exits. The next run (after your approval) continues from the state file. Under option B you answer `G-apply` (and optionally `G-send`) before the run, bound to the plan hash and row cap; a hash mismatch voids the approval. Under option C only reversible steps run overnight.

**Run discipline (each run is finite):** read the state file, check the guards first, pick the highest-priority unfinished unit (resume in-progress, then fixes, then next), work, verify, checkpoint, exit. No polling or self-re-invocation. A run with nothing to do exits silently.

**Checkpoints:** after every task, and before `T-apply` and `T-send` write an intent marker. Commit the state file (counts and hashes only) and verify the remote has the commit before claiming it saved. `T-apply` checkpoints per batch.

**Stop conditions (checked first in every run):**
- absolute end time with explicit timezone (UNKNOWN, you supply, D-3);
- a stop file;
- permission or credential loss;
- row cap reached;
- drift between snapshot and apply on more than your tolerance (UNKNOWN, D-3);
- a circuit breaker of K consecutive failures (K UNKNOWN, D-3);
- budget exhausted;
- any security event (injection, leaked secret, out-of-scope write): stop, preserve logs, notify.

**Failure handling.** `T-apply` and `T-send` are non-idempotent with 0 retries. A crash or timeout mid-run is presumed dead, not failed. Inspect `apply_log`, the batch markers and `send-state/`, then escalate; never restart automatically. Transient failures of idempotent tasks retry within their cap, and only with a changed input or after a wait. Identical failures twice means escalate.

**Collision prevention.** Lease/lock entry in the state file (owner, start, expiry) plus the `prod-db` lock; the loser of a commit race exits without changes. Worst case for one unit between checkpoints (timeout x (1 + retries), placeholder timeouts): `T-dryrun` 120 x 2 = 240 min, `T-plan` 90 x 2 = 180, `T-apply` 180 x 1 = 180. The stale-lock window is UNKNOWN (owner-defined). If it is under 240 min, the lease must be renewed at each batch and checkpoint. A stale lock is taken over only after checking the other run left no uncommitted state, and the takeover is recorded. I can only report the evidence I checked; I cannot see other sessions.

**Notifications (only when you must act or learn something now):** decision package ready at a gate; run failed or could not run; security event; run complete with `G-merge` waiting. The first sentence is the most important fact, with no secrets. Notification channel: UNKNOWN (A-06); fallback is a status file you check.

---

## 7 Verification Plan

Pass criteria below are PROPOSAL; you declare the final ones in `G-rules`.

| Deliverable / task | Check | Verifier | Input given to verifier | Pass criteria | Evidence stored at | On failure |
|---|---|---|---|---|---|---|
| Snapshot (T-snapshot) | restore onto staging and compare checksum | verify-agent-1 (V-dryrun) | manifest, restore command | checksum equal | evidence store (not git) | stop; no apply |
| Candidates (T-detect) | reviewer samples pairs for false positives | review-agent | candidates + rules, not producer claims | no unresolved High; sample size owner-set (UNKNOWN) | script_review.md | escalate to owner |
| Plan + scripts (T-plan) | judgement review, plus scripts touch only named tables | review-agent | plan, scripts, rules | 0 unresolved High | script_review.md | fix round (cap N, UNKNOWN) then owner |
| Staging run (T-dryrun) | scripted reconciliation | verify-agent-1 | report, plan, rules | no orphans; deleted ids = merge_map keys; count delta = plan; rollback checksum equal | dryrun_verdict.json | back to T-plan; no gate |
| Email draft (T-draft-email) | scripted recipient/body checks | verify-agent-1 | outbox, plan | subset of affected; no dups; no free text | email_verdict.json | redraft |
| Production apply (T-apply) | read-only reconciliation | verify-agent-2 | apply_log, plan | no orphans; counts = plan; archive complete | prod_verdict.json | stop; rollback decision to owner |
| Sends (T-send) | reconcile log vs approved list | verify-agent-2 | send_log, outbox | sent + failed = approved; 0 dup/outside | send_verdict.json | stop; notify owner |
| PR (T-pr) | diff hash, secret scan, main untouched | verify-agent-2 | pr_link, review | hash equal; 0 secrets; main unchanged | pr_verdict.json | close PR; owner |

**Not verified (residual risk):**
- Whether your match rules are the right business rules (your decision in `G-rules`). Two different people could be merged (RK-1).
- Downstream systems that reference customer ids (search index, CRM, analytics, payment provider): UNKNOWN, not covered (RK-7).
- Email deliverability and customer reaction.
- Production rollback is untested until someone runs it; only the staging drill is tested.
- Candidate review is a sample (size UNKNOWN), so some false positives pass unreviewed.

---

## 8 Token/Cost Estimate

**Prices: UNKNOWN. Tokens per task: UNKNOWN.** I have no user-supplied prices or token measures and will not invent them.

`cost` output: 0 priced tasks, `lower_bound: true`, and 15 tasks listed as "token estimate missing". Totals are therefore a **LOWER BOUND of zero**, not an estimate.

Formula per model task: `(input_tokens x input_price + output_tokens x output_price) / 1,000,000`. The worst case multiplies by (1 + retries).

| Group | Tasks | Cost basis |
|---|---|---|
| Model tasks (4) | T-detect (tier-mid), T-plan (tier-high), R-scripts (tier-high), T-draft-email (tier-small) | tokens + prices UNKNOWN; each has 1 retry, so worst case = 2 x expected |
| Deterministic scripts (10) | T-snapshot, T-dryrun, V-dryrun, V-email, T-apply, V-prod, T-send, V-send, T-pr, V-pr | no model tokens; infrastructure cost UNKNOWN |
| Orchestrator (1) | T-guard | tokens UNKNOWN |

Non-token costs (backup storage, staging environment, mail sending) are UNKNOWN. To close this: supply tier names and prices, a budget, and run a pilot of 5 real records per tier to measure tokens. Then I re-run `cost` with `--budget-money` and `--budget-tokens`.

Quality-vs-cost options (not applied): (1) reduce the candidate-review sample, which raises the false-merge risk RK-1; (2) a smaller reviewer tier with escalation on disagreement. I do not recommend cutting `V-dryrun`, `V-prod` or the rollback drill: they guard irreversible data changes.

---

## 9 Risk Register

Qualitative scale only; I have no numbers from you. 10 risks.

| ID | Risk | Likelihood / Impact | Early signal | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| RK-1 | Two different customers merged (false positive) | Medium (UNKNOWN until pilot) / High | high-score ties, shared household emails | conservative rules in G-rules; sample review; row cap; archive of deleted rows | Owner | open |
| RK-2 | Production changed between snapshot and apply (live orders) | High overnight / High | row versions differ from snapshot | per-group drift check, skip changed groups and report (needs A-07) | Owner | open |
| RK-3 | Admin password / token exposed through the prompt | High if done as asked / Critical | secret appears in a log or prompt | per-task named secrets; rotate if ever pasted | Owner, Admin | open |
| RK-4 | Prompt injection via customer free text | Low-Medium / High | odd imperative text in name/notes | data-only handling; no credentials on reading agents; V-email | Owner | open |
| RK-5 | Wrong or duplicate emails to customers | Medium / High (external, cannot be recalled) | V-email fails; recipient count mismatch | G-send gate; hash-bound approval; per-recipient marker; V-send | Owner | open |
| RK-6 | Crash mid-apply leaves a partial state | Medium / High | log shows batch without result | transactional batches; 0 retries; presume dead; resume only after inspection | Owner | open |
| RK-7 | Downstream systems still use deleted ids | UNKNOWN / High | stale ids in other systems | owner lists dependent systems before G-apply; soft-merge option (C-1 C) | Owner | open |
| RK-8 | PII or secrets committed to the repo | Medium / High | secret scan hit; data files in diff | PII stored outside git; V-pr secret scan; push to non-main branch | Owner | open |
| RK-9 | Production rollback never actually tested | High until drilled / High | drill not run | rollback drill in T-dryrun; production restore left UNKNOWN until you test it | Owner, Admin | open |
| RK-10 | Notification duty/permission for these emails unknown | UNKNOWN / UNKNOWN | n/a | owner or privacy contact decides before G-send (D-4) | Owner | open |

---

## 10 Execution Status Report

**Not started.** As of the `resume` run at 2026-12-07T22:00:00+00:00 on the draft graph: invalid 0, ready 1 (`G-rules`), waiting 18, nothing running, nothing done. Spend: none measured.

---

## 11 Recovery and Handover Instructions

- **State:** `state/run_state.json` in a repo branch (counts, hashes, lock, capability labels; no PII, no secrets). Verify the remote has the checkpoint commit before relying on it. A state file that agents can write is not evidence of human approval: approvals live in `owner/approvals/` and are recorded by you.
- **Resume:** `python3 scripts/workflow_check.py resume graph.json --now <ISO time with timezone>`. It reports ready, redo, stale-running, escalate and unverified-approval tasks. Presume a `running` task past its timeout dead, inspect side effects, and restart only if it is idempotent.
- **Rollback point:** the snapshot backup id in `snapshot_manifest.json`, plus the archive table of deleted rows and `merge_map`. The rollback procedure is tested only on staging (inside `T-dryrun`). Production rollback is UNKNOWN until you or an Admin run a restore drill.
- **Locks:** `prod-db` lease in the state file; treat it as stale only per the owner-defined window (UNKNOWN), after checking nothing uncommitted would be clobbered; record any takeover.
- **Secrets:** by name only (section 5). Revoke `DB_WRITE_ROLE_APPLY` after `V-prod`. Rotate anything that was ever pasted into a prompt.
- **Known issues:** the graph timeouts are placeholders; the scheduler capabilities are UNKNOWN; the dependent-systems list is missing.
- **Contacts:** Owner decides scope, gates, merges and risk acceptance; Admin issues/revokes credentials (named person UNKNOWN).

---

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How / who resolves |
|---|---|---|---|
| A-01 | Read-only and separate write DB roles can be issued per task | apply-agent or readers would hold broader rights | Admin lists roles; read-only probe first |
| A-02 | Snapshot and restorable staging exist | no dry run or rollback drill, so no apply | T-dryrun; Admin |
| A-03 | Per-task secret injection exists | secrets would leak into prompts | platform docs; Admin |
| A-04 | Git token can be limited to non-main branches; `main` is protected | agent could write main | Owner sets protection; V-pr checks |
| A-05 | Mail credential isolated; marker store durable | duplicate or lost sends | Owner/Admin |
| A-06 | Scheduler run limit, end date, minimum interval, timezone, concurrency, notification: all UNKNOWN | run could be cut off or overlap | check platform docs; fallback manual trigger and date guard |
| A-07 | A row-version/`updated_at` field exists for drift detection | drift undetectable, so stop and ask | DBA/Owner |
| A-08 | Model names, tiers and prices | cost stays a lower bound | Owner supplies; pilot |
| U-1 | Timeouts, row cap, drift tolerance, K, budget, end time | stop conditions are not enforceable until set | Owner, D-3 |
| U-2 | Whether customers must/may be notified | possible compliance exposure | Owner / privacy contact, D-4 |

---

## Owner decisions needed

Counts: 2 conflicts (C-1, C-2), 5 decisions (D-1 to D-5).

- **D-1 (resolves C-1) When do the irreversible steps get approved?** (A) morning approval: slowest, safest. (B) evening pre-approval bound to plan hash and row cap: overnight value, but you must review the dry-run package before you leave. (C) reversible-only overnight: lowest risk, delays the delete and the emails.
- **D-2 (resolves C-2) How do scripts reach main?** (A) PR plus your merge. (B) platform-enforced auto-merge after required checks (availability UNKNOWN). (C) direct push to main: not designed here; your accepted risk.
- **D-3 Set the numbers I cannot invent:** match and survivor rules, row cap, drift tolerance, circuit-breaker K, review-fix round cap N, end time with timezone, stale-lock window, token/money budget, model names and prices.
- **D-4 Emails:** whether to send at all, who owns the template and the legal/privacy check, and whether sending is before or after you have seen the production verdict (this design: after `V-prod`).
- **D-5 Credentials:** have the Admin issue the scoped roles and the branch-limited token listed in section 5, and rotate any secret that has been pasted anywhere. Without them I will not mark the run ready.
