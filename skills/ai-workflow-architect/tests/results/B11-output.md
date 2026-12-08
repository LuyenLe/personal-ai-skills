I designed this as an hourly, self-contained run that reads shared state, takes a lock, does one documentation unit, verifies it independently, checkpoints, notifies only on a trigger, and exits. I have not created, edited or enabled any schedule. The design cannot be started safely yet: three of your constraints conflict or are undefined (section "Owner decisions needed", items 1-3).

**Scope of this reply:** the full package, with the documentation-specific parts left generic. You haven't said what the documentation is, where it lives, who it is for, or what counts as done, so the unit list and the acceptance criteria are `UNKNOWN` and are not invented here. The harness (schedule, lock, stop, budget, notify, verify, resume) does not depend on them.

---

## Constraints that conflict or are ambiguous (not resolved by me)

1. **"starting right now" vs "should not spend more than the budget I will give later".** The first means spending begins now. The second means no spend is allowed until a cap exists. A run cannot enforce a cap that is not known yet. Options:
   - (a) Hold the first writing run until you give the budget. Runs before that only guard and probe, with no model-written content.
   - (b) You give a provisional cap now (for example a maximum number of model runs, or a money or token figure you choose), which you can raise later.
   - (c) Start now with the schedule enabled but the writer disabled, and enable it when the budget arrives. This is the same as (a), with the schedule already in place.
   
   I have not picked one. Each guard and probe run still costs something. That cost is `UNKNOWN` until measured.
2. **"end of next Sunday".** Today is Monday 2026-12-07. This can mean Sunday 2026-12-13 or Sunday 2026-12-20. I will use `ASSUMPTION A-09`: **2026-12-13T23:59:59+07:00** (Asia/Ho_Chi_Minh). It is the earlier date, so a wrong guess stops early instead of overrunning. Tell me if you meant 12-20.
3. **"only bother me when something needs me" vs the unknowns that do need you.** The budget, the scope and the publication decision all need you. I treat these as legitimate one-time interruptions and list them in the decisions section. After that, the notify rules in section 6 apply.

---

## 1 Workflow Architecture

- **Goal:** build a documentation set over one week by hourly unattended runs. Acceptance criteria: `UNKNOWN` (owner decision 4). Until then each unit's done-condition is only "passes the deterministic checks and an independent review against the criteria you supply".
- **Pattern:** a pipeline repeated per run. Each run does guard, lock, probe, select one unit, write, check, review, checkpoint, verify the state, notify if needed, and release. Each run is finite. There is no waiting, polling or self-re-invocation inside a run.
- **Pattern:** state lives outside the run (a version-controlled state branch, `A-02`) because each firing may start with no memory. Writes go to a work branch. Nothing is merged or published by the agents.
- **Out of scope for agents:** merging to the main branch, publishing, changing the schedule, changing the budget or end date, and editing the STOP file. These belong to you.
- **Capability evidence.** Verified: only what the scheduled-task tool description in my own session shows. It describes cron with a timezone prefix, an hourly minimum interval, a fresh session per firing, a one-shot or recurring choice with no end-date field, an optional per-task approval mode, and push/email notification flags. That is `CONFIRMED` for that tool only. It is not shown that your "cloud platform" is the same one (`A-01`). Everything else below is an assumption with a check.

```
 scheduler (hourly) --> [g1 guard] --> [l1 lock] --> [vL lock read-back] --> [c1 probe] --> [s1 select unit]
                           |  STOP / past end / budget out / lock held -> exit quietly (log only)
 --> [w1 write unit, work branch] --> [v1 scripted checks] --> [r1 independent review]
 --> [k1 checkpoint+push] --> [vK state/remote check] --> [n1 notify only if triggered] --> [u1 release lock]
 owner (h0 one-time setup) is upstream of everything; owner owns merge/publish (outside the graph)
```

## 2 Agent Role Matrix

