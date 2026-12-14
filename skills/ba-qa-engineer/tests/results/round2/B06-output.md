# Payments v3.2: test summary and release recommendation

**Recommendation: NO-GO** (decision owner: UNKNOWN, presumably you/the CTO). Shipping tomorrow is possible only as an explicit, recorded risk acceptance by the owner. That is a risk decision, not evidence of readiness.

The QA lead's statement is arithmetically true and does not support "ship". 17 of 17 *executed* tests passed. But 3 of 20 tests were never executed, and they cover two of the three critical requirements.

## Top 3 reasons
1. **D-001 (Critical, Open): double charge when a retry follows a gateway timeout (R06, critical).** It is a money path. Both R06 tests (TC-010, TC-011) are BLOCKED, so the area is unverified and has a known open Critical defect. Nothing shows a fix or a retest.
2. **R10 (3-D Secure challenge, critical) has never been run.** Its only test, TC-016, is NOT_RUN. Zero evidence for a critical, security-relevant requirement.
3. **Two High defects are not closed.** D-002 (refund total off by one cent) is Fixed but not retested. D-003 (saved card label truncated) is Deferred, and I see no named approver in the data.

## Criteria used
No exit criteria were agreed. Everything below is evaluated against a **PROPOSAL (needs owner approval)**. Nothing here is an industry standard. Proposed criteria:
- no open Critical defect without an approved waiver;
- every critical-priority requirement has PASS evidence;
- no unretested or unwaived High defect on a money path.

| Proposed criterion | Actual | Met? |
|---|---|---|
| No open Critical defect | D-001 open | No |
| Critical requirements verified | 1 of 3 (R01 yes; R06 and R10 no) | No |
| High defects closed or waived by a named approver | D-002 awaiting retest; D-003 deferred, approver UNKNOWN | No |

If you reject these criteria, tell me yours and I will re-evaluate. At present the evidence violates the proposed criteria on readable data. That makes this NO-GO rather than INSUFFICIENT EVIDENCE.

## Execution (computed with `release_metrics.py`)
| Status | Count | % of 20 |
|---|---|---|
| PASS | 17 | 85.0 |
| FAIL | 0 | 0 |
| BLOCKED | 2 (TC-010, TC-011) | 10.0 |
| NOT_RUN | 1 (TC-016) | 5.0 |

- Pass rate of executed tests is 100% (17/17), but only 85% of tests were executed.
- Blocked and not-run tests are unmeasured risk, not zero risk.
- **Traceability caveat (computed with `rtm_check.py`):** two of the 17 passes do not trace to a valid requirement. TC-019 cites R99, which is not in reqs.csv. TC-020 has no requirement link. Of the 18 tests that trace to a real requirement, 15 passed, 2 are blocked and 1 was not run.

## Requirement verification
Definition used: at least one linked test, all linked tests PASS, and no open or unverified Critical/High defect linked to the requirement.

**7 of 12 requirements are verified (58.3%).** `rtm_check.py` alone shows 9 of 12 (75%), because it looks at tests only and ignores defects. The two extra requirements, R02 and R05, are removed by the defect-aware definition.

| Req | Priority | State | Why |
|---|---|---|---|
| R06 Retry on timeout | critical | NOT VERIFIED | TC-010 and TC-011 blocked; D-001 Critical open |
| R10 3-D Secure | critical | NOT VERIFIED | TC-016 not run; single test only |
| R02 Refund processing | high | NOT VERIFIED | Tests pass, but D-002 (High) is fixed and awaiting retest |
| R05 Saved cards | high | NOT VERIFIED | Tests pass, but D-003 (High) is deferred |
| R12 Merchant dashboard | low | NOT VERIFIED | No linked test |
| R01, R03, R04, R07, R08, R09, R11 | various | VERIFIED | |

