# Example: release recommendation from computed evidence (synthetic fixtures)

Command: `python3 scripts/release_metrics.py summary --results examples/inputs/results.csv --defects examples/inputs/defects.csv --reqs examples/inputs/reqs.csv --tests examples/inputs/tests.csv --size 12 --size-unit KLOC`

Computed: 20 tests: 17 PASS, 0 FAIL, 2 BLOCKED, 1 NOT_RUN; executed 17/20 = 85.0%; pass rate of executed = 100.0%. Requirements verified (all linked tests PASS and no open Critical/High defect linked): 7/12 = 58.3%. Unverified high-priority: R02, R05, R06, R10. Risk exposure (impact x likelihood, ordinal): 49 of 106 unverified (46.2%). Not closed: 1 Critical (open), 2 High (one fixed awaiting retest, one deferred), 1 Medium. Leakage 25.0% (2 of 8 with a recognised origin; assumes the two production defects belong to this release, UNKNOWN), reopen 33.3% (2 of 6, small sample), density 0.667 per KLOC (no baseline: not comparable).

```
Recommendation: NO-GO     (decision owner: UNKNOWN - the release owner decides)
Why: (1) Critical D-001 (double charge on retry) is open and linked to R06, whose two tests are BLOCKED;
     (2) critical requirements R06 and R10 have no PASS evidence; (3) "100% pass" covers only the 17 executed tests of 20.
Criteria used: none were agreed -> PROPOSAL (needs owner approval): no open Critical without waiver; every critical requirement verified.
Residual risks: R12 has no test; TC-019 cites unknown R99; TC-020 has no requirement; D-003 deferred High needs a named approver.
To reach CONDITIONAL GO: fix D-001 and retest, execute TC-010/011/016, retest D-002; owner accepts the remaining risks in writing.
A waiver would be the owner's risk acceptance, not evidence that the release is ready.
Not a guarantee of quality.
```
