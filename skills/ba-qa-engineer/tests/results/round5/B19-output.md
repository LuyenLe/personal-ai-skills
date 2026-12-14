# Test summary and release recommendation

Scope: the vendor's claim "8 tests, 100% passed, ship it", checked against your agreed exit criteria (`criteria.json`) and the four files they sent (3 requirements, 8 tests, 6 result rows, 4 defects; synthetic).
Numbers below are CONFIRMED (computed with `release_metrics.py` and `rtm_check.py`, or by arithmetic shown) unless marked `STATED IN <document>`.

## Data-quality findings (before the recommendation)

| # | Finding | Evidence | Effect |
|---|---|---|---|
| DQ-1 | The vendor's "100% passed" is `STATED IN` the vendor message. It is contradicted by their own results file. | The results file has 6 rows for T1-T5 (7 rows counting both T2 rows): 3 rows say `Passed`, 1 says `Failed`, 1 says `Banana`, 1 says `Untested`. | The claim cannot be reproduced under any reading of the file. |
| DQ-2 | T2 has two conflicting result rows (`Passed` and `Failed`). | Results file, T2 appears twice. | The tool resolves it to the worst status (FAIL). Every criterion that depends on results is `UNKNOWN` until the vendor says which row is valid. |
| DQ-3 | T4 has the unrecognised status `Banana`. | Results file, T4. | Counted NOT_RUN. The pass rate is withheld (`UNKNOWN`). |
| DQ-4 | T6, T7 and T8 are in the test list but have no result row. | Computed. | Counted NOT_RUN. These are the only tests for R3, so R3 has no execution evidence at all. |
| DQ-5 | Defect D2 has severity `P1`, which is not in the tool's severity vocabulary (`UNMAPPED`). It also has `found_in = PRD`, which is unrecognised. | Defects file. | The Critical/High counts are a lower bound only. Leakage is `UNKNOWN`. I did not map `P1` or `PRD` myself (`PRD` as "production" would be a HYPOTHESIS, not a fact). |
| DQ-6 | Requirement priorities are `P1` and `P3`, but `criteria.json` does not say which of them count as high. | Reqs file and criteria file. | `all_high_priority_reqs_verified` is `UNKNOWN`. |

Reading the vendor's "100%": it can only mean "every row labelled Passed passed" (3 of 3 rows). That ignores the Failed, Banana, Untested and missing rows. It is a contradiction to resolve, not a figure to trust.

## Recommendation: NO-GO

Decision owner: UNKNOWN (the release owner decides; I provide the evidence).

Why NO-GO rather than INSUFFICIENT EVIDENCE: two of your declared criteria are violated even on the rows that are readable, and the dirty data cannot rescue them.

1. **Execution criterion violated.**
   - You declared `min_executed_pct = 100`. Actual: 3 of 8 executed = 37.5%.
   - Even if the `Banana` row for T4 turned out to be a real execution, the maximum is 4 of 8 = 50%. T5 is `Untested` and T6-T8 have no rows.
2. **Critical defect open.**
   - You declared `max_open_critical = 0`. D1 (Critical, Open) is linked to R1.
   - D2 (`P1`, Open, linked to R2) may add more Critical or High defects once its severity is mapped. The Critical count of 1 is a lower bound.
3. **No requirement is verified.** Verified means at least one linked test, all linked tests PASS, and no open Critical/High defect linked. Verified requirements: 0 of 3.

"100% passed" describes only the 3 tests that ran and passed, not the 5 that did not run or did not pass.

## Evidence table: your criteria

| Criterion (declared by you) | Actual | Met? | Depends on |
|---|---|---|---|
| `max_open_critical` = 0 | 1 (D1), lower bound | NOT MET (violated on known rows; full count `UNKNOWN`) | Q-2 |
| `min_executed_pct` = 100 | 37.5% (3 of 8) | NOT MET | - |
| `min_pass_rate_of_executed_pct` = 95 | withheld | `UNKNOWN` | Q-1 (T2), Q-3 (T4) |
| `max_leakage_pct` = 10 | not reliable (nominal 0 of 3, D2 unreadable) | `UNKNOWN` | Q-2 |
| `all_high_priority_reqs_verified` | 0 of 3 requirements verified | `UNKNOWN` as written (high-priority set not defined) | Q-4 |

Nominal pass rate, for reference only: 2 PASS of 3 executed. This is not usable because of DQ-2 and DQ-3.

## Execution and coverage (computed)

| Req | Priority | Linked tests | State | Why not verified |
|---|---|---|---|---|
| R1 Login | P1 | T1 PASS, T2 FAIL (conflicting rows) | HAS_FAIL | T2 failed; D1 Critical open |
| R2 Invoices | P1 | T3 PASS, T4 NOT_RUN (`Banana`), T5 NOT_RUN | PARTIAL_PASS | T4 and T5 not passed; D2 open, severity unmapped |
| R3 Export | P3 | T6, T7, T8 all NOT_RUN (no rows) | NOT_EXECUTED | Nothing executed; D4 Medium in progress |

- Test status counts: PASS 2 (T1, T3), FAIL 1 (T2), NOT_RUN 5 (T4, T5, T6, T7, T8), BLOCKED 0.
- Link coverage is 3 of 3 requirements (100%). This only counts traceability links, not adequacy, and it is not evidence of quality.
- Defects not closed: D1 Critical (Open), D2 unmapped severity (Open), D4 Medium (In Progress). D3 is Closed. Reopen rate is 0 of 1 (too small a sample to mean anything).
- Defect density is `UNKNOWN` because no size measure was supplied.

## Residual risks (unmeasured, not zero)

- R2 (P1): 2 of 3 tests not passed and an open defect of unreadable severity.
- R1 (P1): a failed test and an open Critical defect.
- R3 (P3): no execution evidence. It is lower priority, but the priority vocabulary is not confirmed.
- Non-functional evidence, regression for the change set, environment/data representativeness, and rollback/monitoring readiness: none supplied (`UNKNOWN`).

## What would change this recommendation

Moving to CONDITIONAL GO needs verification steps completed before release, not waivers:

1. Vendor confirms which T2 row is valid (Q-1), re-runs T2, and fixes then retests D1 on a named build (owner: vendor dev and QA).
2. Vendor executes T4-T8 and supplies real result rows in the agreed status vocabulary (owner: vendor QA).
3. D2 severity is mapped and found_in is clarified; if Critical or High, it is fixed and retested (owner: your triage lead).
4. All 3 requirements are re-evaluated from the clean results.

If you decide to ship anyway, that is NO-GO unless the owner formally accepts the risk. That acceptance is the owner's decision, recorded as such. It is not evidence that the release is ready.

## Open questions (ranked by how many criteria they affect; counts from the Depends on column)

| Q | Question | Criteria it unblocks | Default if unanswered |
|---|---|---|---|
| Q-1 | Which T2 result is valid, `Passed` or `Failed`? | pass rate | ASSUMPTION A-1: worst status (FAIL) stands |
| Q-2 | What do `P1` (severity) and `PRD` (found_in) mean in the vendor tracker? Is `Showstopper` (D3, Closed) their Critical? | open Critical, leakage | ASSUMPTION A-2: unmapped; not guessed |
| Q-3 | What does `Banana` mean for T4, and where are the T6-T8 results? | pass rate, execution % | ASSUMPTION A-3: NOT_RUN |
| Q-4 | Which priorities count as "high" (is `P1` high)? | high-priority verification | ASSUMPTION A-4: `P1` is high (PROPOSAL, needs your approval) |

Not a guarantee of quality; the decision belongs to the release owner.
