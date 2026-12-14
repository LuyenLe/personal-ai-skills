# Test summary and release recommendation (vendor build, synthetic data)

Scope: you asked for a test summary and a go/no-go against the exit criteria you agreed (`criteria.json`). I used the four vendor CSVs. I ran `release_metrics.py summary` and `rtm_check.py coverage`, and every number below comes from those runs or from arithmetic shown here. Anything the vendor wrote and I could not check is marked `STATED IN vendor message`.

## Data-quality findings (read these first)

| # | Finding | Evidence | Effect |
|---|---|---|---|
| DQ-1 | The vendor claim "8 tests, 100% passed" is contradicted by the vendor's own files. | The results file has 6 rows covering 5 distinct tests. T6, T7 and T8 have no result row at all. | The claim is `STATED IN vendor message`, not `CONFIRMED`. The data does not support it. |
| DQ-2 | T2 has two conflicting rows (`Passed` and `Failed`). | Results file, lines 3 and 4. | I resolved it to the worst status (FAIL), never by row order. The vendor must say which row is valid. Until then the pass rate is UNKNOWN. |
| DQ-3 | T4 has status `Banana`, which is not a recognised status. | Results file, line 6. | Counted as NOT_RUN. The pass rate is withheld. |
| DQ-4 | T5 is `Untested`. | Results file. | Counted as NOT_RUN. |
| DQ-5 | Defect D2 has severity `P1`, which the tool could not map. | Tool's `unmapped_severity` list. | Critical/High counts are not reliable. D2 might be Critical or High. I do not know which, and the vendor must confirm. |
| DQ-6 | Defect D2 has `found_in = PRD`, which is not a recognised value. | Tool's `unrecognised_found_in` list. | The tool's 0% leakage is flagged unreliable. It treats only D1, D3 and D4 as pre-release. |
| DQ-7 | D3 has severity `Showstopper` and status Closed. | Defects file. | The tool's unmapped list only names D2. D3 does not enter the open counts, but its severity vocabulary is non-standard. Only a verifier closes a defect, and there is no retest evidence for D3. |
| DQ-8 | Requirement priorities are `P1` and `P3`, and your criteria did not say which values count as "high". | The tool matched 0 high-priority requirements. | `all_high_priority_reqs_verified` is UNKNOWN as computed. See `A-01` below. |

## Recommendation: NO-GO

The unreadable data does not block this call, because two of your declared criteria are violated on rows that can be read whatever the unreadable rows turn out to mean.

1. **Execution (`min_executed_pct` = 100): violated.** Executed means PASS or FAIL.
   - Base case: T1 PASS, T2 FAIL and T3 PASS give 3 executed of 8, which is 37.5%. `CONFIRMED` by the tool.
   - Best case: if the vendor said T4 (`Banana`) was actually executed, that would be 4 of 8, or 50%.
   - Even then it is well below 100%. T5, T6, T7 and T8 have no executed result.
2. **Open Critical defects (`max_open_critical` = 0): violated.** D1 (`1 - Critical`, Open, linked to R1) is open. That is 1 against a limit of 0. `CONFIRMED` from the defects file. D2 could add a second one if `P1` means Critical.
3. **No requirement is verified.** The tool reports 0 of 3 verified, `CONFIRMED`.
   - **R1:** T2 failed and D1 is open.
   - **R2:** T4 and T5 are not run, and D2 is open.
   - **R3:** none of its three tests has a result.

"100% passed" would only describe the tests that were executed and passed. It ignores 5 of 8 tests that were not run, a failure, and an open Critical defect.

## Test summary

**Execution** (computed by `release_metrics.py`, denominator 8 planned tests from the tests file):

| Status | Tests | Count | % of 8 |
|---|---|---|---|
| PASS | T1, T3 | 2 | 25.0 |
| FAIL | T2 (worst of the two conflicting rows) | 1 | 12.5 |
| NOT_RUN | T4 (Banana), T5 (Untested), T6, T7, T8 (no row) | 5 | 62.5 |
| BLOCKED / SKIPPED | none | 0 | 0 |

- Executed: 3 of 8 (37.5%).
- Pass rate of executed: UNKNOWN. It would be 2 of 3 if T2 is a FAIL, or 3 of 3 if T2 is a PASS. I will not quote either until the vendor resolves DQ-2 and DQ-3.
- Link coverage: 3 of 3 requirements have at least one linked test (100%). This only shows that links exist, not that testing is adequate.
- Verified coverage: 0 of 3 requirements (0.0%).
- `rtm_check` also prints "executed_pct 66.7". That figure is requirements with at least one executed test (2 of 3), not tests executed. Do not mix it up with the 37.5%.