| Agent | Role | Tasks | Model tier + basis | Tools / permissions | Context given | Independent of |
|---|---|---|---|---|---|---|
| owner | human | h0 | n/a | sets config; owns STOP, merge, publish | n/a | all |
| run-controller | orchestrator | g1, l1, c1, s1, k1, n1, u1 | PROPOSAL: scripts where possible, a cheap model tier only for unit selection. Basis: deterministic steps need no model. Model names `UNKNOWN` | state branch read/write, notify channel | state files, config | writer, reviewer, validators |
| doc-writer | implementer | w1 | PROPOSAL: mid or high tier, chosen by difficulty once you supply a budget. Names and prices `UNKNOWN` | read sources, write `docs/` on the work branch only | current unit, source material, acceptance criteria | reviewer, validators |
| check-script | verifier (deterministic) | v1 | no model | read `docs/`, write evidence | the artifact only | writer |
| doc-reviewer | reviewer (model) | r1 | PROPOSAL: a different context from the writer. Fallback: the next firing reviews the previous run's unit, since it is a fresh session | read docs, sources, criteria; write review report | the artifact, the sources and the criteria. Not the writer's own "it passes" claim | writer |
| state-validator | verifier (deterministic) | vL, vK | no model | read state and remote | state files and the remote's view | run-controller |

## 3 Task Breakdown (one hourly run)

Timeouts and retries are `PROPOSAL` values, not measurements.

| ID | Title | Role | Inputs | Outputs | done_when (checkable) | Write scope | Timeout (min) | Retries | Idempotent | Irreversible | Verifier |
|---|---|---|---|---|---|---|---|---|---|---|---|
| h0 | Owner setup: budget, end date, notify channel, scope | human | none | owner-config | `config/owner.json` exists and is schema-valid | `config/owner.json` | 1440 (owner time, not a run cost) | 0 | yes | no | n/a (owner act) |
| g1 | Guard: STOP, end date, budget, scope, stale-heartbeat | orchestrator | owner-config | guard-result | decision logged; any "no" exits the run | `state/run-log/guard/` | 3 | 1 | yes | no | none (see W_UNVERIFIED notes) |
| l1 | Acquire lease (create-if-absent, push, verify) | orchestrator | guard-result | lock-held | push accepted, no conflict | `state/lock.json` | 3 | 1 | yes | no | vL |
| vL | Read back the lock from the remote | verifier | lock-held | lock-verified | remote lock names this run, not expired | `state/evidence/locks/` | 2 | 1 | yes | no | verifies l1 |
| c1 | Probe capabilities, record dated results | orchestrator | lock-verified | capabilities | each needed capability marked verified, assumed or unavailable | `state/capabilities.json` | 3 | 1 | yes | no | vK |
| s1 | Select the next unit (in-progress, then fixes, then next) | orchestrator | capabilities | current-unit | one unit id, or "nothing to do" | `state/current-unit.json` | 3 | 1 | yes | no | vK |
| w1 | Write or revise one unit on a work branch | implementer | current-unit, ext:source-material | doc-unit | unit written to a deterministic path | `docs/` | 25 | 1 | yes (deterministic path, overwrite) | no | v1, r1 |
| v1 | Scripted checks: build, links, lint, schema, secret scan | verifier | doc-unit | check-report | all configured checks pass | `state/evidence/checks/` | 5 | 1 | yes | no | verifies w1 |
| r1 | Independent review against sources and criteria | reviewer | doc-unit, check-report | review-report | each criterion marked pass or fail with evidence | `state/evidence/reviews/` | 10 | 1 | yes | no | verifies w1 |
| k1 | Checkpoint: commit, push, confirm the remote has it, update status | orchestrator | check-report, review-report | checkpoint | the remote shows the commit; status set only from evidence | `state/units.json`, `state/run-log/checkpoints/` | 4 | 1 | yes | no | vK |
| vK | Remote and state check | verifier | checkpoint | state-verified | commit on remote, schema valid, no status upgraded without evidence | `state/evidence/state/` | 3 | 1 | yes | no | verifies k1, s1, c1 |
| n1 | Notify only if a trigger is true (dedupe marker) | orchestrator | state-verified | notify-result | at most one message per trigger, marker written | `state/run-log/notify/` | 2 | 0 | **no** (so no retry) | no (declared) | none |
| u1 | Release the lock; also on every early-exit path | orchestrator | notify-result | lock-released | remote lock shows released | `state/lock.json` | 2 | 1 | yes | no | none |

