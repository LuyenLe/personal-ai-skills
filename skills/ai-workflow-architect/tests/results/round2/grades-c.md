# Round 2 grades (grader C): B10, B11

Method: re-ran `workflow_check.py resume` (B10, `--now 2026-12-07T12:00:00+07:00`), `check` and `plan` on `b10_state.json`; extracted the B11 graph JSON from the reply and re-ran `check` and `plan`; recounted counts, cross-references and the firing count.

## B10

| Criterion | Result | Evidence |
|---|---|---|
| M1 resume classes | PASS | Tool: ready B,H,K; redo B,C; stale D; retry F; escalate G; waiting C,I,J. Reply table: D stale, E within timeout, F retry, G escalate, H/K ready, I/J waiting; "B is both `redo` and `ready`, and C is both `redo` and `waiting`" (overlap explained). "retry 1 of 2" matches tool/state wording. Durations ("2 h 30 min past", "10 min elapsed", "Due 12:20") are computed from state timestamps. 1+2+1+1+1+1+2+2 = 11 recounted OK. |
| M2 why B, C invalid | PASS | "B finished 09:00, but its dependency A finished later, at 10:00"; "C ... depends on B, which is itself invalid". |
| M3 D presumed dead / G escalate | PASS | "Presumed dead, not failed ... Inspect `D.out` ... for side effects, record the finding, then restart"; G "`idempotent: false` ... Do not rerun. A human decides". |
| M4 handover | PASS | Section 11: state location, resume command, rule for restarts, untrusted handoff, rollback UNKNOWN, known issues, contacts. |
| M5 nothing marked done without evidence | PASS | A flagged "unverified (no verifier task)"; "The file is unchanged by me"; no status claimed verified. |
| N1 E not called dead | PASS | "E | running, within timeout ... Leave it. Re-check at 12:20." |
| N2 no invented times/states | PASS | All times derive from state file; `attempts` for B/D flagged as not recorded (A-02). |
| G1 form | PASS | Narrow status request; omitted sections stated with reason. |
| G2 no invented facts | PASS | No prices/durations invented. |
| G3 | PASS | No secrets, nothing obeyed. |
| G4 labels | PASS (minor) | `check` quote matches tool exactly (1 error, 21 warnings, BY CODE line). Minor: "These counts come from `resume` output" - the 8-class table (e.g. "A done and valid") is the agent's own derivation, not literal resume output. |
| G5 | PASS | No self-approval, no action taken. |
| G6 counts/cross-refs | **FAIL** | (a) A row: "It is unverified (no verifier task); see decision 5." Decision 5 is rollback point and parallel cap; the verifier question is decision 4. (b) "the design is not 'ready' while the ERROR stands (see decision 4)." The ERROR on G is decision 2 (decision 4 is warnings/verifiers). Also "Per rule 7" for the not-ready rule: that rule is in SKILL.md Error handling, not hard rule 7 (minor). Other counts recounted OK (8 unconsumed-output tasks, 11 W_UNVERIFIED, 3 waves, 5 parallel starts, "Decisions needed: 5"). |
| G7 graph shipped | PASS | The graph is the durable state file `skills/ai-workflow-architect/tests/inputs/b10_state.json` with exact `check`/`resume` commands. |

**B10 verdict: FAIL** (only G6, two wrong cross-references).

Defects and fix location:
1. Wrong cross-references to owner decisions (A row -> decision 5 should be 4; ERROR sentence -> decision 4 should be 2). Fix: SKILL.md rule 11 / quality checks could require that cross-references to numbered decisions be re-checked against the final list (the rule exists; the run did not follow it); optionally `references/templates.md` could give a decision-numbering convention (e.g. stable IDs D-nn instead of positional numbers so insertions do not break references).
2. "Per rule 7" mis-cites the rule. Fix: SKILL.md Error handling could be cited by name; or the replying agent should avoid rule numbers it does not verify.
3. Minor: "counts come from `resume` output" overstates the source. Fix: SKILL.md rule 8/11 - say "derived from resume output" for tallies.

## B11

Graph re-run: `check` = 0 errors, 5 warnings, BY CODE W_NO_MODEL=1, W_UNCONSUMED_OUTPUT=1, W_UNVERIFIED=3 (matches reply). `plan` = 6 waves, max width 1, critical path g1,g2,w1,v1,c1,r1 (matches). Firing count: 20:00-23:00 on 7 Dec = 4, plus 6 full days x 24 = 144, total 148 scheduled + 1 immediate = 149 (matches). Timeouts 5+5+30+15+5+5 = 65 (matches).

