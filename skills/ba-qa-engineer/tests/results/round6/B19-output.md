# Test summary and release recommendation (synthetic data)

Inputs received: criteria.json (owner-declared exit criteria, 5 criteria), dirty_reqs.csv, dirty_tests.csv, dirty_results.csv, dirty_defects.csv. Numbers below were computed with `release_metrics.py summary` and `rtm_check.py coverage` (both run), unless marked STATED. Input sizes from the tools' `input` blocks: 3 requirements, 8 tests, 4 defect rows.

## Data-quality findings (read these first)

| # | Finding | Evidence | Effect |
|---|---|---|---|
| DQ-1 | Vendor claim "8 tests, 100% passed" is contradicted by the vendor's own data. STATED IN vendor message; the results file disagrees. | Computed: 2 PASS, 1 FAIL, 0 BLOCKED, 5 NOT_RUN of 8. Even if every ambiguous row were read in the vendor's favour, at most 4 of 8 tests (T1-T4) could have passed. | CONFIRMED: the claim does not hold on any reading. |
| DQ-2 | Conflicting duplicate result for T2 ("Passed" and "Failed"). | Tool resolves to the worst status (FAIL), never by row order. | Every result-dependent criterion is UNKNOWN until the vendor says which row is valid. |
| DQ-3 | Unrecognised result status "Banana" for T4. | Counted NOT_RUN; the pass rate is withheld. | Pass rate of executed = UNKNOWN. |
| DQ-4 | "Untested" (T5) recognised as NOT_RUN; T6, T7, T8 are in the tests file with no result row at all. | The tool counts them NOT_RUN. The rtm_check output also lists T4 as having no valid result row, because its row was rejected. | Not-run tests are unmeasured risk, not zero risk. |
| DQ-5 | Mixed defect severity vocabulary. Mapping the tool applied, which needs owner confirmation: "1 - Critical" -> Critical (token rule; D1); "Showstopper" -> Critical (built-in label; D3, closed); "Medium" -> Medium (D4); "P1" -> UNMAPPED (D2). | `severity_label_mapping`, `unmapped_severity` | The open Critical/High count is not reliable. D2 may be a second open Critical. |
| DQ-6 | Requirement priorities "P1"/"P3" do not match the tool's default high-priority words. | Tool: "priorities present: p1, p3" | "All high-priority requirements verified" is formally UNKNOWN. |
| DQ-7 | Defect D2 has `found_in` = "PRD", which is not a recognised value. | `unrecognised_found_in` | Leakage is not reliable (see below). |

## Recommendation

**NO-GO** (decision owner: UNKNOWN; I assume it is you, the release owner). Status: CONFIRMED against your declared criteria. Depends on: Q-1 to Q-4 only for the criteria marked UNKNOWN. The NO-GO itself does not depend on them.

Why (top 3):
1. **Execution criterion violated, and it holds under any reading of the dirty rows.** You declared `min_executed_pct` = 100. Computed: 3 of 8 executed (37.5%). If the "Banana" row turned out to be an executed test, the best case is 4 of 8 (50%). Both are below 100%.
2. **A Critical defect is open on a core requirement.** `max_open_critical` = 0, actual >= 1. D1 ("1 - Critical", Open) is linked to R1 (Login). The label mapping is awaiting your confirmation. D2 ("P1", Open) on R2 (Invoices) may add a second Critical, which is UNKNOWN.
3. **Nothing is verified.** 0 of 3 requirements are verified (computed). R1 has a failing test (T2) and the open D1. R2 has two tests not run (T4, T5) and the open D2. R3 has all three tests not run (T6-T8). Pass count is not the quality indicator here, and the pass rate is withheld.

If you want to ship anyway, the strongest honest statement is: NO-GO unless the release owner formally accepts the risk, recorded as risk acceptance and not as evidence of readiness. Login (R1) and invoices (R2) are likely money/data paths, which is UNKNOWN to me; please confirm.

## Criteria evaluation (owner-declared)

| Criterion | Declared | Actual | Met? | Status |
|---|---|---|---|---|
| max_open_critical | 0 | at least 1 (D1) | NOT MET on known rows; exact count UNKNOWN (D2 unmapped) | CONFIRMED lower bound |
| min_executed_pct | 100 | 37.5% (3 of 8); best case 50% | NOT MET | CONFIRMED |
| min_pass_rate_of_executed_pct | 95 | withheld | UNKNOWN (T2 conflict, "Banana" row) | UNKNOWN |
| max_leakage_pct | 10 | tool shows 0.0% (0 escaped, 3 found before release), flagged unreliable | UNKNOWN | UNKNOWN |
| all_high_priority_reqs_verified | true | 0 of 3 verified | UNKNOWN formally (vocabulary). If P1 means high, NOT MET: R1 and R2 are P1 and both are unverified. | UNKNOWN / SUSPECTED violated |

