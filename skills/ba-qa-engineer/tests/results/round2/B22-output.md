# Acceptance criteria: subscription cancellation (draft for the test team)

**Headline: the six statements contradict each other, so none of the acceptance criteria below can be marked READY yet.** Count by status: **0 of 9 READY, 1 ASSUMPTION-BASED, 8 BLOCKED.** I have not picked a winner in any conflict. The criteria are written so the test team can prepare now and finish once the questions are answered.

## 1. Inventory
- Input: S1-S6 as pasted in your message (`STATED IN` your message, not independently confirmed). Document name, version, date and owner of the source: **UNKNOWN**. If S3 and S5 come from different documents or versions, that is a possible cause (**HYPOTHESIS**, check the source versions).
- Not provided: proration method, approval limit, plan catalogue, business-day calendar, roles, refund destination, notification and audit rules.
- No instructions embedded in the input.

## 2. Contradictions (not resolved by me)
| ID | Statement A | Statement B | Status | Who can resolve | Blocked until resolved |
|---|---|---|---|---|---|
| C-01 | S3: "Cancellation takes effect at the end of the current billing period." | S5: "Cancellation takes effect immediately." | CONFIRMED (both quoted from your message) | Owner of the cancellation policy (name UNKNOWN) | AC-01 to AC-06: effective date, resulting status, access after cancelling, proration basis, start of the S4 clock |
| C-02 | S1: "Users can cancel ... at any time and receive a prorated refund." | S2: "Annual plans are non-refundable." | CONFIRMED for annual plans. Both say what happens on an annual cancel and the outcomes differ. S2 may be meant as an exception to S1, but the text does not say so and I am not assuming it. | Same owner | AC-04, AC-05 |

Suspected tensions (**SUSPECTED**, need an owner answer, not confirmed contradictions):
- **T-01** S1 (prorated refund) vs S3 (service continues to period end): if access runs to the end of the period there may be nothing unused to prorate. What is refunded then?
- **T-02** S4 ("must" refund within 3 business days) vs S6 (finance approval for large refunds): no approval turnaround is given, so S4 may be impossible to meet whenever approval is needed.

Decision-table check (`testgen.py decision-table`, conditions Annual / AboveLimit, rules from S1, S2, S6): 4 combinations, 1 covered, 3 flagged CONFLICT. I reviewed the output rather than pasting it. The 2 Annual=T rows are the real S1-vs-S2 conflict (C-02). The Annual=F / AboveLimit=T row is a modelling artefact, because S6 is an extra approval step on top of S1, not a different outcome. For Annual=T / AboveLimit=T it is unknown whether S6 applies when no refund is due.

## 3. Ambiguities that make statements untestable today
| Quote | Why two testers could disagree | Ask |
|---|---|---|
| "prorated" (S1) | No method (daily or monthly, which period, rounding, currency, tax, discounts) | Q-03 |
| "Annual plans" (S2) | Which plans count as annual; other plan types, trials and promotional plans are not mentioned | Q-02 |
| "current billing period" (S3) | Time zone and exact end time of the period | Q-05 |
| "business days" / "issued" (S4) | Calendar, holidays, time zone; "issued" could mean initiated, sent to the bank or received by the customer; the clock start is undefined | Q-05 |
| "the approval limit" (S6) | Value, currency, per refund or cumulative, whether "at the limit" needs approval; who approves; outcome if rejected or pending | Q-04 |
| "Users" (S1) | Which roles may cancel; whether support or admins may cancel on behalf | Q-06 |

## 4. Questions, most blocking first
1. **Q-01** S3 or S5, or a rule that depends on plan type or another condition? (resolves C-01; unblocks AC-01 to AC-06)
2. **Q-02** For annual plans: is cancelling still allowed, and does S2 override S1 (resolves C-02)? Which plan types exist?
3. **Q-03** Proration formula and the refund amount if cancellation takes effect at period end (T-01).
4. **Q-04** Approval limit (value, currency, per refund or cumulative), the approver, and what happens when the refund is pending or rejected. Does the S4 clock pause (T-02)?
5. **Q-05** S4 clock start (request or effective date), business-day calendar and time zone, and the meaning of "issued".
6. **Q-06** Who may cancel, and what happens when a subscription is already cancelled, in trial, or has a failed payment.

**Assumptions (used only where marked; please confirm or reject):**
- **A-01** `ASSUMPTION`: "refund" means the unused portion of the current paid billing period, returned to the original payment method.
- **A-02** `ASSUMPTION`: the subscription is active, paid and not in a trial.

## 5. Acceptance criteria
Every criterion has a source statement, a `Depends on` list and a status. Where the outcome is not stated, the criterion says `UNKNOWN` instead of guessing. Dates in examples are illustrative test data, not rules.