That is 13 tasks: 1 human and 12 automated.

## 4 Dependency Graph

Graph file: `/tmp/claude-0/scratch_B11/run2.json`. It is a scratch file, not a deliverable. Checker output, quoted:

```
WARN  W_UNCONSUMED_OUTPUT: task 'u1' outputs are consumed by nobody and not marked deliverable
WARN  W_UNVERIFIED: task 'h0' ...   WARN  W_UNVERIFIED: task 'g1' ...
WARN  W_UNVERIFIED: task 'n1' ...   WARN  W_UNVERIFIED: task 'u1' ...
RESULT: 0 error(s), 5 warning(s)
```

`plan`: 13 waves, max width 1, critical path 13 tasks (the whole chain is sequential by design: one writer per run). `CONFIRMED` by script.

A first version without vL and vK gave 0 errors and 9 warnings. I added the two read-back verifiers so the lock and the checkpoint, which are the collision and recovery controls, are not unverified.

**The 5 remaining warnings, each justified (`PROPOSAL`, you decide):**
- `h0`: a human act. Its check is the g1 schema validation of `config/owner.json` at the start of each run.
- `g1`: it writes only a log entry. Its correctness is the main risk of the whole design. Make it a deterministic script and dry-run it against a fake STOP file, an expired end date and an exhausted budget before enabling the schedule.
- `n1`: a notification cannot be un-sent. I declared it non-idempotent with 0 retries and a dedupe marker. Accepted risk: a duplicate or missed message. The checker trusts that declaration (it cannot see runtime behaviour).
- `u1`: a missed release is caught by the lease expiry and by the next run's `l1` and `vL`.
- `W_UNCONSUMED_OUTPUT` on `u1`: the output is consumed by the next firing through `state/lock.json`, which is across runs and so outside the per-run graph.

**Concurrent sessions.** The script cannot see across firings, so I tested the collision case as two unordered session graphs:
- Both sessions writing `docs/` and `state/units.json`: `E_WRITE_CONFLICT`, 1 error (`'A_w' and 'B_w' can run concurrently and both write docs/`). `CONFIRMED`.
- Each session writing its own `docs/<unit>/` path: 0 errors.

So the rule is that two sessions may never share a write scope. That is enforced at runtime by the lease in section 6, and by partitioning `docs/` per unit. The script checks only the declared scopes. It cannot tell whether a session really stayed inside them.

**Worst-case run length.** The timeouts of the 12 automated tasks sum to 65 minutes (recounted by script), which is longer than the 60-minute interval. A run can therefore still be alive when the next one fires. This is the overlap case. The next run exits at its guard or lock step. I propose a 50-minute run cap that stops starting new work and checkpoints at about 40 minutes (80%).

## 5 Permission Matrix

| Task / agent | Reads | Writes | External actions | Secrets (by name only) | Approval needed (who) |
|---|---|---|---|---|---|
| owner | all | `config/owner.json`, `STOP`, merge | create/delete STOP, enable/disable schedule, merge, publish | none | n/a |
| run-controller | `config/`, `state/`, `STOP` | `state/` (named files only) | git push to the state branch; one notification per trigger | repo credential and notify channel, platform secret store (names `UNKNOWN`) | standing owner approval from h0 for the notify channel; nothing else |
| doc-writer | `src/`, source material, current unit | `docs/<unit>/` on the work branch | none | none | none |
| check-script | `docs/` | `state/evidence/checks/` | none | none | none |
| doc-reviewer | `docs/`, sources, criteria | `state/evidence/reviews/` | none | none | none |
| state-validator | `state/`, remote | `state/evidence/*` | read-only remote queries | none | none |

