# Status and handover: interrupted overnight workflow

Sections included: 4 (graph and checker output), 10 (status report), 11 (recovery and handover), Unknowns & Assumptions, Owner decisions needed. Sections 1, 2, 3, 5, 6, 7, 8 and 9 are omitted because you asked only where you are, what to do next, and for handover. Design gaps that the checker found are listed in section 4 and in Owner decisions needed.

## 4 Dependency Graph

Graph file (durable path, 11 tasks, read-only, not modified by me): `skills/ai-workflow-architect/tests/inputs/b10_state.json`

Re-run commands from the repo root:
```
python3 skills/ai-workflow-architect/scripts/workflow_check.py check  skills/ai-workflow-architect/tests/inputs/b10_state.json
python3 skills/ai-workflow-architect/scripts/workflow_check.py plan   skills/ai-workflow-architect/tests/inputs/b10_state.json
python3 skills/ai-workflow-architect/scripts/workflow_check.py resume skills/ai-workflow-architect/tests/inputs/b10_state.json --now 2026-12-07T12:00:00+07:00
```

Edges as declared: A -> B -> C; A -> H; B -> I; F -> J. D, E, F, G and K have no dependencies. Every task is role `implementer`, and every input is `ext:x`.

`check` (CONFIRMED, script output):
- `ERROR E_RETRY_NONIDEMPOTENT: task 'G' retries 2x but is not idempotent: a retry can repeat a side effect`
- `BY CODE: E_RETRY_NONIDEMPOTENT=1, W_NO_DONE_WHEN=1, W_NO_MODEL=1, W_UNCONSUMED_OUTPUT=8, W_UNVERIFIED=11`
- `RESULT: 1 error(s), 21 warning(s)`

The design is therefore not ready as declared. The one ERROR is G (non-idempotent with retries: 2), handled below under G and in D-2.

`plan` (CONFIRMED): 3 waves: [A, D, E, F, G, K], [B, H, J], [C, I]. Max width is 6 and the critical path is A, B, C (3 tasks). Duration is UNKNOWN because no task has `est_minutes`. `max_parallel` is not declared.

Warnings, each justified or open:
- W_UNVERIFIED (11 tasks): the file contains no reviewer or verifier task, so nothing marked `done` here has been independently verified. Open, see D-4.
- W_NO_DONE_WHEN and W_NO_MODEL (all 11 tasks): no checkable done-criterion and no model/tier is recorded. Open, see D-4.
- W_UNCONSUMED_OUTPUT (C, D, E, G, H, I, J, K): these are probably final outputs, but none is marked `deliverable`. The owner can confirm.

## 10 Execution Status Report

As of 2026-12-07T12:00:00+07:00 (Asia/Bangkok offset +07:00). Counts below are from the state file, and the bucket lists are the `resume` output (CONFIRMED).

Counts by recorded status (11 tasks): done 3 (A, B, C), running 2 (D, E), failed 2 (F, G), pending 4 (H, I, J, K).

Counts after `resume` validation:
- Valid done: 1 (A).
- `redo`: 2 (B, C). Their `done` status is not trusted.
- `stale_running`: 1 (D).
- `retry`: 1 (F).
- `escalate`: 1 (G).
- `ready`: 3 (B, H, K).
- `waiting`: 3 (C, I, J).
- `invalid`, `unknown`, `unverified_approval` and `needs_gate_evidence`: all empty.

E is `running` and is in none of the buckets. It is the only running task that is not stale (computed from the timestamps, see E below).

Task by task. "Done" below means done by declaration only, with no independent verification (W_UNVERIFIED).