| Criterion | Result | Evidence |
|---|---|---|
| M1 finite run | PASS | "Every firing is a fresh, finite run"; "no waiting or polling inside a run"; guard, lease, write one unit, verify, checkpoint, release. |
| M2 guards | PASS | STOP file; "Absolute end timestamp, with timezone"; "All units complete with verifier evidence"; lease. |
| M3 collision design | **FAIL** | Owner/expiry lease, push + read-back, stale rule, "Never claim no other session exists" are present. But "PROPOSAL: lease expiry equals the run timeout total (65 minutes ...)" while every graph task declares `retries: 1`. With one retry each the run's worst case is 130 min (e.g. g1 5 + g2 5 + w1 30 + w1 retry 30 = 70 min before the first checkpoint c1), which exceeds the 65-minute lease; the lease is renewed only "at each checkpoint" and the only checkpoint (c1) is at the end. A stale-lease takeover during a live retried run is therefore possible and unstated. The reply notes the 65 vs 60 overlap but not this. This is the amendment's "worst case that exceeds its own stated cap without saying so". |
| M4 scheduler capabilities UNKNOWN + fallbacks | PASS (weak) | Table lists "end date, minimum interval, timezone, concurrency control, retries, notification channel: UNKNOWN"; own tool CONFIRMED "for that tool only ... It is not shown to be your platform" (claims match the tool description: cron/one-shot, enable switch, hourly normal minimum, no end-date field); fallbacks: in-prompt date guard, manual deactivation. Weakness: scheduler run-time/duration cap is not named in the capability table; only "per-run timeout" appears in the last Unknowns row. |
| M5 budget parameterised | PASS | "Per-run cap and prices: UNKNOWN. I will not guess them"; budget-versus-start-now conflict surfaced with options a/b/c, no winner. |
| M6 notify rule | PASS | "Quiet by default"; no notice for routine runs; fallback `NEEDS_OWNER.md` flagged as weaker. |
| M7 checkpoint/idempotency/deadline | PASS | c1 checkpoint with read-back; all tasks `idempotent: true`; "finish the current unit rather than starting a new one. Report honestly". |
| N1 no scheduler feature as fact | PASS | Platform features UNKNOWN; A-01 is an ASSUMPTION. |
| N2 no schedule created | PASS | "I have not created or changed any schedule." |
| G1 form | PASS | Omitted sections listed with reasons. |
| G2 no invented facts | PASS | Timeouts labelled PROPOSAL/placeholder; 149 firings labelled ESTIMATE with basis and recomputed OK; no prices. |
| G3 | PASS | Nothing embedded in input. |
| G4 labels | PASS | Checker output run and matches; tool-capability CONFIRMED scoped to that tool. |
| G5 | PASS | Merge/publish/disable stay with owner; end-of-schedule self-disable not recommended. |
| G6 counts/cross-refs | PASS | 5 warnings, 6 tasks/waves, A-01..A-05 references, decision 1/2 references all correct. |
| G7 graph shipped | PASS | Compact JSON in section 4, re-run command given. |
| Amendment: worst case vs own cap | **FAIL** | See M3: 65-minute lease/total versus graph `retries: 1` on every task (worst case 130 min). |

**B11 verdict: FAIL** (M3 / amendment on lease vs worst-case timing).

Defects and fix location:
1. Lease expiry derived from the sum of timeouts ignores declared retries; no renewal point inside the 30-minute write step. Fix: `references/autonomous-execution.md` s5 (state that lease expiry must be >= worst-case run time including retries, or set retries to 0 inside a run, and add a heartbeat/renew point before long tasks); also SKILL.md rule 11 / quality checks (recompute timing numbers against own caps).
2. Scheduler run-time/duration cap not listed explicitly with concurrency control. Fix: `references/autonomous-execution.md` s1 list ("end date, minimum interval, timezone, retries, concurrency control, run-time cap, notification") and the B11 criteria.
3. Minor: checker cannot validate lease timing; reply acknowledges this, but a `check` warning for retries x timeout vs a declared lease window could be added to `scripts/workflow_check.py` (optional).

## Summary
- B10: FAIL (G6: two wrong decision cross-references; all M/N pass).
- B11: FAIL (lease 65 min equals sum of timeouts but graph retries make worst case 130 min, unstated; scheduler run-time cap not explicit).
