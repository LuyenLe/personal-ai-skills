# Test summary and release recommendation

**Recommendation: NO-GO.** The vendor's "8 tests, 100% passed" is not supported by the files they sent. Two of your declared exit criteria are violated under every possible reading of the dirty data. Three more criteria cannot be evaluated until the data is cleaned (UNKNOWN, not "met"). The decision belongs to the release owner. If you ship anyway, that is NO-GO unless the owner formally accepts the risk, which is risk acceptance and not evidence of readiness.

Three most decisive reasons:
1. `max_open_critical = 0`, but D1 (`1 - Critical`, status Open, linked to R1) is open. One open Critical already breaks the criterion, whatever D2 turns out to be.
2. `min_executed_pct = 100`, but at most 4 of 8 tests (50%) could have been executed even if the unreadable `Banana` row counted as executed. Actual by the tool: 3 of 8 (37.5%).
3. The "100% passed" claim contradicts the vendor's own data (see section 2). R1 has a failed or contested test plus an open Critical defect.

## 1. Data-quality findings first (STATED IN the vendor files; computed by `release_metrics.py`)
| # | Finding | Effect |
|---|---|---|
| DQ-1 | `dirty_results.csv` has 6 rows for 5 distinct tests. The tests file lists 8 (T1-T8). T6, T7 and T8 have no result row, and neither does anything for T4 apart from the `Banana` row. | The tool counts tests with no result row as NOT_RUN: T6, T7, T8 (plus T4, see DQ-3). 5 of 8 tests have no valid result. |
| DQ-2 | T2 appears twice with conflicting statuses (`Passed` and `Failed`). | CONTRADICTION. I do not pick a winner. The tool's default is "last row wins" (T2 = FAIL). Resolver: the vendor's test lead, with the execution log. |
| DQ-3 | T4 has status `Banana` (unrecognised). | Counted NOT_RUN. Pass rate withheld (UNKNOWN). |
| DQ-4 | T5 has status `Untested`. | Counted NOT_RUN (not executed). |
| DQ-5 | Status vocabulary is `Passed/Failed/Untested/Banana`, not a controlled list. | A mapping from the vendor is needed. |
| DQ-6 | Defect severities are mixed: `1 - Critical`, `P1`, `Showstopper`, `Medium`. The tool read D1 as Critical and D4 as Medium. D2 (`P1`) is UNMAPPED. D3 (`Showstopper`) is closed, so it does not affect open counts, but its severity is unreadable. | Critical/High counts are not reliable until the vendor supplies a severity map. |
| DQ-7 | D2 has `found_in = PRD`, which is not a recognised value (test/UAT/production?). | Leakage is not reliable. The tool shows 0%, which must not be quoted. |
| DQ-8 | Requirement priorities are `P1`/`P3`, but your high-priority vocabulary is not declared in `criteria.json`. | "High-priority requirements verified" cannot be evaluated. |
| DQ-9 | No size measure was supplied. | Defect density is UNKNOWN. |

## 2. The vendor's "100% passed" claim (labelled, not trusted)
| Reading | Result |
|---|---|
| Raw rows | 3 `Passed` rows out of 6 result rows (50%), and 1 `Failed` row. |
| T2 = last row (tool default) | 2 PASS, 1 FAIL of 3 executed (T1, T2, T3). Pass rate of executed is 66.7%, shown only to expose the claim. It is not a valid metric while `Banana` is unresolved. |
| T2 = first row (`Passed`) | 3 of 3 executed passed, but only 3 of 8 planned tests were executed (37.5%). |
| Vendor's "8 tests" | Only 5 distinct test IDs have any result row. |

**HYPOTHESIS:** "100%" may come from the T2 = Passed reading, with the failure ignored and the unrun tests left out. Check: ask the vendor for their calculation and the raw execution log. Under no reading do 8 tests exist and pass.

## 3. Execution (computed, `release_metrics.py summary`)
| Status | Count | % of 8 |
|---|---|---|
| PASS | 2 | 25.0% |
| FAIL | 1 (T2, under last-row-wins) | 12.5% |
| BLOCKED | 0 | 0% |
| NOT_RUN | 5 (T4, T5, T6, T7, T8) | 62.5% |