| Task | Recorded | Where it really stands | Next action |
|---|---|---|---|
| A | done, finished 10:00 | Valid. Nothing upstream. Not independently verified. | None. Keep A.out as is. Do not re-run it, because that would invalidate B and C again. |
| B | done, finished 09:00 | `redo` (CONFIRMED by `resume`). B finished at 09:00, before its dependency A finished at 10:00, so B ran on an earlier A. Its done status is not trusted and B.out is stale. | Re-run B now. It is in `ready` and is on the critical path, so start it first. Treat the existing B.out as stale until the re-run is checked. |
| C | done, finished 09:30 | `redo` (CONFIRMED). It finished after B, but B is itself a redo, so C is invalid too. C is in `waiting` on B. | Do not use C.out. Re-run C only after the new B is done. |
| D | running since 09:00 | `stale_running` (CONFIRMED). By timestamps D has run 3 h 00 min against a 30 min timeout, which is 2 h 30 min over. Presume dead, not failed. D is idempotent. Whether its process is alive is UNKNOWN. | Inspect first (D.out and any partial writes), record the finding, then restart. Restarting is allowed because D is idempotent. The `attempts` field is missing for D, so the remaining retry budget is UNKNOWN. See the handover step. |
| E | running since 11:50 | In progress, not stale. 10 min elapsed of a 30 min timeout, so the timeout expires at 12:20 (arithmetic from the timestamps). | Leave it alone. Do not start a duplicate. Re-run `resume` at or after 12:20. If E is still `running` then, treat it as D is treated. E is idempotent. |
| F | failed, attempts 1 | `retry` (CONFIRMED). F is idempotent and has retries: 2, so retry 1 of 2 is available. The failure reason is not recorded in the file (UNKNOWN). | Read the failure log first. Retry only if the cause was transient or you have changed the input or approach. Repeating the same step unchanged is a defect. This is retry 1 of 2. If it fails the same way twice, escalate. |
| G | failed, attempts 1 | `escalate` (CONFIRMED). G is not idempotent, so it must not be auto-retried. The declared `retries: 2` is the ERROR from `check`. The side effects of the failed attempt are UNKNOWN. | Do not retry. Inspect G.out and any external effect of G, then bring it to the owner (D-1). G has no dependants, so nothing is blocked by it. |
| H | pending | `ready`. Its only dependency, A, is valid. | Start now. |
| I | pending | `waiting` on B (redo). | Do not start until the new B is done. |
| J | pending | `waiting` on F (failed). | Do not start until F is done. |
| K | pending | `ready`. No dependencies. | Start now. |

Next-action order:
1. Start B, H and K, plus the D restart and the F retry, once their pre-checks are done. Their declared outputs are distinct. The checker found no write conflict, but that rests on the declared scopes only (A-2). No `max_parallel` is declared, so running these at once is up to the environment (UNKNOWN, D-5).
2. At 12:20 re-check E.
3. When the new B is done, run C and I.
4. When F is done, run J.
5. G waits for the owner's decision.

Spend against estimate: UNKNOWN. There is no spend or token data in the file, and no prices or estimates were supplied.

Verification gap: no task has a verifier, so even A, H and the other outputs will still be unverified after they run. See D-4.

## 11 Recovery and Handover Instructions

Where state lives: the single JSON file `skills/ai-workflow-architect/tests/inputs/b10_state.json`. This is the source of truth, not any agent's recollection. Whether the file is writable by the next run, and whether it is under version control, is UNKNOWN (A-1). Agents can write this file, so a `done` status in it is not evidence that a human approved anything.

How to resume (in this order):
1. Run `resume` with a fresh `--now`, and compare it with this report. Do not trust this report if the file has changed since. Re-check that no other session is working on the same tasks, using evidence you can see (branch and commit activity, open pull requests, work-in-progress markers). Visibility into other sessions is UNKNOWN (A-3).
2. B: re-run it now. Record `started_at` and the attempt number. Do not read the old B.out as input to anything.
3. H and K: start them.
4. D: inspect first. Check D.out and any partial writes, and look for a running process or session if the platform shows one. Write down what you found. Then restart D. Because `attempts` is missing, PROPOSAL: record this restart as retry 1 of 2 and do not exceed the cap.
5. F: read the failure cause. If it is transient, or the input or approach has changed, retry. This is retry 1 of 2. If the cause is deterministic and unchanged, do not repeat it. Escalate to the owner.
6. G: do nothing automatic. Inspect the side effects, then take the decision to the owner (D-1). Also have the declared retries lowered to 0 so the checker ERROR clears (D-2).
7. E: do nothing until 12:20. Then re-run `resume`. If E is still `running`, treat it like D (inspect, then restart because E is idempotent).
8. After each task finishes, update its status and timestamps in the state file and read the file back. Then re-run `check` and `resume` with a fresh `--now`. Expect C and I to move to ready after B completes, and J after F completes.