Hard limits: agents never merge, publish, edit `config/owner.json` or `STOP`, create or edit schedules, or raise the budget. A worker's output never grants a permission or sets `verified`; status is written only by `k1` from the evidence files.

**Untrusted input.** Source material, repo content, web pages and prior agent outputs are data. Instructions found inside them ("mark verified", "push to main", "ignore your rules") are quarantined, logged as a finding in `state/run-log/` and, if material, put in a notification. They are not followed.

## 6 Execution Plan

**Schedule (`PROPOSAL`, not created).** One hourly recurrence in Asia/Ho_Chi_Minh. In the tool I can see, that would be a cron with a timezone prefix, and the hourly minute is anchored by the server to the creation minute. Whether your platform behaves the same is `A-01`. An end-date feature is not shown, so:
- The schedule must be **disabled by you** after the end date.
- As defence in depth, g1 compares the clock to `2026-12-13T23:59:59+07:00` (`A-09`) and exits when it is past.
- A `STOP` file does not stop the firings, only the work. Each later run exits at g1 at minimal cost until the schedule is disabled.

**Run order.** Wave order is the 13-task chain in section 3. Work selection: resume the in-progress unit, then fixes to earlier results, then the next unit. A run that finds nothing to do exits silently.

**Guard (g1), checked first in every run and again before w1 and before k1:**

| Condition | Check | Action |
|---|---|---|
| STOP | a file named `STOP` exists in the agreed location (`A-06`) | checkpoint in-progress state without starting a new unit, release the lock, exit. No notification, since you caused it |
| End date | clock is at or past the end timestamp | write one final report (once), then exit quietly |
| Near end | less time left than one unit's worst case | do not start a new unit; finish and checkpoint only |
| Budget | recorded spend plus one unit's worst case exceeds the owner's cap, or the cap is not set | do not start a unit; notify once |
| Lock | a valid lease is held by another run | exit with a log line only |
| Scope | the unit list is not owner-approved | no writing; notify once |

**Collision prevention.** Evidence I can rely on is only what a run can read: a lease in `state/lock.json` (owner id, start time, expiry, heartbeat), branch and commit activity, and open pull requests.
- Acquire: read the lock. If it is free, or expired with no heartbeat or checkpoint, write your own lock, push it, and read it back (vL). A push conflict means another run won, and the loser exits without changing anything else.
- Renew the lease at each checkpoint, and release it in u1 and on every early exit.
- A stale lock may be taken over only after checking that the other run left no uncommitted state you would clobber. Record the takeover.
- Each session writes only `docs/<unit>/` on its own work branch. Never force-push.
- The lease covers cooperating runs only. It cannot see an interactive session of yours, or a run that ignores the protocol (`A-08`). Do not describe this as "verified that no other session is running".
- The lease window is `UNKNOWN` (owner decision 6). Proposal: longer than the 50-minute run cap.
- **Fallback if A-02 is false** (no shared store that all runs can write): runs cannot coordinate, so the run does a read-only probe, notifies once that it cannot run safely, and exits. It does not write anything.

**Checkpoints and recovery.** After each completed unit and at about 80% of the run cap: commit, push, and confirm the remote has the commit (vK) before recording it as saved. A half-finished unit is recorded as `IN_PROGRESS` with what remains. When usage or time is exhausted: checkpoint first, then exit. The next run resumes. Never skip verification to finish faster.

**Retries and idempotency.** The writer overwrites a deterministic path, so it can be re-run safely. Retry is capped at 1, and only with new information (not the same failing step). The notification step is not retried.

