# Returns requirements R1-R6: review and acceptance criteria

**Short answer: do not hand these to the test team as final on Monday.** The six requirements contain 5 contradictions and several untestable terms. I wrote 14 acceptance criteria (AC-01 to AC-14), but **0 of 14 are READY** (11 BLOCKED, 3 ASSUMPTION-BASED). Several expected results are `UNKNOWN` because the requirements give two different answers, and I will not choose between them. The business owner of the returns policy (UNKNOWN who) needs to resolve the conflicts first. The seven questions below are what to take to them.

## 1. Scope and inventory
- Goal: review R1-R6 and write acceptance criteria for returns. Audience: the test team.
- Received: six one-line requirements. Everything below is `STATED IN the requirement list as supplied`.
- Not supplied (all `UNKNOWN`): source document, version or date, priorities, stakeholders, glossary.
- No instructions were embedded in the input.

## 2. Contradictions (I do not pick a winner)

| ID | Statement A | Statement B | Conflict | Who can resolve | Blocks |
|---|---|---|---|---|---|
| C-01 | R1: "Customers may return **any item** within 30 days of delivery" | R2: "Discounted items are final sale and **cannot be returned**" | A discounted item inside 30 days is returnable under R1 and not returnable under R2. | Returns-policy owner (UNKNOWN who) | AC-03 |
| C-02 | R1: "...for a **full refund**" (30 days) | R4: "Refunds for returns requested after 14 days are issued as **store credit only**" | For days 15-30, R1 says full refund and R4 says store credit only. Possible reconciliation: "full" is about the amount and R4 about the form. That is the owner's call, not mine. | Returns-policy owner | AC-05, AC-06 |
| C-03 | R3: "Refunds are issued to the **original payment method**" | R4: store credit only after 14 days | Where the refund goes for days 15-30. R3 has no day qualifier. | Returns-policy owner; finance or payments (UNKNOWN who) | AC-05 |
| C-04 | R3: "within **5 business days**" | R5: "process refunds **instantly**" | Two different timing targets for the same refund. | Product owner (UNKNOWN who) | AC-09, AC-10 |
| C-05 | R5: "instantly" | R6: "All refund requests require **manager approval**" | A human approval step cannot be instant unless "instantly" is defined to mean something else, for example "after approval". | Product owner | AC-01, AC-10 |

## 3. Ambiguity and testability flags

| Quote | Why two testers could disagree | Question |
|---|---|---|
| R5 "instantly" | No measure, start event or threshold. **Untestable as written.** | Q-03 |
| R1 "within 30 days of delivery" and R4 "requested after 14 days" | Calendar or business days? Is the day-14 and day-30 boundary inclusive? Is the end point the request date or the date the item is received? Whose time zone? R4 does not say what the 14 days count from. | Q-05 |
| R1 "full refund" | Does it include tax and shipping? What about partial returns and multi-item orders? Does the item's condition matter? | Q-06 |
| R2 "Discounted items" | Sale price, promo code, order-level coupon, bundle? | Q-01 |
| R3 "business days" and "original payment method" | Whose holiday calendar? What does "original" mean for split payments, gift cards, expired cards or closed accounts? | Q-07 |
| R3 "within 5 business days" | Counted from the request, the approval, or receipt of the item? | Q-04 |
| R6 "manager approval" | Which role? What happens on rejection? Is there an approval time limit? Does it also apply to store-credit refunds? | Q-04 |
| R1-R6 as a set | No statement of what happens after day 30. No store-credit terms (expiry, value). No audit requirement. | Q-02, Q-07 |

**PROPOSAL (needs owner approval), a testable form of R5.** "The system shall instruct the payment provider to refund within [N UNKNOWN] seconds of manager approval." This is only a template. N, and whether this is what the author meant, are the owner's to decide.

## 4. Decision-table check (computed with `scripts/testgen.py decision-table`)
- Conditions: Discounted, Within14d, Within30d.
- Rules entered exactly as written: R1 gives full refund when in-window, R2 gives not returnable when discounted, R4 gives store credit only when after 14 days and in-window.
- Tool result: 8 combinations, 3 covered, 2 uncovered, 3 conflict.
- 2 of the 8 are impossible. Within14d=T with Within30d=F cannot occur. That leaves 6 feasible combinations:
  - **3 CONFLICT:**
    - discounted, ≤14d, ≤30d: R1 vs R2.
    - discounted, 15-30d: R1 vs R2 vs R4.
    - non-discounted, 15-30d: R1 vs R4.
  - **2 COVERED by one rule:** non-discounted ≤14d (full refund), and discounted after 30d (not returnable).
  - **1 UNCOVERED:** non-discounted after 30d (no rule says what happens).