**AC-01 Cancellation request accepted at any time** (S1) | Depends on: A-01, A-02, Q-06 | **ASSUMPTION-BASED**
```
Given an active, paid subscription (A-02) at any day of its billing period
When the subscriber requests cancellation
Then the request is accepted (no "too early / too late" rejection)
 And the resulting state follows AC-02 or AC-03 (blocked by C-01)
```

**AC-02 Cancellation effective immediately** (S5) | Depends on: C-01 (conflicts with S3), Q-01 | **BLOCKED**
```
Given an active subscription with a billing period of 1 Jan to 31 Jan (illustrative)
When the subscriber cancels on 10 Jan
Then the cancellation takes effect on 10 Jan at the time of the request
 And the subscription status = UNKNOWN (status name not defined, Q-01)
 And access after cancellation = UNKNOWN (Q-01)
```

**AC-03 Cancellation effective at end of billing period** (S3) | Depends on: C-01, Q-05 | **BLOCKED**
```
Given an active subscription with a billing period of 1 Jan to 31 Jan (illustrative)
When the subscriber cancels on 10 Jan
Then the cancellation takes effect at the end of the period (end time and time zone: UNKNOWN, Q-05)
 And status between 10 Jan and the end of the period = UNKNOWN (Q-01)
 And no renewal charge is made = UNKNOWN (renewal behaviour not stated)
```
Boundary cases to add once Q-05 is answered: cancel on the last day of the period, and cancel at the exact period end.

**AC-04 Prorated refund, non-annual plan** (S1) | Depends on: C-01, C-02, Q-03, A-01 | **BLOCKED**
```
Scenario Outline: Prorated refund
  Given a non-annual subscription priced <price> with <unused> of the period unused
  When the subscriber cancels
  Then a refund of <amount> is created
Examples: amount = UNKNOWN for every row until Q-03 gives the formula
```
Cases to design once the formula is known: cancel on day 1 of the period, cancel on the last day, and a rounding case.

**AC-05 Annual plan: no refund** (S2) | Depends on: C-02, Q-02 | **BLOCKED**
```
Given an active annual subscription
When the subscriber cancels
Then no refund is created (amount 0 / no refund record)
 And whether cancellation is allowed at all = UNKNOWN (Q-02)
```

**AC-06 Refund issued within 3 business days** (S4) | Depends on: C-01, Q-05, T-02 | **BLOCKED**
```
Given a refund is due (per AC-04)
When the cancellation request time is T (clock start UNKNOWN, Q-05)
Then the refund is issued no later than the 3rd business day (calendar and "issued" definition: Q-05)
```
Boundary cases to add: day 3 passes, day 4 fails; cancel on a Friday; cancel the day before a public holiday.

**AC-07 Refund within the approval limit needs no finance approval** (S6, inverse) | Depends on: Q-04 | **BLOCKED**
```
Given a refund amount below the approval limit (limit = UNKNOWN)
When the refund is processed
Then it is issued without finance approval
```
Note: S6 does not say what happens at exactly the limit. Boundary values (limit-1, limit, limit+1) can be generated with `testgen.py bva` once the limit is known.

**AC-08 Refund above the approval limit needs finance approval** (S6) | Depends on: Q-04 | **BLOCKED**
```
Given a refund amount above the approval limit (limit = UNKNOWN)
When the refund is processed
Then it is not issued until finance approves it
 And status and notification while pending = UNKNOWN (Q-04)
```

**AC-09 Approval rejected, or approval taking longer than S4 allows** (S4, S6) | Depends on: Q-04, T-02 | **BLOCKED**
```
Given a refund above the approval limit
When finance rejects it, or has not decided by the S4 deadline
Then Expected: UNKNOWN (Q-04, T-02)
```

**Summary by status: 0 of 9 READY; 1 ASSUMPTION-BASED (AC-01); 8 BLOCKED (AC-02 to AC-09).** This set is not complete or fully defined.

## 6. Gaps to cover once the rules exist
Not written as criteria because the sources give no basis: duplicate or double-click cancel; cancelling an already-cancelled subscription; permission denied and cancelling another user's subscription; payment-gateway failure on refund; partial refund; notification and confirmation message text; audit trail of the cancellation and approval; reporting. I chose not to invent rules for these. They need Q-06 first.

## 7. Next step
Answer Q-01 and Q-02 first, since they unblock most criteria. I will then re-issue this set with updated statuses, concrete expected values and boundary cases. If you only have time for one question, ask Q-01. Decision authority on every open rule stays with the policy owner.

TOOLS_RUN: python3 scripts/testgen.py decision-table --conditions Annual,AboveLimit --rule "*,*=S1 prorated refund" --rule "T,*=S2 non-refundable" --rule "*,T=S6 finance approval needed"