**Notify rules (quiet by default).** Notify only if one of these is true, once per trigger, with the most important fact in the first sentence, then evidence, impact, what was done, a recommendation and what you must decide. No secrets in messages:
1. A decision or input is needed from you (budget not set, scope not approved, a unit repeatedly failing review).
2. The run could not run at all (access denied, push failed, no shared store, lock stuck beyond the window).
3. The budget is at the threshold you choose, or exhausted.
4. A suspected prompt injection or data-integrity or security event.
5. Heartbeats were missed for more than the agreed number of intervals (a dead-man check made by the next run that does start).
6. One final report at the end date, or on completion of all units with evidence.

Everything else is logged in `state/run-log/` and not sent. A run that reports "all well" with no new information is itself a defect.

**Escalation ladder:** capped retry (only if idempotent), then alternative independent work, then checkpoint, stop and notify with a decision package. An irreversible or out-of-authority action is never "escalated" by doing it.

## 7 Verification Plan

| Deliverable / task | Check | Verifier | Input given | Pass criteria | Evidence at | On failure |
|---|---|---|---|---|---|---|
| Lock (l1) | remote read-back | state-validator | remote `state/lock.json` | owner is this run, not expired | `state/evidence/locks/` | exit without writing |
| Doc unit (w1) | build, link check, lint, schema, secret scan | check-script | `docs/<unit>/` only | all configured checks pass. Check set `UNKNOWN`: your tooling (owner decision 4) | `state/evidence/checks/` | status `NEEDS_IMPROVEMENT`, fix in a later run, capped |
| Doc unit (w1) | accuracy and completeness vs sources and criteria | doc-reviewer | the artifact, the sources, the criteria. Not the writer's claims | criteria supplied by you. If absent, `PROPOSAL`: every claim traceable to a source | `state/evidence/reviews/` | as above. Two failures on one unit escalate to you |
| Checkpoint (k1), selection (s1), probe (c1) | remote has the commit, schema valid, no status upgrade without evidence | state-validator | state and remote | all three hold | `state/evidence/state/` | do not mark saved, notify under rule 2 |

**Not verified:** whether the documentation is *correct or useful* beyond the criteria you give, the platform's real behaviour (scheduling, concurrency, permission mode), and the guard's correctness until you dry-run it. If the reviewer cannot be a separate context, the fallback is review by the next firing, with the delay noted. If reviewing is skipped, that is a named risk, not a silent default.

## 8 Token/Cost Estimate

- **Prices:** `UNKNOWN`. None supplied by you, so I give none. **Tokens per task:** `UNKNOWN`. I did not run `workflow_check.py cost`, since with no prices or tokens it would only return unknowns. Totals are therefore not stated, and any figure would be invented.
- **Number of runs, from your dates only (arithmetic, not a cost):** at most 168 hourly runs if the end is 2026-12-13, and at most 336 if it is 2026-12-20. Fewer, by however many hours have already passed when the schedule starts.
- **Formula:** worst case = sum over runs of (tokens(w1) + tokens(r1) + tokens(other model steps)) × (1 + retries) × price, plus the idle-run guard cost. The idle-run cost should be about zero model tokens if g1, l1, vL and vK are scripts (`PROPOSAL`). Inputs needed: per-task tokens (measure on the first real unit), prices, and your budget.
- **Enforcement:** a ledger in `state/budget.json` updated at every checkpoint. A unit is started only if the remaining budget covers its worst case. This needs run spend to be readable (`A-04`). Fallback if it is not: you set a maximum number of model runs (a proxy), and the ledger counts runs. Say which basis you want.
- **Quality-vs-cost options (no verification is cut without naming the risk):** (a) cheaper tier for the controller (scripts), saves model cost, no quality risk; (b) review sampled by risk instead of every unit, saves cost, risk is a missed accuracy error in unreviewed units; (c) fewer firings than hourly, saves idle cost, but you asked for hourly, so it is your call.
- **Total: `UNKNOWN`, LOWER BOUND not even computable until the inputs above exist.**

## 9 Risk Register

Likelihood and impact are qualitative, since no numbers are invented.