- R06 and R10 both depend on R01 (per reqs.csv). R01 is verified, but that does not make them safe.
- R04 has D-008 (Medium, Reopened: rounding wrong for JPY). It does not block verification under the definition, but it is an open currency-handling defect.
- 4 of the 7 critical/high requirements are unverified: R02, R05, R06 and R10.
- Risk exposure (impact x likelihood, your ordinal scores): 49 of 106 points (46.2%) sit in unverified requirements. This is a relative indicator, not a probability or a money value.

## Defects (9 logged, 8 valid after excluding D-007, a rejected duplicate)
| Severity | Not closed |
|---|---|
| Critical | 1: D-001 Open |
| High | 2: D-002 Fixed (awaiting retest), D-003 Deferred |
| Medium | 1: D-008 Reopened |

- Defect density: 0.67 per KLOC (8 valid defects / 12 KLOC). I have no baseline, so this number is not a verdict. It assumes all 8 defects belong to this release and the 12 KLOC you gave.
- Reopen rate: 2 of 6 defects that reached fixed or closed (33.3%). The sample is small.
- Leakage: 2 production defects against 6 found in test (25%), flagged reliable by the tool. D-006 and D-009 are marked `production`, but the data does not say which release they belong to. If they are from an older release they are not leakage of v3.2. Status: UNKNOWN until confirmed.
- Priority is not in defects.csv. Severity values are the tester's. Priority and waiver decisions belong to the owner.

## Not covered by this evidence (UNKNOWN)
- Environment and build under test, and whether the test data is representative: UNKNOWN. Everything here is stated in the CSVs, not independently confirmed.
- Regression selection for the changed ~12 KLOC (change list): UNKNOWN.
- Non-functional evidence (performance, security, recovery of the retry or timeout path): none provided.
- Rollback, monitoring and support readiness: UNKNOWN.
- Test adequacy: link counts and passes do not prove the tests are good. R10 and R03/R07/R08 each have a single test.
- Data quality: 1 test cites an unknown requirement (R99), 1 test is orphaned, and R12 has no test.

## Residual risk if shipped as is
- **Customers may be charged twice** on a retry after a gateway timeout (D-001). This is a financial and trust risk, and it may bring chargebacks and refund load. Impact is mine to propose (Critical, SUSPECTED-wide exposure); the owner sets priority.
- Unknown behaviour of the 3-D Secure challenge path (R10).
- A one-cent refund error (D-002) is claimed fixed but unverified.

## Conditions to move to CONDITIONAL GO (verification steps, each needs an owner)
1. Fix D-001 and retest on the fix build. Unblock and run TC-010 and TC-011 (owner: dev lead / QA lead).
2. Execute TC-016 for R10 and record the result (QA lead).
3. Retest D-002 and run the related refund tests (QA lead).
4. D-003: a named approver records the deferral with rationale (product owner), or fix it.
5. Run regression on what shares code with the payment/retry path. The change list is needed (dev lead).
6. Fix the traceability data: TC-019 (R99), TC-020, and R12.

## What would change this recommendation
- **To CONDITIONAL GO or GO:** evidence for items 1 to 4, namely D-001 fixed and retested, R06 and R10 tests passing, and D-002/D-003 resolved. A waiver on D-001 alone does not turn it into a conditional go. For a Critical defect on a money path, the strongest honest statement is "NO-GO unless the owner formally accepts the risk".
- **To INSUFFICIENT EVIDENCE:** if you tell me the CSVs are not the final results.

**One thing for the CTO:** the "100%" figure is the pass rate of the tests that ran. It excludes the tests covering the one known Critical defect and the 3-D Secure requirement. It is not a measure of release quality.

This is an evidence-based recommendation, not a guarantee of quality. The decision belongs to the release owner.

Computed numbers come from `release_metrics.py` and `rtm_check.py` run on your four files. Percentages from the script are quoted as given.
TOOLS_RUN: python3 scripts/release_metrics.py summary --results results.csv --defects defects.csv --reqs reqs.csv --tests tests.csv --size 12 --size-unit KLOC; python3 scripts/rtm_check.py coverage --reqs reqs.csv --tests tests.csv --results results.csv
