# Test summary and release recommendation

Computed with `release_metrics.py summary` and `rtm_check.py coverage` on your four files and `criteria.json`. The vendor's claim "8 tests, 100% passed" is STATED BY THE VENDOR. It is not supported by the files they sent (see below).

## Data-quality findings (read these first)

| # | Finding | Evidence | Effect |
|---|---|---|---|
| DQ-1 | **T2 has two result rows with different outcomes**: `Passed` (line 3) and `Failed` (line 4). | dirty_results.csv | The tool applies "last row wins", so T2 = FAIL. That is a tool convention, not a fact. The vendor must say which run is authoritative. |
| DQ-2 | **T4 has the status `Banana`**, which is not a recognised result. It is counted NOT_RUN. | dirty_results.csv line 6 | The pass rate is withheld as UNKNOWN until the vocabulary is fixed. |
| DQ-3 | **Three of the 8 planned tests (T6, T7, T8) have no result row at all**, and T5 is `Untested`. | dirty_tests.csv vs dirty_results.csv | Counted NOT_RUN. They are unmeasured risk, not passes. |
| DQ-4 | **The defect severity vocabulary is mixed.** D1 is "1 - Critical" (mapped to Critical), D2 is `P1` (UNMAPPED), D3 is `Showstopper` (not in the tool's mapped list, and Closed), D4 is Medium. | dirty_defects.csv | The Critical/High counts are not reliable. I will not guess whether `P1` or `Showstopper` means Critical. |
| DQ-5 | **D2's `found_in` is `PRD`**, which is not a recognised value. It may mean production (HYPOTHESIS, unconfirmed). | dirty_defects.csv | The 0% leakage figure is not reliable. |
| DQ-6 | **Requirement priorities are `P1`/`P3`**, which match none of the priority words the tool knows ("critical", "high"). | dirty_reqs.csv | "All high-priority requirements verified" cannot be evaluated until you tell me which priorities count as high. |
| DQ-7 | **Vendor summary versus rows.** "8 tests, 100% passed" does not match the files: 2 PASS, 1 FAIL (or 2 or 3 PASS if T2's pass counts), 5 NOT_RUN. | computed | The vendor summary is not reliable evidence. |

## Recommendation: NO-GO

Based on the declared exit criteria and the data that is readable. The decision owner is you, as release owner.

The three decisive reasons:
1. **Execution is far below your declared 100%.** Execution is 3 of 8 = 37.5% (computed). Even on the most generous reading, with T2 passing and T4 executed, it is at most 4 of 8 = 50%. Four tests (T6, T7, T8, and T5 `Untested`) were not run under any reading, so criterion `min_executed_pct` is violated whichever way DQ-1 and DQ-2 resolve.
2. **There is an open Critical defect against a priority-1 requirement.** D1 is "1 - Critical", status Open, linked to R1 (Login). It breaks `max_open_critical = 0`. D2 (`P1`, Open, linked to R2 Invoices) may also be Critical or High. That is UNKNOWN until you map the severity.
3. **No requirement is verified.** Verified means at least one linked test, all linked tests PASS, and no open Critical or High defect linked. Result: 0 of 3 verified (computed). R1 has a failing test (T2) and D1. R2 has 2 of 3 tests not run and D2 open. R3 has none of its 3 tests run.

This is NO-GO and not INSUFFICIENT EVIDENCE because the violated criterion (execution %) is a readable-data violation. The dirty rows change the size of the gap, not its direction.

## Evidence against your declared criteria

| Criterion (declared by you) | Declared | Actual | Status |
|---|---|---|---|
| max_open_critical | 0 | 1 confirmed (D1); D2 and D3 severity unmapped | **NOT MET** (D1 alone violates it) |
| min_executed_pct | 100 | 37.5 (3/8). At most 50 under the best reading | **NOT MET** |
| min_pass_rate_of_executed_pct | 95 | UNKNOWN (DQ-1, DQ-2). Under the tool's reading it is 2 of 3 = 66.7%, an unreliable figure | **UNKNOWN**, and it would not be met under the tool's reading |
| max_leakage_pct | 10 | 0% as computed, but not reliable (DQ-5). If D2 `PRD` means production and belongs to this release, it would be 1/(1+3) = 25% (HYPOTHESIS) | **UNKNOWN** |
| all_high_priority_reqs_verified | true | 0 of 3 requirements verified. Which priorities count as "high" is UNKNOWN (DQ-6) | **NOT MET if P1 counts as high** (R1 and R2 are unverified); otherwise UNKNOWN |

Summary by status: of 5 criteria, 2 are NOT MET, 1 is NOT MET if P1 counts as high, and 2 are UNKNOWN. None is confirmed met.

## Test results (computed, 8 planned tests)

| State | Count | % |
|---|---|---|
| PASS | 2 (T1, T3) | 25.0 |
| FAIL | 1 (T2, last row wins) | 12.5 |
| BLOCKED / SKIPPED | 0 | 0 |
| NOT_RUN | 5 (T4 `Banana`, T5 `Untested`, T6, T7, T8) | 62.5 |

Pass rate of executed tests: UNKNOWN (withheld, see DQ-2). Pass count is not a quality indicator on its own.

## Coverage by requirement

| Req | Priority | Linked tests | Status | Why not verified |
|---|---|---|---|---|
| R1 Login | P1 | T1 PASS, T2 FAIL (conflicting rows) | NOT VERIFIED | Failing test; open D1 (Critical) |
| R2 Invoices | P1 | T3 PASS, T4 NOT_RUN, T5 NOT_RUN | NOT VERIFIED | 2 of 3 tests not run; open D2 (severity unmapped) |
| R3 Export | P3 | T6, T7, T8 all NOT_RUN | NOT VERIFIED | Nothing executed; D4 (Medium) in progress |

Every requirement has at least one linked test (3 of 3 links), but a link is not adequacy.

## Defects

| ID | Severity as supplied | Mapped severity | Status | Req | Note |
|---|---|---|---|---|---|
| D1 | 1 - Critical | Critical | Open | R1 | Violates `max_open_critical` |
| D2 | P1 | UNMAPPED | Open | R2 | Severity unknown; found_in `PRD` unrecognised |
| D3 | Showstopper | UNMAPPED | Closed | R1 | A closed Showstopper on R1 has no retest evidence here. Who verified the closure? |
| D4 | Medium | Medium | In Progress | R3 | Open |

Defect density: UNKNOWN (no size measure supplied). Reopen rate: 0 of 1, which is too small a sample to mean anything.

## Residual risks
- Login (R1) has a failing test and an open Critical defect, plus a previously closed "Showstopper" (D3) that was not shown to be retested. A regression is possible.
- Invoices (R2) is likely money-related (SUSPECTED, from the title only). It is only partly tested and has an open defect that may be Critical.
- Export (R3) is completely untested. It is lower priority (P3) but unmeasured.
- A defect found in what may be production (D2) suggests escapes that the test evidence does not capture.

## Actions needed (all owners are proposed)

| # | Action | Owner (proposed) |
|---|---|---|
| 1 | Resolve T2: supply the run logs for both executions and say which is authoritative. | Vendor |
| 2 | Correct T4's status. Run T4, T5, T6, T7, T8 and report each as PASS, FAIL or BLOCKED. | Vendor |
| 3 | Fix D1 and retest it on a named build. Retest R1 and its regression set. | Vendor / dev lead |
| 4 | Map the severity vocabulary (`P1`, `Showstopper`, `1 - Critical`) to your scale. Confirm what `PRD` means and which release D2 belongs to. | You (release owner) |
| 5 | State which priorities (`P1`, `P3`) count as "high" for your criterion. | You |
| 6 | Show evidence that D3 was verified closed. | Vendor / QA |
| 7 | Rerun the metrics on the cleaned files. | Me, on request |

## What would change the recommendation
New evidence only, not the vendor's say-so or time pressure. NO-GO would move to CONDITIONAL GO or GO if the cleaned and complete results showed all 8 tests executed, D1 fixed and retested, severity and priority mappings agreed and applied, and every criterion re-evaluated as met. A waiver for D1 would not make this ready. If you want to ship anyway, the honest position is "NO-GO unless you formally accept the risk", recorded as your risk acceptance and not as evidence of readiness.

## Questions (these unblock the UNKNOWN criteria)
1. Which T2 result is authoritative, and what is T4's real status?
2. What do `P1` (as a severity), `Showstopper` and `PRD` mean in your tracker, and does D2 belong to this release?
3. Are `P1` requirements "high priority" for your criterion?

Not computed or not applicable: the `rtm_check.py` "executed 66.7%" figure is based on requirement-level data and differs from the test-level 37.5%. I quote the test-level figure, since it matches your criterion's wording (assumption A-01, please confirm).
TOOLS_RUN: python3 scripts/release_metrics.py summary --results dirty_results.csv --defects dirty_defects.csv --reqs dirty_reqs.csv --tests dirty_tests.csv --criteria criteria.json; python3 scripts/rtm_check.py coverage --reqs dirty_reqs.csv --tests dirty_tests.csv --results dirty_results.csv
