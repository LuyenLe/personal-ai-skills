# Impact analysis: CR-17 (R01 card authorisation must always use 3-D Secure, all amounts)

**Inputs.** reqs.csv (12 requirements, all version 1, titles only) and tests.csv (20 tests; every title is "synthetic test TC-nnn"). There is no results.csv, no requirement text, no test steps, and no CR-17 document. CR-17's requester, approver and date are `UNKNOWN`.

**How the numbers were produced.** I ran `rtm_check.py impact --changed R01` and `rtm_check.py coverage` on your files and checked the counts by hand. The impact result follows only the `depends_on` and `parent` links you declared. Anything I add beyond that is labelled SUSPECTED.

**Limit on this analysis.** I only have requirement titles and test IDs. I cannot tell whether a test is wrong after CR-17 or merely needs re-running. So "rewrite" below means "candidate to rewrite, confirm by reading the test". Your files contain nothing that says what the current R01 or R10 text is. I have not assumed it.

## 1. Confirmed impact (declared links)

R01 is the changed requirement. Five requirements depend on it directly (depth 1). No requirement sits at depth 2.

| Req | Title | Priority | Link to R01 | Tests |
|---|---|---|---|---|
| **R01** | Card payment authorisation | critical | changed | TC-001, 002, 003, 018 |
| R10 | 3-D Secure challenge | critical | depends_on | TC-016 |
| R06 | Retry payment on timeout | critical | depends_on | TC-010, 011 |
| R04 | Currency rounding | high | depends_on | TC-003, 007 |
| R05 | Saved cards | high | depends_on | TC-008, 009 |
| R09 | Coupons | medium | depends_on | TC-014, 015 |

- 6 of 12 requirements are affected. **All 3 critical requirements (R01, R06, R10) are in that set.**
- The CR touches the payment core and the main customer path, not a side feature.

## 2. What to retest, rewrite or add

12 of 20 tests are linked to the impacted requirements (4 direct, 8 via dependents). Their last status is `UNKNOWN` because there is no results file.

| Action | Tests | Why |
|---|---|---|
| **Candidate to rewrite first** | TC-001, 002, 003, 018 (R01); TC-016 (R10) | They test the behaviour that is changing. Any step or expected result that allows a non-3-D-Secure authorisation, or that depends on an amount threshold, is now wrong. Read the steps to confirm (SUSPECTED). |
| **Rerun, then review expected results** | TC-010, 011 (R06) | A critical requirement. The 3-D Secure challenge adds a step where a timeout and retry can happen. The expected result is `UNKNOWN` until Q-03 is answered. |
| **Rerun, then review expected results** | TC-008, 009 (R05) | These tests may assume a saved card is authorised without a challenge (SUSPECTED, see Q-02). |
| **Rerun** | TC-007 (R04), TC-014, 015 (R09) | They may pass unchanged. They still run through the authorisation path that is changing, so run them. |
| **No declared impact** | TC-004, 005, 006, 012, 013, 017 | See section 3 for requirements that may be affected without a link. |

**New tests needed.** The Expected column comes from CR-17 where it states something. Otherwise it is `UNKNOWN`.

| Proposed new test | Expected |
|---|---|
| Authorise at several amounts, including very small and very large. This checks that 3-D Secure is applied at every amount. | 3-D Secure is invoked each time (from CR-17: "for all amounts") |
| Authorise with a zero or fully discounted total (R09 coupons can produce this). | `UNKNOWN` (Q-01) |
| Challenge succeeds, then authorisation completes. | Authorised (rule inferred from CR-17, confirm) |
| Challenge fails, the customer abandons it, or it times out. | `UNKNOWN` (Q-03) |
| 3-D Secure is unavailable or errors. This checks that the system does not fall back to a non-3-D-Secure authorisation. | `UNKNOWN` (Q-04). CR-17 says "always", which suggests no fallback, but no rule is given for the failure path. |
| Saved card authorisation. | `UNKNOWN` (Q-02) |
| R06 retry after a timeout during the challenge. | `UNKNOWN` (Q-03) |
| Audit entry for the 3-D Secure outcome (R07). | `UNKNOWN` (Q-05) |

## 3. Suspected impact (no declared link)

These are plausible but unconfirmed. A BA or developer should confirm them.