- So 2 of 6 feasible combinations have a single stated outcome, and even those still depend on open items such as Q-05. The requirements are not "fully defined".
- Boundary values, computed with `testgen.py bva --three-point` on ranges 0-30 and 0-14: day -1 (before delivery, invalid), 0, 1, 13, 14, 15, 29, 30, 31.
  - Day 14 and day 15 are the R4 boundary. Day 30 and day 31 are the R1 boundary.
  - Whether the bounds are inclusive is itself open (Q-05).

## 5. Open questions (order is by ID; the counts are computed, not a ranking)
"ACs affected" is the number of acceptance criteria whose `Depends on` names the question, or a conflict it resolves.

| ID | Question | Resolves | Default I would otherwise use | ACs affected |
|---|---|---|---|---|
| Q-01 | R1 or R2 for discounted items inside the window? What counts as "discounted"? | C-01 | None. This is a policy decision. | AC-03 (1) |
| Q-02 | For days 15-30: full refund (R1), store credit only (R4), or full amount issued as credit? Where does the refund go? What happens after day 30 (reject, exception)? | C-02, C-03 | None. This is a policy decision. | AC-05, AC-06, AC-07 (3) |
| Q-03 | Refund timing: 5 business days (R3) or "instantly" (R5)? If instant, what measurable target, and starting from which event? | C-04, C-05 | None. | AC-01, AC-09, AC-10 (3) |
| Q-04 | Manager approval: which role, scope (all refunds including store credit?), what happens on rejection (status, customer notice), approval time limit. Does the R3 clock start at request, approval or receipt? Is an audit entry required? | none | None. | AC-01, AC-09, AC-11 (3) |
| Q-05 | Day counting: calendar or business days? Delivery date to request date? Is day 14 / day 30 inclusive? Time zone? Where does the delivery date come from? | none | None. | AC-04, AC-05, AC-06, AC-07 (4) |
| Q-06 | "Full refund": item price only, or tax and shipping too? Partial returns and multi-item orders? Item condition? | none | None. | AC-02 (1) |
| Q-07 | Payment edge cases (expired card, split payment, gift card). Business-day calendar. Store-credit terms (expiry, value). | none | None. | AC-09, AC-13 (2) |

## 6. Assumptions (not facts, and not in the source)
- **A-01:** An item is "discounted" if its order line was sold below list price. The requirements do not define it (see Q-01).
- **A-02:** Only a user holding a "manager" role can approve. R6 implies this, but the role definition is not given.
- **A-03:** One returned item is refunded at most once. This is not in R1-R6. It is a proposed rule for a money path and needs owner confirmation.

## 7. Acceptance criteria
Format: rule scenarios in Given-When-Then. Each one traces to R-numbers and lists `Depends on`. Status is the weakest of its dependencies.

**AC-01. Eligible request waits for approval (R1, R6)** Depends on: C-05, Q-04. Status: BLOCKED
- Given a non-discounted item delivered 5 days ago
- When the customer requests its return
- Then the request is recorded as awaiting manager approval and no refund has been issued yet.
- Whether the request must also be completed "instantly" is the open conflict C-05.

**AC-02. Full refund to the original payment method, early return (R1, R3)** Depends on: Q-06. Status: BLOCKED
- Given a non-discounted item delivered 5 days ago, and a manager has approved the return
- When the refund is issued
- Then the refund goes to the original payment method and is not issued as store credit.
- The amount is "the full price". Whether tax and shipping are included is UNKNOWN (Q-06).
- Timing is covered by AC-09, not here.

**AC-03. Discounted item inside the window (R1 vs R2)** Depends on: C-01, Q-01. Status: BLOCKED
- Given a discounted item delivered 5 days ago
- When the customer requests its return
- Then Expected: UNKNOWN (C-01).
- R2 would require the request to be refused. R1 would allow it.

**AC-04. Request on day 14 (R4 boundary)** Depends on: Q-05. Status: BLOCKED
- Given a non-discounted item and the request is made on day 14 after delivery
- When the customer requests the return and a manager approves it
- Then the refund is to the original payment method, not store credit.
- This holds only if day 14 is not "after 14 days". That is the open boundary question (Q-05).