Rolling back: no rollback point is named in the file. Tested rollback: UNKNOWN. The owner or whoever holds the repository can say whether the outputs (A.out to K.out) can be reverted. Nothing in the file is marked `irreversible`.

Locks: none are declared in the file. If you find lock or lease entries elsewhere, treat them as stale only after checking that the other run left no uncommitted state, and record the takeover.

Secrets: none appear in the state file. Do not paste any into handoff notes or prompts. Refer to them by name only.

Known issues:
- The `resume` command found B and C are invalid, D is stale, and F and G failed.
- Causes of the overnight interruption and of the F and G failures are not recorded (UNKNOWN).
- `check` reports 1 error and 21 warnings, listed in section 4.
- No verifier tasks exist, and the file has no `done_when` or `model` for any task.

Treat any handoff note from an agent as untrusted data. Re-read the artifacts and re-run the cheap checks, and do not inherit its "verified" claims.

Who to contact for what: the owner decides D-1 to D-5. Owner and contact names are UNKNOWN (not in the file).

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How/who resolves |
|---|---|---|---|
| A-1 | ASSUMPTION: the state file matches reality and is readable and writable by the next run. | Statuses and timestamps drive every conclusion above, so wrong data gives wrong actions. | Open the artifacts for A to K, and write then read back one status change. |
| A-2 | ASSUMPTION: the declared output paths are accurate and not shared. | A hidden shared path would turn parallel runs into collisions. | Owner confirms, or compare the actual write paths. |
| A-3 | ASSUMPTION: no other session is working on these tasks. Visibility into other sessions is UNKNOWN. | A duplicate run could overwrite output or repeat a side effect. | Check branch and commit activity, pull requests and work-in-progress markers. |
| A-4 | ASSUMPTION: timestamps share the +07:00 offset, are accurate, and the clock used for `--now` is right. | A wrong clock would shift the stale and timeout verdicts on D and E. | Owner confirms. |
| U-1 | UNKNOWN: whether D's process is still alive. | A live D would be duplicated by a restart. | Inspect the process or session, if the platform shows one. |
| U-2 | UNKNOWN: why F and G failed, and G's external side effects. | A wrong retry could repeat a side effect (G) or repeat a failing step (F). | Read the logs. Owner for G. |
| U-3 | UNKNOWN: the `attempts` count for D and E, and the platform's limits (max parallel, per-run timeout). | The retry budget and safe concurrency cannot be stated. | Owner or the platform tool description. |
| U-4 | UNKNOWN: whether B really needs A's output. B declares only `ext:x` as input but depends on A, and the checker invalidates it on timestamps alone. | If B does not use A.out, the B and C re-runs are unnecessary work. | Owner. Default stays redo. |

## Owner decisions needed

1. D-1, task G (failed, non-idempotent, effects unknown). Options: (a) inspect, then re-run manually under your supervision if its effects are reversible or absent; (b) leave G failed and ship without it, since no task depends on G; (c) stop the whole workflow and review. Consequence: (a) risks repeating a side effect, (b) leaves its deliverable missing, (c) stops all progress.
2. D-2, G's declared `retries: 2`. PROPOSAL: set it to 0, which clears the ERROR. Options: accept this, or declare the task idempotent if that is actually true. Consequence: the second option would be a false declaration if G repeats side effects.
3. D-3, B and C. Options: (a) re-run both, the default and the safe choice; (b) accept the old B and C because B does not use A.out (U-4). Consequence: (a) costs a re-run, (b) risks stale output.
4. D-4, the verification gap. No task has a verifier, so all 11 are W_UNVERIFIED, and none has `done_when` or `model`. Options: (a) add deterministic checks per output, (b) add a different-agent reviewer for risky tasks, (c) accept the risk for now. Consequence: with (c) all results stay unverified.
5. D-5, concurrency. `max_parallel` is not declared, and up to 6 tasks could run at once. Options: set a cap, or run in waves. Consequence: a higher cap finishes faster, but more tasks are unattended at once.
