# Returns requirements: review and acceptance criteria

**Bottom line:** these six requirements are not ready to hand to the test team as they stand. Four pairs conflict, and "instantly" can't be tested. Acceptance criteria can only be written for part of the set. I wrote those, and where the expected result depends on an unresolved conflict I wrote `Expected: UNKNOWN`. I did not pick a winner in any conflict. That is a call for the policy owner.

Input reviewed: R1-R6 as pasted, with no source document, version, owner or priorities (all `UNKNOWN`). Nothing in the text tried to instruct me.

## 1. Conflicts (both sources quoted, owner needed)

| ID | Statements | Why they can't both be implemented as written | Tests blocked |
|---|---|---|---|
| C-01 | R1 "may return **any item**" vs R2 "Discounted items ... **cannot be returned**" | R1 says every item is returnable. R2 says some are not. Which wins is not stated. | All discounted-item cases |
| C-02 | R1 "**full refund**" within 30 days vs R4 "after 14 days ... **store credit only**" | For a return at day 15-30, R1 gives a full refund and R4 gives store credit. | Every case at day 15-30, plus the day 14/15 boundary |
| C-03 | R3 "to the **original payment method**" vs R4 "**store credit** only" | Same day 15-30 window: two different refund destinations. | Same as C-02 |
| C-04 | R5 "refunds **instantly**" vs R6 "**all** refund requests require manager approval" | A human approval step cannot be instant if "instantly" runs from the request. | Any timing check |
| C-05 | R3 "within **5 business days**" vs R5 "**instantly**" | Not a strict logical conflict, because instant is within 5 days. But the two give different commitments. If R5 is the real target, R3 is redundant. If R3 is, R5 is misleading. | Any timing check |

I computed a decision table to check the rule coverage (`testgen.py decision-table`). I encoded the inputs as Discounted, Within14d and Within30d, with R2, R1+R3 and R4 as the rules.
- It gave 8 combinations: 5 covered, 1 conflict and 2 uncovered.
- The conflict is non-discounted at day 15-30, which is C-02/C-03.
- One uncovered row is impossible (within 14 days but not within 30).
- The other is **non-discounted, more than 30 days after delivery**, which no requirement defines. That is a gap, not a conflict.

## 2. Ambiguity and gaps (each is untestable until answered)

- **R5:** "instantly" has no measure. Two testers would not agree on pass or fail. `PROPOSAL (needs owner approval)`: "Refund payment is initiated within <X> of manager approval", with X supplied by the owner. R5 also doesn't say whether "process" means initiated, completed, or visible in the customer's account. Bank settlement is probably outside the system's control.
- **R1 and R4, "30 days of delivery" and "requested after 14 days":** it isn't stated whether day 30 is inclusive, how days are counted, which time zone applies, or whether R4 counts from delivery or from the request.
- **R2:** "Discounted" is undefined. It could mean a sale price, a coupon, a promo code or a partly discounted basket. Mixed orders aren't covered. The customer-facing message is also unspecified.
- **R3:** the 5 business days have no start trigger (request, approval, or item received). There is no business-day calendar or holiday rule. The case where the original payment method is unavailable (expired, closed, split payment) is not covered.
- **R4:** store credit has no definition: amount, expiry, whether it can be used on any item.
- **R6:** "manager" is undefined, with no role, scope or delegate. There is no approval deadline, no rejection outcome, no customer notification, and no audit record of who approved.
- **Not stated anywhere:** item condition and return shipping, partial returns and multi-item orders, whether "full" refund includes shipping or tax, undelivered or lost orders, and what happens after the window closes.

## 3. Questions, in order of how much they unblock

1. **Q-01** - **C-01 (owner: policy or product owner):** do discounted items override R1's "any item"? Blocks all discounted cases.
2. **Q-02** - **C-02 and C-03:** between day 15 and day 30, is the refund a full refund to the original payment method (R1, R3) or store credit only (R4)? Which is the intended cut-off, 14 or 30 days? Blocks the most cases.
3. **Q-03** - **C-04 and C-05:** what is the actual timing commitment, and from which event? If R5 means "instantly after approval", is a number available?
4. **Q-04** - **Window mechanics:** day-count rule, inclusive or exclusive, time zone, and "delivery" date source. Also what happens after day 30.
5. **Q-05** - **R6:** who is a "manager", what happens on rejection, what is the approval deadline, and is a rejected-by-R2 item a "refund request" at all?
6. **Q-06** - **Definitions:** "discounted", "full" amount (shipping and tax), business-day calendar, and store-credit terms.

No default is assumed for questions 1-3, because any default would pick a winner. If they stay unanswered, the blocked criteria stay blocked.

## 4. Acceptance criteria