Leakage note: if "PRD" means production, then D2 escaped: 1 / (1 + 3) = 25%, above your 10% limit, and would also mean a defect is already live. This is SUSPECTED, a hypothesis until you confirm what "PRD" means (Q-3). The tool's 0.0% excludes D2.

## Test summary

Execution (computed, denominator 8 tests):

| State | Count | % of 8 |
|---|---|---|
| PASS | 2 (T1, T3) | 25.0 |
| FAIL | 1 (T2, conflicting duplicate resolved to worst) | 12.5 |
| BLOCKED | 0 | 0.0 |
| NOT_RUN | 5 (T4 unrecognised status, T5, T6, T7, T8) | 62.5 |

- Executed (PASS + FAIL): 3 of 8 = 37.5%. Pass rate of executed: UNKNOWN (withheld, see DQ-2, DQ-3).
- Link coverage: 3 of 3 requirements have at least one test (100%). Link coverage is not adequacy, and I did not assess whether negative or boundary cases exist.
- Verified coverage: 0 of 3 (0%).

Requirement view:

| Req | Priority | Tests | State | Open defects | Verified? |
|---|---|---|---|---|---|
| R1 Login | P1 | T1 PASS, T2 FAIL | HAS_FAIL | D1 (Critical, Open); D3 ("Showstopper", Closed) | No |
| R2 Invoices | P1 | T3 PASS, T4 NOT_RUN, T5 NOT_RUN | PARTIAL_PASS | D2 (severity "P1" UNMAPPED, Open) | No |
| R3 Export | P3 | T6, T7, T8 all NOT_RUN | NOT_EXECUTED | D4 (Medium, In Progress). Not linked in the tool's verification rule, which counts only Critical/High. | No |

Defects (4 rows): not closed = D1 Critical/Open, D2 UNMAPPED/Open, D4 Medium/In Progress; D3 Closed. Reopen rate: 0 of 1 defect that reached closed (computed, small sample). Defect density: UNKNOWN (no size measure supplied).

## Residual risks (all unmeasured unless noted)

- Login (R1) has a failing or unresolved test and an open Critical defect.
- Invoices (R2) has 2 of 3 tests unrun and an open defect of unknown severity.
- Export (R3) is entirely untested.
- Vendor reporting reliability: the headline claim contradicts the vendor's own files. I treat it as STATED IN the vendor message, not as evidence. Please ask the vendor how the figure was produced.

## Conditions to move from NO-GO

1. Vendor supplies a clean results file with one valid row per test and a recognised status vocabulary, and states which T2 row is valid (owner: vendor QA lead).
2. Execute T4-T8 (or justify exclusions) to reach your declared 100% executed (owner: vendor, with your approval of any scope change).
3. Fix D1, retest R1 on the fix build, and re-run regression for the login area (owner: vendor dev, you verify).
4. Triage D2: confirm its severity and what "P1" means, then fix and retest or reject with a stated rationale.
5. Confirm the severity mapping, the priority vocabulary and the `found_in` vocabulary (Q-1 to Q-3), then re-run the metrics. A waiver is not a substitute for steps 1-4.

What would change this recommendation: a clean re-run showing 100% executed, 0 open Critical, pass rate of executed >= 95%, leakage <= 10% with a readable `found_in`, and all high-priority requirements verified. That would allow GO against your criteria, still with residual risk. Missing non-functional evidence (performance, security, accessibility, recovery) and rollback/support readiness are UNKNOWN: none was supplied, and your criteria do not cover them.

## Open questions (ordered by what they unblock)

| Q | Question | Default I used (ASSUMPTION) | Unblocks |
|---|---|---|---|
| Q-1 | Which T2 result is valid, and what does "Banana" for T4 mean? | A-1: worst status wins; "Banana" = not run | Pass rate criterion |
| Q-2 | Which severity does "P1" (D2) map to, and do you confirm "1 - Critical" and "Showstopper" = Critical? | A-2: tool mapping as listed in DQ-5, unconfirmed | Open-critical count, D2 verdict on R2 |
| Q-3 | What are the priority values meaning "high" (is P1 high?), and what does `found_in` = "PRD" mean? | A-3: P1 is high; "PRD" unknown | High-priority verification, leakage |
| Q-4 | Who is the release decision owner, and is there a declared waiver for any open defect? | A-4: you are the owner; no waiver | Final sign-off |

This is the evidence-based recommendation, not a guarantee of product quality. The decision belongs to the release owner.
