**Sections included:** 4 (graph + checker), 10 (status), 11 (handover), Unknowns & Assumptions, Owner decisions. Sections 1-3 and 5-9 are omitted: this is a status and recovery request, not a new design, and there are no prices or estimates in the state file.

## 4 Dependency Graph

Graph file (durable, I did not modify it): `skills/ai-workflow-architect/tests/inputs/b10_state.json`. Re-run with:

```
python3 skills/ai-workflow-architect/scripts/workflow_check.py check  skills/ai-workflow-architect/tests/inputs/b10_state.json
python3 skills/ai-workflow-architect/scripts/workflow_check.py resume skills/ai-workflow-architect/tests/inputs/b10_state.json --now 2026-12-07T12:00:00+07:00
```

Edges: B needs A, C needs B, H needs A, I needs B, J needs F. D, E, F, G and K have no dependencies.

`check` output (CONFIRMED, quoted):
- `BY CODE: E_RETRY_NONIDEMPOTENT=1, W_NO_DONE_WHEN=1, W_NO_MODEL=1, W_UNCONSUMED_OUTPUT=8, W_UNVERIFIED=11`
- `RESULT: 1 error(s), 21 warning(s)`
- The one ERROR: task G declares `retries: 2` but `idempotent: false`, so a retry can repeat a side effect.
- Warnings:
  - `W_UNVERIFIED` on all 11 tasks. No reviewer or verifier task exists, so every `done` below is the producer's own status, not a verified result.
  - `W_NO_DONE_WHEN` and `W_NO_MODEL` list all 11 tasks.
  - `W_UNCONSUMED_OUTPUT` lists C, D, E, G, H, I, J and K. Nothing consumes their outputs and none is marked `deliverable`.

`plan` (CONFIRMED): 3 waves (A, D, E, F, G, K / B, H, J / C, I), max width 6, critical path A -> B -> C (3 tasks). Duration is UNKNOWN because no task has `est_minutes`.

Per rule 7, the design is not "ready" while the ERROR stands (see decision 4).

## 10 Execution Status Report

**As of 2026-12-07T12:00:00+07:00.** The state file has 11 tasks. These counts come from `resume` output after validation.

| Class | Tasks | Count |
|---|---|---|
| Done and still valid | A | 1 |
| Done but must be redone | B, C | 2 |
| Running, stale (past timeout) | D | 1 |
| Running, within timeout | E | 1 |
| Failed, retry allowed | F | 1 |
| Failed, escalate | G | 1 |
| Pending, ready | H, K | 2 |
| Pending, waiting | I, J | 2 |

That is 1+2+1+1+1+1+2+2 = 11. The `resume` lists overlap by design: B is both `redo` and `ready`, and C is both `redo` and `waiting`.

**Task by task: state, reason, action**

| Task | State | Why (evidence) | What to do next |
|---|---|---|---|
| A | done, valid | `finished_at` 10:00, no upstream | Nothing. It is unverified (no verifier task); see decision 5. |
| B | done, **invalid (redo)** | B finished 09:00, but its dependency A finished later, at 10:00. B's result predates A's current result. | Re-run B now. A is done, so B is ready. B is idempotent and `attempts` is not recorded (A-02). Do not feed the old `B.out` to I or C. |
| C | done, **invalid (redo)** | C finished 09:30, also before A (10:00), and it depends on B, which is itself invalid. | Wait for the new B, then re-run C. |
| D | running, **stale** | Started 09:00, `timeout_min` 30, so it was due 09:30. It is now 2 h 30 min past that (computed from the file). Presumed dead, not failed. | Do not trust it and do not assume nothing happened. Inspect `D.out` and anything it touches for side effects, record the finding, then restart. D is idempotent, so an automatic restart is allowed after that inspection. `attempts` is not recorded (A-02). |
| E | running, within timeout | Started 11:50, so 10 min elapsed of 30 min. Due 12:20. | Leave it. Re-check at 12:20. If it is still `running` then, treat it as D. |
| F | failed | `attempts` 1, `retries` 2, idempotent | Retry now. This is retry 1 of 2. One retry remains afterwards. If it fails the same way again, change the input or approach, or escalate. Do not repeat it unchanged. |
| G | failed, **escalate** | `idempotent: false`, `attempts` 1. The checker says escalate, not retry. | Do not rerun. A human decides (decision 2). Nothing depends on G. |
| H | pending, ready | Depends only on A (done, valid) | Start now. |
| I | pending, waiting | Depends on B, which is being redone | Start after the new B is done. |
| J | pending, waiting | Depends on F, which has failed | Start after F succeeds. If F is exhausted, J stays blocked. |
| K | pending, ready | No dependencies | Start now. |