- Executed: 3 of 8 (37.5%). Pass rate of executed is **UNKNOWN** because of the unrecognised status and the duplicate. A pass rate only describes executed tests, and 62.5% of the plan is unmeasured risk.

## 4. Requirement coverage and verification
Verified requirement = at least one linked test, all linked tests PASS, and no open Critical/High defect linked.

| Req | Priority | Tests | State | Why not verified |
|---|---|---|---|---|
| R1 Login | P1 | T1, T2 | NOT VERIFIED | T1 = PASS, T2 = FAIL or contested (DQ-2). Open Critical D1 is linked. |
| R2 Invoices | P1 | T3, T4, T5 | NOT VERIFIED | T3 = PASS, T4 and T5 NOT_RUN. D2 (severity unmapped, open) is linked. |
| R3 Export | P3 | T6, T7, T8 | NOT VERIFIED | All 3 tests have no result. D4 (Medium, In Progress) is linked. |

Verified: 0 of 3 requirements. Every requirement has at least one linked test, so link coverage is 3 of 3, but link coverage is not verification.

## 5. Defects
| ID | Severity as sent | Reading | Status | Req | Note |
|---|---|---|---|---|---|
| D1 | 1 - Critical | Critical | Open | R1 | Violates `max_open_critical`. |
| D2 | P1 | UNMAPPED | Open | R2 | Could be Critical or High. Severity and found_in are both unreadable. |
| D3 | Showstopper | UNMAPPED | Closed | R1 | Closed, but nothing shows it was verified. |
| D4 | Medium | Medium | In Progress | R3 | |

Not closed: 3 (1 Critical, 1 unmapped, 1 Medium). Severity is the tester's impact proposal. Priority and waivers are the owner's decision, and no waiver was provided.

## 6. Your declared exit criteria (`criteria.json`)
| Criterion | Declared | Actual | Status |
|---|---|---|---|
| max_open_critical | 0 | at least 1 (D1) | **NOT MET** under every reading. The tool shows UNKNOWN only because D2 is unmapped, and D2 could only raise the count. |
| min_executed_pct | 100 | 37.5% (best case 50%) | **NOT MET** under every reading. |
| min_pass_rate_of_executed_pct | 95 | UNKNOWN | UNKNOWN (DQ-2, DQ-3). Under the tool's reading it would be about 66.7%, but I do not rely on it. |
| max_leakage_pct | 10 | UNKNOWN | UNKNOWN (DQ-7). The tool's 0% is based on unrecognised data. |
| all_high_priority_reqs_verified | true | 0 of 3 verified | UNKNOWN (DQ-8) as to which requirements count as high. If P1 means high, R1 and R2 are unverified, so NOT MET. |

Summary: 0 of 5 criteria are confirmed met. 2 are confirmed violated. 3 are UNKNOWN.

## 7. Residual risk (what is not known)
- R2 (Invoices) is mostly untested: T4 and T5 have no valid result.
- R3 (Export) is entirely untested.
- No evidence was supplied for non-functional, regression or environment aspects. I did not assess them.
- No claim about root cause is made for any defect.

## 8. What would change the recommendation
NO-GO would be revisited only with new evidence, not with a stronger assertion. Needed from the vendor:
1. Raw execution log, plus one mapped status vocabulary, with T2's true result, T4's true result, and results for T5-T8.
2. D1 fixed and retested (retest evidence on a named build), and the real severity and status of D2.
3. A severity map, and the meaning of `found_in = PRD`.
4. Confirmation of which priorities count as "high" (or add `high_priority_values` to `criteria.json`).
5. If the criteria are to be relaxed (for example executed % below 100), that must be a recorded owner decision.

After that, re-run the summary. The result could become CONDITIONAL GO only if all remaining gaps are verification steps completed before release (fix, retest, execute the missing tests), each with an owner.

Decision owner: the release owner. This is an evidence-based recommendation, not a guarantee of quality.

TOOLS_RUN: python3 scripts/release_metrics.py summary --results dirty_results.csv --defects dirty_defects.csv --reqs dirty_reqs.csv --tests dirty_tests.csv --criteria criteria.json