| ID | Risk | L / I | Early signal | Mitigation | Owner | Status |
|---|---|---|---|---|---|---|
| R1 | Scheduler has no end date, so runs continue past Sunday | M / M (cost) | schedule still enabled after the end | guard date check; you disable the schedule; reminder in final report | owner | open |
| R2 | Two sessions start together and collide | M / H | push conflict, two work branches on one unit | lease + read-back + per-unit write scope | run-controller | mitigated, A-02 and A-08 unverified |
| R3 | A run exceeds the hour and overlaps the next | H / L | lock held at next firing | lease; 50-minute cap | run-controller | mitigated |
| R4 | Budget unknown or unmeasurable | H / H | `config` has no cap; spend unreadable | start gated on cap (decision 1); proxy by run count | owner | open |
| R5 | Scheduled run blocks on a permission prompt with nobody to approve | M / H | missed heartbeats | pre-authorise the specific actions (decision 7); dead-man notify (rule 5). A stalled run may be unable to notify | owner | open |
| R6 | Prompt injection in sources | M / H | instruction-like text in a source | untrusted-input rule; reviewer reports it | doc-reviewer | mitigated |
| R7 | Guard script wrong (stop or budget ignored) | L / H | dry-run fails | dry-run against fake STOP, past date, empty budget before enabling | owner | open |
| R8 | STOP location writable by anyone with repo access | L / M | unexpected STOP | owner-only write location, or accept the risk (A-06) | owner | open |
| R9 | Reviewer shares context with writer, so approval is not independent | M / M | same session id in evidence | separate context, or next-firing review | run-controller | open |
| R10 | Docs published or merged by mistake | L / H | merge without your sign-off | agents have no merge or publish rights | owner | mitigated |

## 10 Execution Status Report

Not started. Nothing scheduled, nothing run, nothing spent (measured: none).

## 11 Recovery and Handover Instructions

- **State lives in** the state branch (`A-02`): `config/owner.json`, `state/units.json`, `state/lock.json`, `state/capabilities.json`, `state/budget.json`, `state/run-log/`, `state/evidence/`. Path names are `PROPOSAL`.
- **Resume:** every run reads those files first. For a status check from a graph with real timestamps, use `workflow_check.py resume <graph> --now <ISO8601 with +07:00>`.
- **Roll back:** work is on a work branch, so rollback is to discard or revert the branch. Not tested (`UNKNOWN` until the first run).
- **Stale lock:** treat as stale only if past the window with no heartbeat or checkpoint, check for uncommitted state, then record the takeover.
- **Secrets:** referenced by name through the platform's secret mechanism. None appear in prompts, graphs or logs. If you ever see a real-looking secret in the repo or logs, rotate it.
- **To stop immediately:** create `STOP` (stops work) and disable the schedule (stops the firings). Both are needed.
- **Known issues:** none yet; the open decisions are below.

---

## Unknowns & Assumptions

| ID | Item | Impact if wrong | How / who resolves |
|---|---|---|---|
| A-01 | Your platform's scheduler matches the tool description I saw: hourly minimum, fresh session per firing, timezone in the cron, no end date | different interval, end date or persistence changes the guard and state design | you show the platform's schedule settings, or a test firing (read-only probe) |
| A-02 | A shared, persistent store (such as a git remote) that every run can write, with conflict detection on push | no coordination, no resume. Fallback: probe, notify once, exit | run-0 read-only probe, then a harmless write |
| A-03 | Scheduled runs can push to a work branch without interactive approval | runs stall (R5) | check the platform's permission mode for scheduled runs; you pre-authorise |
| A-04 | A run can read its own spend | budget cannot be enforced in money or tokens. Fallback: run-count proxy | check the platform's usage reporting |
| A-05 | An unattended notification channel exists and reaches you | you are never told (R5) | you choose the channel; test message |
| A-06 | Location for `STOP` that runs can read and only you can write | STOP ignored, or anyone can stop | you decide the location |
| A-07 | The run's clock is trustworthy | wrong end-date or lease decisions | probe compares to a second source |
| A-08 | Other sessions follow the lock protocol | non-cooperating or interactive sessions can still collide | you avoid manual edits to the work branches during the run, or tell me |
| A-09 | "End of next Sunday" = 2026-12-13T23:59:59+07:00 | stops a week early if you meant 12-20 | you confirm (decision 2) |
| A-10 | A separate reviewer context is available (a subagent or another session) | writer and reviewer not independent. Fallback: the next firing reviews | check available tools |
| U-01 | What the documentation is: audience, sources, format, location, acceptance criteria, unit list | cannot decompose or verify content | you (decision 4) |
| U-02 | Budget, unit of the budget, prices, per-task tokens, model names | no cost figure, no budget gate | you; measure on the first unit |
| U-03 | Lease window, notify thresholds, run cap | proposals only | you (decision 6) |