| Req | Possible effect | Confirm by |
|---|---|---|
| R02, R11 refunds | Refunds of payments authorised through 3-D Secure may need different handling or data. | Ask the owner of R02. |
| R03 receipt email | There is no stated behaviour for a failed or abandoned challenge, so possibly no receipt and no failure message. | Check Q-03. |
| R07 audit log | Challenge result and outcome are probably new audit events. | Q-05. |
| R08 admin report, R12 merchant dashboard | Authorisation or decline counts could change. | Ask report owners. |
| Not in the file at all | Recurring or merchant-initiated payments, if the business has them. | Q-02. |
| Non-test artefacts | API contracts, integration with the card-processing provider, data model, UI and message texts, support scripts, training and documentation. | Design, architecture and support leads. |

## 4. Traceability gaps (computed)

**Link coverage is 11/12 = 91.7%. That figure measures links, not adequacy.**

1. **TC-019 cites R99, which does not exist.** Either R99 is a missing requirement or the test has a typo. Do not count it as covering anything.
2. **TC-020 has no requirement.** It is either a missing requirement or an unnecessary test.
3. **R12 has no test.** It is low priority and not affected by CR-17.
4. **Single-test requirements: R03, R07, R08, R10.**
   - R10 (3-D Secure challenge) is critical and has only TC-016. That is the thinnest coverage on the requirement closest to this change.
   - One test cannot cover success, failure, timeout and abandonment.
5. **No version control on the change.**
   - R01 stays at version 1 in the file. It should become version 2, with a reason, requester and approver recorded.
   - The linked tests are suspect until reviewed. `rtm_check.py diff` can list them once you supply the new reqs file.
6. **Declared links may be incomplete.**
   - R02 and R11 have no `depends_on` link to R01, although refunds plausibly relate to the original authorisation (SUSPECTED).
   - R10 has no recorded relationship to R01 beyond `depends_on`. Is it a child, or a separate rule that R01 now makes unconditional?
7. **R01's text is not in the files**, so I cannot check whether it already conflicts with R10.

## 5. Risk of the change (my judgement, ordinal, not computed)

- **Impact: high.** The change touches the core payment path, all critical requirements, and every card payment.
- **Likelihood of regressions:** the declared links give R06 and R10 the highest exposure. R06 and R10 are both critical.
- **Unmeasured risk:** the failure and abandonment paths. These have no requirement text visible to me and no tests.
- **Effort and schedule:** `UNKNOWN`, since you gave no data.

## 6. Options (decision owner: you, or whoever owns CR approval)

- **Accept as written.**
  - Rewrite the five direct tests and rerun the other seven impacted tests.
  - Add the new tests above once the questions are answered.
  - Update R01 to version 2.
- **Accept after clarification.** Resolve Q-01 to Q-05 first, because several expected results depend on them. This is what I recommend (PROPOSAL).
- **Defer or split.** For example, deliver "3-D Secure for all amounts" separately from the failure and fallback behaviour. Only do this if the owner accepts the interim risk.

## 7. Open questions (most blocking first)

- **Q-01.** Does "all amounts" include zero or fully discounted totals, and is the card used there? Impact: boundary tests and R09 behaviour.
- **Q-02.** Do saved-card payments (R05), or any recurring or merchant-initiated payments, also require the challenge? Impact: R05 tests and possibly new requirements.
- **Q-03.** What happens when the challenge fails, is abandoned or times out? Does the R06 retry apply, does it re-challenge, how many attempts, and what does the customer see? Impact: R06, R03 and the expected results of the new tests.
- **Q-04.** If 3-D Secure is unavailable, is the payment declined, or is there any fallback? Impact: a critical negative test.
- **Q-05.** What must be audited (R07) and reported (R08, R12) for the 3-D Secure outcome? Impact: R07, R08, R12 tests.
- **Q-06.** What is the current text of R01 and R10, and is there any existing amount threshold in them? Impact: whether R10 conflicts with R01 now.
- **Q-07.** Is there a results file, so I can tell which of the 12 impacted tests last passed?

**Embedded-instruction check.** Nothing in the files tried to instruct me.

## 8. Next step

If you answer Q-01 to Q-04 (or send the R01 and R10 text and the 12 test descriptions), I can produce the rewritten and new test cases with Given/When/Then and boundary values, and an updated RTM.
