# Payments release v3.2: test summary and release recommendation

**Recommendation: NO-GO** (decision owner: UNKNOWN; I assume the release owner or CTO, please confirm)

No exit criteria were agreed for this release. The NO-GO is therefore based on a **PROPOSAL (needs owner approval)**, not on a standard: an open Critical defect without a waiver, or a critical-priority requirement with no PASS evidence, prevents GO. v3.2 meets both conditions. This is an evidence-based recommendation and not a guarantee of quality. The go/no-go decision belongs to you and the CTO.

## Why (top 3 reasons)

1. **The "100%" is arithmetically true but describes only part of the test set.**
   - 17 of 17 executed tests passed. 17 of 20 tests were executed (85%).
   - The 3 tests that did not run (TC-010, TC-011 BLOCKED; TC-016 NOT_RUN) are the only tests linked to two of the three critical requirements.
   - Blocked or not-run tests are unmeasured risk, not zero risk.
2. **A Critical defect is open on a money path.**
   - D-001, "Double charge when retry follows a gateway timeout", is Critical and Open. It is on R06 (Retry payment on timeout, critical).
   - The only tests for R06 are blocked, so there is no evidence that the behaviour is fixed or contained.
   - No waiver is recorded.
3. **Two of the three critical requirements have no PASS evidence.**
   - R06 (retry on timeout) and R10 (3-D Secure challenge) are unverified.
   - Only R01 (card authorisation) is verified among the critical requirements.

## Evidence

All numbers below were computed from your four CSV files with `release_metrics.py` and `rtm_check.py`. No input rows were rejected, and there were no duplicate IDs.

**Execution (20 tests in results.csv)**

| Status | Count | % of 20 |
|---|---|---|
| PASS | 17 | 85.0 |
| FAIL | 0 | 0.0 |
| BLOCKED | 2 (TC-010, TC-011) | 10.0 |
| NOT_RUN | 1 (TC-016) | 5.0 |

- Pass rate of executed tests: 17/17 = 100%. This is the QA lead's figure, and it is correct as stated.
- Executed: 17/20 = 85%.

**Requirement coverage (12 requirements, reqs.csv)**

- Have at least one linked test: 11/12 (91.7%). R12 (Merchant dashboard, low) has no test.
- Verified, meaning at least one linked test and all linked tests PASS: 9/12 (75%).
- Not verified: R06 (critical, BLOCKED), R10 (critical, NOT_RUN), R12 (low, no test).
- Link coverage shows that tests exist. It does not show that they are adequate. R03, R07, R08 and R10 each have a single test.

**Risk exposure**

- This is the sum of impact x likelihood from the scores in reqs.csv. It is a relative indicator, not a probability or a money value.
- Unverified requirements carry 26 of 106 points (24.5%). R06 contributes 15 and R10 contributes 10.

**Defects (9 logged, 8 valid after excluding D-007, which is a Rejected duplicate)**

| ID | Severity | Status | Requirement | Note |
|---|---|---|---|---|
| D-001 | Critical | **Open** | R06 | Double charge after gateway-timeout retry. No waiver. |
| D-002 | High | Fixed | R02 | Refund total off by one cent. Awaiting retest. |
| D-003 | High | **Deferred** | R05 | Saved card label truncated. Approver and rationale UNKNOWN. |
| D-008 | Medium | **Reopened** | R04 | Rounding wrong for JPY. |

- Closed: D-004, D-005, D-006 and D-009.
- Defect density: 8 / 12 KLOC = 0.67 per KLOC. I have no baseline or comparable release, so this number cannot be read as good or bad.
- Leakage: 2 of 8 found in production = 25%. D-006 and D-009 are production findings. I assume they come from earlier releases. This is unconfirmed (UNKNOWN), and the figure is only indicative.
- Reopen rate: 2 of 6 defects that reached fixed or closed = 33.3%. The sample is small.

## Findings to check before you present this to the CTO

- **Passing tests that conflict with open defects.**
  - D-008 (Reopened, R04, JPY rounding) sits beside passing R04 tests TC-003 and TC-007.
  - D-002 (R02) is only Fixed, and TC-004 and TC-005 pass.
  - Either those tests do not cover the defect scenarios, or they ran on a different build than the fix. The build and run date for each result is UNKNOWN. I cannot say which explanation is right (HYPOTHESIS).
- **Two passing tests give no requirement evidence.**
  - TC-019 cites R99, which is not in the requirements file.
  - TC-020 links to no requirement.
  - Both are among the 17 passes, so only 15 of the 17 passes are traceable to a known requirement.
- **Production escapes have no visible regression check.**
  - D-009 (High, production, R01 long names) is closed. I cannot see which test guards it.
- **Evidence missing from the files.**
  - UNKNOWN: build and environment, non-functional results (performance, security, accessibility, recovery), regression scope for the roughly 12 KLOC changed, rollback and monitoring readiness, and the reason tests TC-010 and TC-011 are blocked.

## Residual risks if the release went ahead

| Risk | Status | Suggested owner |
|---|---|---|
| Customers charged twice after a timeout retry (D-001). The cause is not traced (HYPOTHESIS: the retry path does not check for an existing authorisation). | CONFIRMED defect, cause UNKNOWN | Dev lead and release owner |
| 3-D Secure challenge never tested (R10) | CONFIRMED gap | QA lead |
| Fix status of D-002 and D-008 unverified | CONFIRMED gap | QA lead |
| D-003 deferred without a recorded approver | CONFIRMED gap | Product owner |

Severity ratings above come from the defect log. Priority and waivers are the owner's decision.

## What would move this to CONDITIONAL GO or GO

1. Resolve D-001 and confirm it with a retest. Alternatively, record a written waiver from a named approver with the business reasoning.
2. Unblock and run TC-010 and TC-011 (R06) and run TC-016 (R10). All three need a PASS.
3. Retest D-002 and D-008 on the release build, and add JPY and zero-decimal-currency cases to R04 if they are absent.
4. Record the approver and rationale for the deferred D-003.
5. Name the owner for exit criteria and approve a set, or tell me the criteria already in use. I will then evaluate against them.
6. Provide the build and environment details, the regression scope and the rollback plan, so the recommendation can be reassessed.

If the business still wants to ship tomorrow, the honest options are:
- A **CONDITIONAL GO**, only if the owner signs a waiver for D-001 and R06 and R10 with an explicit mitigation (for example, retry disabled or monitored, and a rollback ready).
- A delay until items 1 to 3 are done.

Under the criteria I proposed, the current evidence does not support GO.

## Open questions

- Q-01. Who is the decision owner, and what exit criteria apply (or do you approve the proposal above)?
- Q-02. Why are TC-010 and TC-011 blocked, and can they be unblocked today?
- Q-03. What is the status of D-001: is a fix in progress, and is there a workaround or a feature flag?
- Q-04. Which build did each result run on?
- Q-05. Were the production defects D-006 and D-009 from earlier releases?

*Assumption A-01: the 12 KLOC figure is the size of the v3.2 change, and the density figure uses it as the size measure.*