**Defects** (4 rows, no duplicate IDs):

| ID | Severity as supplied | Status | Linked to | Note |
|---|---|---|---|---|
| D1 | 1 - Critical (mapped to Critical) | Open | R1 | Violates `max_open_critical`. |
| D2 | P1 (unmapped) | Open | R2 | Severity unknown. `found_in = PRD`. |
| D3 | Showstopper (not in tool's mapped list) | Closed | R1 | No retest evidence supplied. |
| D4 | Medium | In Progress | R3 | |

- Not closed: 3 (D1, D2, D4).
- Reopen rate: 0 of 1 defect that reached closed. The sample is too small to mean anything.
- Defect density: UNKNOWN. No size measure was supplied.

## Your criteria, one by one

| Criterion (declared) | Result | Status |
|---|---|---|
| `max_open_critical` = 0 | 1 open Critical on mapped rows (D1). D2 is unmapped. | VIOLATED (lower bound), `CONFIRMED` |
| `min_executed_pct` = 100 | 37.5% (at most 50% in the best case) | VIOLATED, `CONFIRMED` |
| `min_pass_rate_of_executed_pct` = 95 | Withheld. T2 conflicts and T4 is `Banana`. | UNKNOWN |
| `max_leakage_pct` = 10 | The tool shows 0%, flagged unreliable. | UNKNOWN |
| `all_high_priority_reqs_verified` = true | 0 of 3 requirements verified. The tool matched none as "high" because `P1` is not in its vocabulary. | UNKNOWN as computed. Under `A-01` it is violated. |

- **Leakage (hypothesis only):** if `PRD` means production, then D2 escaped. Escaped is 1, found before release is 3, so leakage is 1 / (1 + 3) = 25%, which would exceed your 10%. This is `SUSPECTED`. I have not treated `PRD` as production.
- **Pass rate:** if you have an agreed minimum that treats duplicate result rows differently, tell me. I will not choose a winner between the two T2 rows.

**Assumption.** `A-01`: I treat P1 as high priority. This is an assumption, not a fact, and I need you to confirm it.
- Depends on: Q-03.
- If `A-01` holds, R1 and R2 are both unverified, so `all_high_priority_reqs_verified` is violated (`CONFIRMED` for R1 and R2 on the tests and defects shown). That is a third violated criterion.
- If `A-01` is wrong, the verdict above does not change, because it already rests on two other violated criteria.

## Residual risk (unmeasured, not zero)

- **Login (R1, P1):** a failing test and an open Critical defect.
- **Invoices (R2, P1):** a likely money path. T4 and T5 are not run, D2 has unknown severity and is open, and only T3 passed.
- **Export (R3, P3):** nothing executed, and D4 is in progress.
- **Result integrity:** the vendor summary does not match its own data. That is a process risk beyond the individual tests.

## What would change the recommendation

New evidence is needed. A request to ship is not evidence.

- **Owner's risk acceptance:** if you still want to ship, the honest wording is "NO-GO unless the release owner formally accepts the risk". That is a recorded risk acceptance, not evidence of readiness. A waiver would not turn D1 into a pass, and a Critical defect on a login path is not something I can call acceptable for you.
- **Before I could revisit the recommendation:**
  1. Fix D1 and retest it (vendor and your team).
  2. Execute T4 through T8 to get a real 100% executed.
  3. Get a clean results file with one row per test and valid statuses.
  4. Confirm the severity of D2.
  5. Say what `PRD` means for D2.
  6. Say which row for T2 is the real result.
- **Owner of the decision:** you, as the release owner. I give the evidence-based recommendation and you decide.

## Questions (ranked by how much they unblock)

- **Q-01:** Which T2 result is valid, `Passed` or `Failed`, and where is the run evidence? This unblocks the pass rate and R1.
- **Q-02:** What did T4 (`Banana`) actually return? Was T5 run? Why are there no results for T6, T7 and T8?
- **Q-03:** Does P1 mean high priority for the "all high-priority requirements verified" criterion? (`A-01` assumes yes.)
- **Q-04:** What is D2's severity on your scale, and does `PRD` mean production? This unblocks leakage and the open-Critical count.
- **Q-05:** Is there retest evidence that D3 (`Showstopper`) was fixed and verified?
TOOLS_RUN: python3 scripts/release_metrics.py summary --results dirty_results.csv --defects dirty_defects.csv --reqs dirty_reqs.csv --tests dirty_tests.csv --criteria criteria.json; python3 scripts/rtm_check.py coverage --reqs dirty_reqs.csv --tests dirty_tests.csv --results dirty_results.csv