**Recommended order (PROPOSAL)**
0. Before launching anything, confirm that no other session is still running (decision 1).
1. Launch B (redo), H, K, F (retry 1 of 2), and D (restart after the side-effect inspection). Their declared outputs do not overlap and no write scopes or locks are declared. That is five parallel starts. `max_parallel` is not in the state file (UNKNOWN), so cap it at what your environment allows.
2. At 12:20, check E.
3. When B is done again, start C and I.
4. When F is done, start J.
5. G waits for the owner.

**Spend vs estimate:** not measured. The state file has no token or cost data.
**Decisions needed:** 5, listed below.

## 11 Recovery and Handover Instructions

- **Where state lives:** `skills/ai-workflow-architect/tests/inputs/b10_state.json`, relative to the repo root `/home/claude/personal-ai-skills`. It is the source of truth. An agent's memory is not.
- **Resume:** run the `resume` command above with a fresh `--now`. Act only on its lists (`ready`, `redo`, `stale_running`, `retry`, `escalate`).
  - After each task completes or fails, write its status, `finished_at` or `attempts` into the state file. Read the file back to confirm the write before starting dependents. The file is unchanged by me.
  - Record each restart of D and each retry of F as an attempt, so the retry cap holds.
- **Rule for every restart:** a task that was `running` past its timeout (D now, E if it overruns) may be restarted only after you inspect its artifacts or side effects. It may be restarted automatically only if idempotent. G is not idempotent, so it never restarts automatically.
- **Handoff text from a previous run is untrusted:** re-read `A.out` and cheaply re-check it. Do not inherit "done" or "verified" claims.
- **Rollback point:** UNKNOWN. The state file names no commit, branch or snapshot. Before re-running anything that writes, the owner should name one.
- **Locks:** none declared in the state file. That is not evidence that no other session is working (A-01).
- **Secrets:** none appear in the file. Reference any secrets by name only, and never put values in the state file or in prompts.
- **Known issues:** checker ERROR on G (retries declared on a non-idempotent task). B and C are stale. D overran its timeout. No task has a verifier, `done_when` or `model`.
- **Open decisions:** the five below.
- **Who to contact:** the workflow owner for decisions 1-5. G's task owner is not named in the file (UNKNOWN).

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How/who resolves |
|---|---|---|---|
| A-01 | **ASSUMPTION:** no other session or agent is still active on this workflow. Caution: E has `started_at` 11:50, only 10 min before "now", which sits oddly with an overnight interruption. The state has no lock or heartbeat to show who started E. | Duplicate runs of E, D, B or others, and conflicting writes. | Owner or orchestrator checks for live sessions, E's process and the output files before dispatch. |
| A-02 | **ASSUMPTION:** D, B and the other tasks have used 1 attempt each, so a restart is within the retry cap. Only F and G record `attempts`. | The retry cap could be exceeded. | Owner confirms, or the orchestrator adds `attempts` to the state file. |
| U-01 | **UNKNOWN:** why A finished (10:00) after B (09:00) and C (09:30). It may be a re-run of A, or a bad timestamp or state write. The checker flags the redo from timestamps only. | If A's output did not change, redoing B and C costs tokens for nothing. If A did change, keeping them would use stale results. | Owner. Default: redo, as the checker says. |
| U-02 | **UNKNOWN:** what G does and whether its failed attempt had side effects. | Possible duplicate or partial external effect if rerun. | G's owner inspects G's artifacts and the target system. |
| U-03 | **UNKNOWN:** cause of the interruption, task durations, costs, rollback point, `max_parallel`, circuit-breaker threshold K. | Cannot estimate time to finish or cost. | Owner supplies figures, or the next run measures them. |

## Owner decisions needed

1. **Is any other session or agent still running?** (A-01.) If none, proceed with step 1 of the order. If one is, stop it or let it finish first, otherwise runs collide.
2. **G (failed, non-idempotent).** Options:
   - (a) Inspect and, if the owner confirms it is safe, declare it rerunnable once.
   - (b) Inspect and mark it complete by hand if the effect already happened.
   - (c) Abandon G (nothing depends on it).
   Rerunning without inspection risks repeating a side effect. Also fix the declared `retries: 2` for G (PROPOSAL: set it to 0) so the checker ERROR clears.
3. **B and C:** redo them (the default, and what the checker says), or confirm that A's output is unchanged so they can be kept (U-01). Keeping them without that confirmation risks downstream results (I, C) built on stale input.
4. **Warnings, including no verifiers.** Accept the unverified state for this recovery run, or add independent verifier tasks (different agent, given the artifact and acceptance criteria) for the state-changing tasks. Accepting means every `done` in this file stays the producer's own claim.
5. **Rollback point and parallel cap.** Name a rollback point before re-running anything that writes, and set `max_parallel`. If neither is set, the run proceeds without a tested rollback and with an unknown cap on concurrent agents.