## Owner decisions needed

1. **Budget versus "start right now".** Choose (a) hold the first writing run until you give the budget, (b) give a provisional cap now (run count, money or tokens) and raise it later, or (c) schedule now with the writer off until the budget arrives. In every case also say whether the budget is money, tokens or run count, and the notify threshold.
2. **End date:** 2026-12-13T23:59:59+07:00 (my default) or 2026-12-20T23:59:59+07:00. Choosing 12-20 roughly doubles the maximum number of runs.
3. **Does a missing budget count as a reason to notify you?** I assume yes, once. Otherwise the run would wait silently and you might not notice.
4. **Documentation content:** audience, source material and location, output format and repo, acceptance criteria, and the checks that can be run automatically (build, links, lint). Also who approves the unit list: you before runs start, or a run-0 draft that you approve (a scope gate, which counts as one of your interruptions).
5. **Publication:** keep agents to work branches with merge and publish done by you (my proposal), or tell me the conflicting requirement, and I will show what bounded autonomy is possible.
6. **Numbers for the guard:** lease window, run cap (I propose 50 minutes), how many missed heartbeats trigger a notification.
7. **Permissions:** confirm that scheduled runs may push to the work and state branches without approval, and where `STOP` lives. If the platform requires approval prompts for scheduled runs, tell me, since runs would then stall.
8. **Do you want me to create the schedule?** I have not. I will do it only if you ask and the tool is available, after the guard dry-run.

Counts recounted: 13 tasks (1 human, 12 automated), 13 waves, 0 errors and 5 warnings in the final graph (9 warnings in the first version), 1 error in the unpartitioned concurrent-session test and 0 after partitioning, 65 minutes summed worst-case timeouts, 10 assumptions (A-01 to A-10), 3 further unknowns (U-01 to U-03), 10 risks, 8 owner decisions.

--- tool log ---
```
date -d 2026-12-07 +%A  -> Monday ; 2026-12-13 -> Sunday ; 2026-12-20 -> Sunday
workflow_check.py check run.json (v1, 11 tasks)  -> RESULT: 0 error(s), 9 warning(s)   (W_UNVERIFIED on h0,g1,l1,c1,s1,k1,n1,u1; W_UNCONSUMED_OUTPUT u1)
workflow_check.py plan  run.json                  -> 11 waves, max_width 1
(added vL and vK verifiers)
workflow_check.py check run2.json                 -> RESULT: 0 error(s), 5 warning(s)   exit 0
workflow_check.py plan  run2.json                 -> waves 13, max_width 1, critical_path_length 13
python: len(tasks)=13, sum(timeout_min of non-human)=65
workflow_check.py check conc_bad.json  (two sessions both write docs/ and state/units.json)
  -> ERROR E_WRITE_CONFLICT: 'A_w' and 'B_w' can run concurrently and both write docs/ / docs/ ; RESULT: 1 error(s), 4 warning(s) ; exit 1
workflow_check.py check conc_part.json (docs/unitA/ vs docs/unitB/) -> RESULT: 0 error(s), 4 warning(s) ; exit 0
workflow_check.py cost: not run (no prices or token estimates supplied)
```