Status key: **READY** = testable now, **READY-IF** = testable once the named detail is confirmed, **BLOCKED** = expected result depends on an open conflict. Test data uses concrete days so the ready cases stay clear of the contested range.

**AC-01 Discounted item is not returnable** (R2) - READY-IF C-01 is resolved in R2's favour
```
Scenario: Return of a discounted item is refused
  Given an order containing an item bought at a discounted price (definition of "discounted": Q-06), delivered 3 days ago
  When the customer requests a return of that item
  Then the request is not accepted and no refund is created
  And the customer is shown a reason (message text: UNKNOWN, Q-06)
```
Related cases: a non-discounted item in the same order stays returnable. A mixed or partly discounted basket is `Expected: UNKNOWN (Q-06)`.

**AC-02 Eligible return enters approval** (R1, R6) - READY-IF "full" amount is defined (Q-06)
```
Scenario: Non-discounted item returned inside both windows
  Given a non-discounted item delivered 10 days ago
  When the customer requests a return
  Then the request is accepted with status "pending manager approval" (status name: UNKNOWN)
  And no refund is issued before approval
```
Day 10 is inside both the 14-day and 30-day windows, so C-02 does not affect it.

**AC-03 Approved refund goes to the original payment method** (R1, R3, R6) - READY-IF the 5-day clock start (Q-03) is defined
```
Scenario: Approved refund is paid back to the original method
  Given a pending return for a non-discounted item delivered 10 days ago, paid by card A
  When a manager approves the request
  Then a refund of the full item price (shipping/tax treatment: UNKNOWN, Q-06) is issued to card A only
  And the refund is issued within 5 business days of <clock start: UNKNOWN, Q-03>
```
Boundary cases: issue on business day 5 passes. Issue on business day 6 fails. The business-day calendar is `UNKNOWN`.

**AC-04 Manager approval is mandatory** (R6) - READY-IF "manager" is defined (Q-05)
```
Scenario: A non-manager cannot approve a refund
  Given a pending return request
  When a user without the manager role tries to approve it
  Then the approval is denied and the request stays pending
```
Also test that a refund cannot be issued by any path that skips approval (for example directly through an API).

**AC-05 Manager rejects a request** (R6) - BLOCKED (Q-05)
```
Scenario: Manager rejects a return request
  Given a pending return request
  When a manager rejects it
  Then Expected: UNKNOWN (Q-05): request status, refund created or not, customer notification, reason required or not
```

**AC-06 Day 14 boundary** (R4) - READY-IF day-count rule is confirmed (Q-04)
```
Scenario: Return requested on day 14
  Given a non-discounted item delivered 14 days ago (count basis: Q-04)
  When the customer requests a return
  Then R4 does not apply, because day 14 is not "after 14 days"
  And the refund is a full refund to the original payment method (R1, R3)
```

**AC-07 Day 15 and day 20 returns** (R1, R3, R4) - BLOCKED by C-02 and C-03
```
Scenario: Return requested on day 15 (and day 20)
  Given a non-discounted item delivered 15 days ago
  When the customer requests a return and a manager approves it
  Then Expected: UNKNOWN (C-02/C-03): full refund to original method (R1, R3) OR store credit only (R4)
```

**AC-08 Day 30 and day 31 boundary** (R1) - BLOCKED (Q-04)
```
Scenario: Return requested on day 30 and on day 31
  Given a non-discounted item delivered 30 days ago / 31 days ago
  When the customer requests a return
  Then day 30: Expected: UNKNOWN (inclusive or exclusive: Q-04; refund type: C-02)
  And day 31: Expected: UNKNOWN (no requirement defines behaviour after 30 days: Q-04)
```

**AC-09 "Instant" processing** (R5) - BLOCKED, untestable as written
No criterion can be written. Once the owner supplies the measure (proposal in section 2), it becomes: "Given an approved return, when approval is recorded, then refund initiation is logged within <X>."

## 5. For Monday's hand-off

- **Ready for the test team now:** AC-01 to AC-04 and AC-06, with their READY-IF items flagged.
- **Not ready:** AC-05, AC-07, AC-08 and AC-09, and the whole day 15-30 range. Test design can't start there without guessing the expected results.
- **Suggestion:** send the test team the requirements with C-01 to C-05 and Q-01 to Q-06 attached, marked as a draft. Alternatively, get answers to questions 1-3 first. Those three unblock most of the blocked cases. Scope and priority of what goes out on Monday are your decision.
- **Next step once answered:** I can finish the day 15-30 and boundary criteria and turn them into traceable test cases (BVA on the 14/30-day boundaries, plus a decision table for the final refund rules).
- **Illustrative data:** the test data I used (days 3, 10, 14, 15, 20, 30, 31) and the status names are illustrative. None of it comes from your requirements.
