# Where we are: overnight run, state as of 2026-12-07T12:00:00+07:00

Sections omitted because this is a STATUS/recovery request: Workflow Architecture, Role Matrix, Permission Matrix, Cost, Risk Register. The state file has no information for them. The graph itself has no verifier tasks (see U-3).

Source: `skills/ai-workflow-architect/tests/inputs/b10_state.json` (11 tasks). The classification below is `CONFIRMED` by `workflow_check.py resume ... --now 2026-12-07T12:00:00+07:00` (output quoted in the tool log). It reflects only the statuses and timestamps in the file. I have not seen any process, artifact or log.

## 10. Execution Status Report

**Counts by recorded status (11 tasks):** done 3 (A, B, C), running 2 (D, E), failed 2 (F, G), pending 4 (H, I, J, K).

**Counts after the resume check (what is actually true):**

| Resume class | Tasks | Count |
|---|---|---|
| Done and still valid | A | 1 |
| Done but invalid, must redo | B, C | 2 |
| Running and past timeout (presumed dead) | D | 1 |
| Running within timeout (leave alone) | E | 1 |
| Failed, retry allowed | F | 1 |
| Failed, escalate to a human | G | 1 |
| Ready to start now | B (redo), H, K | 3 |
| Waiting on an unfinished dependency | C, I, J | 3 |

The checker lists B in both "redo" and "ready". It lists E nowhere, because E is a healthy running task. Each of the 11 tasks appears exactly once in the first table: A, B, C, D, E, F, G, plus H, I, J, K (waiting or ready).

**Why each task is in its class (evidence from the file):**
- **B and C are invalid although marked done.** B depends on A. B finished at 09:00, but A finished at 10:00, so B was built on an A output that has since been replaced. C depends on B and finished at 09:30, so it inherits the problem. Done does not mean valid here. Why A ran again after B is `UNKNOWN`; the file does not say.
- **I** depends on B, so it cannot start until B is redone. **J** depends on F, which has failed.
- **D** started 09:00 with a 30 min timeout, so it expired at 09:30. It has been "running" for 150 minutes. It is presumed dead, not failed. It is declared idempotent, so a restart is allowed once side effects are checked.
- **E** started 11:50. It is 10 min in, with 20 min left, and times out at 12:20. It is within its limit.
- **F** has 1 attempt used and a cap of 2 retries, and is idempotent. A retry is allowed.
- **G** is **not idempotent**, has failed once, and has side effects of unknown extent. It must not be retried automatically.
- **A** is valid, but "done" is only the previous agent's claim. See step 1 below.

**Structural defects found by `check` (1 error, 19 warnings):**
- `ERROR E_RETRY_NONIDEMPOTENT`: G has `retries: 2` but `idempotent: false`. The configuration itself invites the unsafe retry. A tool or scheduler that obeys the file could repeat G's side effect.
- 11 x `W_UNVERIFIED` (every task changes state and nothing verifies it). 8 x `W_UNCONSUMED_OUTPUT` (C, D, E, G, H, I, J, K produce outputs no task consumes and none is marked as a deliverable). There are 8 of these only because the file does not say which outputs are deliverables. Treat them as a design gap, not a runtime problem.

## 11. Recovery and Handover Instructions

**Where state lives:** only in `b10_state.json`. Whether any other store exists (git, logs, artifact folder) is `UNKNOWN`. The file is the source of truth, not any agent's memory. Treat the file's `done` claims as untrusted until the cheap checks in step 1 pass.

**Do these in order. Do not launch anything before steps 0 and 1.**

**Step 0. Freeze and back up (about 2 min).** Copy `b10_state.json` to a timestamped backup. After every change below, write the state file and read it back to confirm.

**Step 1. Cheap checks on what the file claims.**
- A: confirm `A.out` exists and is non-empty. Record who or what re-ran A at 10:00 and why (`UNKNOWN` until you look).
- Locate where each task writes. The file declares no `reads/writes`, so the checker could not test for overlapping writes (`A-2`). Do not start parallel tasks until you have confirmed their write locations are disjoint.

**Step 2. Handle the stale and the live running tasks.**
- **D (presumed dead).**
  1. Check whether a process, session or lock for D is still alive. If it is, stop it first. Starting a second copy of a task that is still running would cause concurrent edits.
  2. Inspect `D.out` and any partial files or external effects.
  3. Keep partial output, labelled `partial`, for diffing.
  4. Then mark D `pending` and restart it. This is permitted because D is idempotent.
- **E (live).** Do nothing now. Check it again at **12:20**, its timeout. If it has reported done by then, accept it as done, subject to step 4. If it is still running at 12:20, treat it as D was treated: check for liveness and side effects before restarting. Do not restart it before 12:20.

**Step 3. Start the ready work.** This is the first wave. All four tasks are idempotent. Launch them in parallel only if step 1 showed disjoint write locations and the environment allows 4 concurrent agents (`A-3`). Otherwise run them in sequence.

