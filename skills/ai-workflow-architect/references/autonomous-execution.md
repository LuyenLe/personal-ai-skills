# Autonomous execution reference (scheduled, recurring, unattended)

## 0. Principle
An unattended run has no one to ask. It must (a) be bounded, (b) leave verifiable state, (c) never need more authority than it was given, (d) tell a human when something needs them, and stay quiet otherwise.

## 1. Scheduled tasks
Design: trigger (time/recurrence/event), prompt (self-contained: the run starts with no memory of earlier runs), environment, permissions, outputs, notification path. The run prompt names the state file/branch it must read first. Check what the platform actually supports before promising anything: end date, minimum interval, timezone handling, retries on failure, concurrency control, notification channels - each `UNKNOWN` until shown by the tool description or a test. If an end date is unsupported, say manual deactivation is required (and put a date guard inside the prompt as defence in depth). Do not create, edit or duplicate schedules yourself unless the owner asked and the tool is available; scheduled runs must not create further schedules unless explicitly authorised.

## 2. Recurring workflows
Each run is finite: read state -> pick the highest-priority unfinished unit -> work -> verify -> checkpoint -> exit. No waiting, polling or self-re-invocation inside a run. Work selection rule written down (resume in-progress first, then fixes to earlier results, then next unit). A run that finds nothing to do exits silently (no "all well" reports with no new information). Each run's output is appended once; do not repeat unchanged status.

## 3. Checkpointing and state persistence
- State file in version control (or another store verified writable by the next run): per-unit status, current branch/commit, last successful checkpoint, lock, open blockers, next action.
- Checkpoint rhythm: after each completed unit and at ~80% of the run's time/usage budget; commit and **verify the remote has it** before claiming it saved.
- A checkpoint records only what was verified; a half-finished unit is `NEEDS_IMPROVEMENT/IN_PROGRESS` with what remains.
- Usage/limit exhaustion: checkpoint first, then exit; the next run resumes. Never "finish quickly" by skipping verification.

## 4. Idempotency
A re-run of the same step with the same input must not duplicate side effects: use create-if-absent, upsert by key, check-then-act with a recorded marker, deterministic output paths, "already done" detection from state. Non-idempotent steps (send message, charge, publish, delete) are irreversible tasks: gated, never auto-retried, protected by a recorded intent+result marker so a resumed run does not repeat them.

## 5. Collision prevention
You cannot assume visibility into other sessions. Use evidence you can verify: a lock/lease entry in the state store with owner, start time, expiry; branch and commit activity; open pull requests; work-in-progress markers.
- Acquire: read lock -> if free or expired (stale-lock rule: older than the owner-defined window with no heartbeat/checkpoint) write own lock -> push/commit -> verify. A race between two runs is detected by the push/commit conflict; the loser exits without changing anything else.
- Size the lease/stale window to the worst case of one unit between checkpoints, including retries (sum of timeout x (1 + retries) of the tasks in the unit), or renew the lease inside long tasks; a lease shorter than that lets a live run be taken over as stale. State the worst case and the cap you chose, and if worst case exceeds the cap say so and what happens (renewal, shorter units).
- Release at the end; renew at each checkpoint. A stale lock may be taken over only after checking that the other run left no uncommitted state you would clobber; record the takeover.
- Different units on different branches reduce collisions; never force-push over another session's work.
- Never state that you verified all sessions; say what evidence you checked.

## 6. Deadlines and stop conditions
Write them as checkable conditions: absolute end (timezone explicit), a stop file/flag, "all units completed with evidence", permission loss, security/data-integrity event, budget exhausted. Check them first in every run (guard). Near a deadline: finish the current unit rather than starting a new one, and report honestly what is incomplete; never relabel incomplete work as complete.

## 7. Failure reporting and escalation
- Notify only when a human needs to act or learn something now: condition the owner is watching for occurred; error they would fix; result they waited for; the run could not run at all (access denied, command failed, stuck). Quiet otherwise.
- Message: first sentence = the most important fact; then evidence, impact, what you did, what you recommend, what you need from them. No secrets in notifications.
- Escalation ladder: retry (idempotent, capped) -> alternative independent work -> checkpoint + stop + notify with a decision package. Irreversible or out-of-authority actions are never "escalated by doing them".
- A failure that is not recorded in the state file did not happen as far as the next run is concerned: always write it.

## 8. Verify capabilities, do not assume
List the scheduler's maximum run duration (per-run timeout) explicitly as UNKNOWN in the capability table next to end date, minimum interval, timezone, concurrency control and notification.
Before relying on: file system persistence between runs, network access, ability to push to a repo, a notification tool, a scheduler's end-date feature, subagent availability, access to another session's state - check tool descriptions or perform a harmless probe (read-only first). Record result with date in the state file (`capability: verified | assumed | unavailable`). Design each dependency with a fallback. Environment facts can change between runs: re-verify cheaply at the start of every run for the ones the run needs.