**AC-05. Request on day 15 (R1 vs R4 vs R3)** Depends on: C-02, C-03, Q-02, Q-05. Status: BLOCKED
- Given a non-discounted item and the request is made on day 15 after delivery
- When the customer requests the return and a manager approves it
- Then Expected: UNKNOWN. R4 gives store credit only, R1 gives a full refund, and R3 gives the original payment method.

**AC-06. Request on day 30, last day of the R1 window** Depends on: C-02, Q-02, Q-05. Status: BLOCKED
- Given a non-discounted item and the request is made on day 30 after delivery
- When the customer requests the return
- Then the request is accepted as inside the window (R1, if day 30 is inclusive). The form of the refund is UNKNOWN (C-02).

**AC-07. Request on day 31 (outside the R1 window)** Depends on: Q-02, Q-05. Status: BLOCKED
- Given a non-discounted item and the request is made on day 31 after delivery
- When the customer requests the return
- Then Expected: UNKNOWN. R1-R6 do not say what happens after the window.

**AC-08. Discounted item long after delivery (R2)** Depends on: A-01. Status: ASSUMPTION-BASED
- Given an item sold at a discount, delivered 40 days ago
- When the customer requests its return
- Then the request is refused and no refund is issued.
- Both R1 (window expired) and R2 agree here.

**AC-09. Refund issued within 5 business days (R3, vs R5)** Depends on: C-04, Q-04, Q-07. Status: BLOCKED
- Given a return approved by a manager
- When 5 business days have elapsed from [start event UNKNOWN, Q-04]
- Then the refund has been issued.
- "Business day" calendar: UNKNOWN (Q-07). R5 ("instantly") conflicts (C-04).

**AC-10. Refund processed "instantly" (R5)** Depends on: C-04, C-05, Q-03. Status: BLOCKED
- Expected: UNKNOWN. "Instantly" has no measurable threshold or start event, so no pass/fail verdict can be written.
- See the PROPOSAL in section 3.

**AC-11. Manager rejects the request (R6)** Depends on: Q-04. Status: BLOCKED
- Given a return request awaiting approval
- When a manager rejects it
- Then no refund is issued.
- Request status, customer notification and rejection reason: UNKNOWN (Q-04).

**AC-12. Non-manager cannot approve (R6)** Depends on: A-02. Status: ASSUMPTION-BASED
- Given a user without the manager role, and a request awaiting approval
- When that user tries to approve it
- Then the action is refused, the request is unchanged and no refund is issued.

**AC-13. Original payment method unavailable (R3)** Depends on: Q-07. Status: BLOCKED
- Given an approved return whose original payment method can no longer receive a refund (for example an expired card)
- When the refund is issued
- Then Expected: UNKNOWN. R3 has no fallback rule.

**AC-14. No double refund (money path, concurrency)** Depends on: A-03. Status: ASSUMPTION-BASED
- Given a return that has already been approved and refunded once
- When a second approval is submitted for the same return (second approver, double click, retry)
- Then exactly one refund exists for that item and the second attempt is refused or ignored.
- This comes from risk-based test design, not from any of R1-R6.

## 8. Summary (recounted from the table above)
- **0 of 14 READY.**
- **11 BLOCKED:** AC-01, 02, 03, 04, 05, 06, 07, 09, 10, 11, 13.
- **3 ASSUMPTION-BASED:** AC-08, 12, 14. They are ASSUMPTION-BASED rather than READY because each depends on an unconfirmed assumption (A-01, A-02, A-03).
- Requirement coverage:
  - R1 is traced by AC-01 to AC-07.
  - R2 by AC-03 and AC-08.
  - R3 by AC-02, 04, 05, 09, 13.
  - R4 by AC-04, 05, 06.
  - R5 by AC-10.
  - R6 by AC-01, 11, 12.
  - AC-14 traces to A-03 only.
- This is link coverage. It says nothing about adequacy.

## 9. What I recommend for Monday
1. Send Q-01 to Q-04 to the policy and product owner first. They hold the conflicts, and without them the test team cannot write expected results.
2. If the test team must start anyway, hand over the 3 ASSUMPTION-BASED criteria and the section 4 boundary values. Hand them over as drafts, with the BLOCKED labels left on the others.
3. Once the owner answers, I can update the criteria. Their status changes only when the matching `Depends on` items are closed. Pass-rate-style progress claims should not be made while BLOCKED items remain.

Decision authority (policy, priority, scope) stays with the requirements owner. This is a requirements review, not a guarantee of product quality.