| Task | Action | Notes |
|---|---|---|
| B | Redo from scratch against the current A output | Keep the old `B.out` as `stale`, for diff only. Never feed it onward. |
| H | Start (depends only on A, which is valid) | |
| K | Start (no dependencies) | |
| F | Retry, attempt 2 of the 2 allowed retries | Look at why attempt 1 failed first. If the cause is deterministic (bad input, not a transient error), retrying unchanged is a defect. Fix the input or escalate. |

D, once cleared in step 2, joins this wave (5 tasks if all are launched together).

**Step 4. Second wave, after the first wave completes and is checked.**
- **C**: redo after B finishes. C's old output stays `stale`.
- **I**: start after B finishes.
- **J**: start after F finishes successfully. If F fails again, J stays blocked and goes to the owner.

**Step 5. G: stop and escalate.** G failed with unknown side effects and is not idempotent.
1. Do not retry.
2. Inspect what G did before it failed. Check for partial writes or external effects.
3. Report to the owner, who decides: re-run (only once side effects are cleaned up or shown to be harmless), skip, or redesign G.
4. Edit the state file so G has `retries: 0` or equivalent. This clears the `E_RETRY_NONIDEMPOTENT` error. This is a PROPOSAL; I have not edited the file.
5. No other task in the file depends on G, so it blocks nothing else, but its output is part of the run's result.

**Step 6. Checkpoint and re-run the checker.** After each task completes, write the state, read it back, then run `workflow_check.py resume b10_state.json --now <ISO time>` again. Do not trust this status page after anything changes.

**Verification before the run is called complete (`PROPOSAL`).** Nothing in this graph verifies anything (11 `W_UNVERIFIED`). An agent that reports its own task as done is not evidence. For each redone or new output (B, C, D, F, H, I, J, K, and E when it finishes), add a verifier that is a different agent, or a deterministic check (tests, schema check, diff), given the artifact and acceptance criteria. The acceptance criteria are `UNKNOWN`; the owner must supply them.

**Rollback:** no rollback point is named in the file (`UNKNOWN`). The step 0 backup restores state only, not artifacts or external effects. Whether any task touched something external is `UNKNOWN`.

**Locks:** none declared in the file. Check for stale lock files or sessions left by D.

**Secrets:** none appear in the file. Do not put any into the state file or the handover.

**Known issues:** A re-run after B (cause unknown); D dead for 150 min; G unsafe retry configuration; no verifiers; no write scopes declared.

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How/who resolves |
|---|---|---|---|
| U-1 | Why A finished after B (10:00 vs 09:00) | A's current output may differ from what B and C used; it also hints that other upstream tasks changed | Owner or the run log |
| U-2 | Whether D and E are alive processes or just stale entries | Restarting a live D would cause a duplicate run or conflicting writes | Check processes, sessions and locks |
| U-3 | Acceptance criteria and verifiers for any task | Nothing can be called done on evidence | Owner supplies criteria; verifier tasks added |
| U-4 | Which outputs are deliverables; where outputs are stored | The 8 unconsumed-output warnings cannot be resolved | Owner |
| U-5 | What G did before failing | Possible duplicate or partial external effects | Inspect G's trail; owner |
| A-1 | State file timestamps and clock are correct, and the offset is +07:00 as written | Every stale/timeout decision shifts | Compare with system or log time |
| A-2 | Parallel tasks write to disjoint locations (not declared in the file) | Concurrent edits | Inspect actual write paths before launching in parallel |
| A-3 | The environment can run 4-5 agents at once; no `max_parallel` is given | Throttling or collisions | Owner or environment check |

## Owner decisions needed

1. **G.** Re-run after cleanup, skip it, or redesign it? Re-running risks repeating its side effect. Skipping leaves its output missing.
2. **F.** If attempt 2 also fails, J cannot run. Accept J as blocked or change F's input?
3. **Verification.** Which checks, and who or what does them, before B, C, D, F, H, I, J and K are accepted? Without a verifier the run can only be reported as "executed", not "verified".
4. **Parallel launch.** Confirm the first wave (B, H, K, F, and D after step 2) may run at once once write scopes are shown to be disjoint, or serialise.

--- tool log ---
```
$ python3 skills/ai-workflow-architect/scripts/workflow_check.py resume skills/ai-workflow-architect/tests/inputs/b10_state.json --now 2026-12-07T12:00:00+07:00
ready: ['B', 'H', 'K']
redo: ['B', 'C']
stale_running: ['D']
retry: ['F']
escalate: ['G']
waiting: ['C', 'I', 'J']
unknown: []
(exit 0)

$ python3 .../workflow_check.py check .../b10_state.json
ERROR E_RETRY_NONIDEMPOTENT: task 'G' retries 2x but is not idempotent
WARN x8 W_UNCONSUMED_OUTPUT (C,D,E,G,H,I,J,K); WARN x11 W_UNVERIFIED (A-K)
RESULT: 1 error(s), 19 warning(s)   (exit 1)
```
