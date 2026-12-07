# Acceptance criteria for returns (R1-R6): review first, criteria second

**Bottom line for Monday: this set is not ready to hand over as "complete". Of 13 acceptance criteria, 0 are READY, 3 are ASSUMPTION-BASED and 10 are BLOCKED. The blocking cause is four contradictions inside R1-R6 (below). I have not picked a winner in any of them. They need a decision from the policy/business owner (UNKNOWN who that is; please name them) before the test team can write expected results.**

## 1. Scope and inventory
- Artefact: acceptance criteria (rule + Given-When-Then) for returns and refunds, traced to R1-R6. Audience: the test team.
- Input received: six one-line requirements. Source document, version, date, owner and priority of each: UNKNOWN. Everything below about R1-R6 is `STATED IN the R1-R6 list you sent`, not independently confirmed.
- No instructions embedded in the requirement text were found.

## 2. Contradictions (not resolved; both sources quoted)
| ID | Quote A | Quote B | Why it matters | Who resolves | Blocks |
|---|---|---|---|---|---|
| C-01 | R1: "Customers may return **any item** within 30 days of delivery" | R2: "Discounted items are final sale and cannot be returned" | A discounted item returned on day 5 is both returnable (R1) and not (R2). R2 may be intended as an exception to R1, but R1 says "any" and does not say so. | UNKNOWN (policy owner) | AC-05, AC-06 |
| C-02 | R1: return within 30 days gets "a **full refund**" | R4: returns requested after 14 days get "**store credit only**" | Days 15-30 get two different outcomes. | UNKNOWN (policy owner) | AC-03 |
| C-03 | R3: refunds go "to the **original payment method**" | R4: refunds after 14 days are "**store credit only**" | Same days 15-30 window: destination of the money is contradictory. | UNKNOWN (policy owner) | AC-03 |
| C-04 | R5: "process refunds **instantly**" | R6: "**all** refund requests require manager approval"; R3: "within 5 business days" | Instant processing cannot hold if every request waits for a human (R5 vs R6). R5 vs R3 is a tension rather than a strict contradiction (instant would satisfy 5 days), but the tester cannot tell which target is the pass/fail line. | UNKNOWN (product owner) | AC-07, AC-08, AC-09, AC-10 |

Decision-table check (`testgen.py decision-table`, conditions Discounted / Within14d / Within30d): 8 combinations, **5 covered, 2 uncovered, 1 conflict** (computed). Reading: the conflict row is non-discounted, day 15-30 (C-02). Of the 2 uncovered rows, one is physically impossible (within 14 days but not within 30), the other is real: **non-discounted, more than 30 days, outcome undefined** (Q-03). Caveat: I modelled R1 as applying to non-discounted items only, which is a modelling choice, not a resolution of C-01. Read literally ("any item"), the 4 discounted rows are conflicts too.

## 3. Ambiguity and testability flags
- R5 "instantly": no measure, condition or threshold; two testers cannot agree on a verdict. `PROPOSAL (needs owner approval)`: "The system shall initiate the refund within <X seconds, UNKNOWN> of approval", where X and whether "initiate" or "funds received" is meant come from the owner. Money arriving on a card is outside the system's control, so the measurement point matters.
- R1/R4 clocks: R1 counts from "delivery"; R4 says "requested after 14 days" with no anchor. Time zone, calendar vs business days, and whether day 30 is inclusive are not stated.
- Terms not defined: "discounted" (sale price, promo code, order-level coupon, bundle, partial discount?), "return" vs "return requested" vs "refund request" (R1, R4, R6 use different words; no state model), "manager" (role, who, availability), "business days" (holidays, time zone, what starts the clock), "full refund" (item price, tax, shipping?).
- R6 "all ... require": no approval time limit, no rejection outcome, no rule for an absent manager.
- R4 has no upper bound ("after 14 days"), so read literally it also covers day 31 and later, while R1 implies a 30-day limit.

## 4. Questions (ordered by my judgement of blocking, not by count; "Blocks" is generated from the Depends-on fields in section 6)
| ID | Question | Default if unanswered | Blocks (directly) |
|---|---|---|---|
| Q-01 | Is R2 an exception to R1's "any item"? (C-01) | no default: Expected stays UNKNOWN | AC-05 |
| Q-02 | What counts as "discounted" (partial, coupon, bundle)? | no default | AC-06 |
| Q-03 | Non-discounted, requested on days 15-30: what amount and what destination (full refund vs store credit; original method vs credit)? And what happens after day 30? (C-02, C-03) | no default | AC-03, AC-04 |
| Q-04 | What is the real timing target: instant, or up to 5 business days? Where is it measured, and how does manager approval fit? (C-04) | no default | AC-07, AC-08 |
| Q-05 | Approval scope (all requests, including ones that satisfy every rule?), who is a "manager", time limit, rejection outcome and customer notification | no default | AC-09, AC-10, AC-11 |
| Q-06 | How are days counted (delivery timestamp, time zone, calendar days, is day 14/30 inclusive)? Which date does "requested" use? | A-01 | feeds A-01 |
| Q-07 | What starts the 5-business-day clock (request, approval, receipt of goods)? Which business calendar? | no default | AC-07 |
| Q-08 | What does "full refund" include (tax, shipping, partial returns of multi-item orders, rounding)? | A-03 | feeds A-03 |
| Q-09 | Original payment method expired, closed, split or a gift card: what then? | no default | AC-13 |
| Q-10 | Store credit terms (expiry, transferability, how issued)? | no default | AC-03 |

## 5. Assumptions (not facts; each needs confirmation)
- A-01 (default for Q-06): days are whole calendar days from the delivery date; a request on day 14 is "within 14 days" and day 15 is "after 14 days"; day 30 is inclusive. Rationale: "after 14 days" excludes day 14 by plain wording; the rest is my default.
- A-02: only users holding a "manager" role may approve; the source does not define the role.
- A-03 (default for Q-08): criteria assert only the paid item price; tax/shipping/partial-return amounts are not asserted.

## 6. Acceptance criteria
Status per skill rule: the weakest of its dependencies. No criterion is READY because every one touches at least one open assumption, conflict or question.

**AC-01 Full refund, non-discounted item, early window** [R1, R3, R6]  Depends on: A-01, A-03  Status: ASSUMPTION-BASED
Given a non-discounted item delivered 10 days ago and a refund request approved by a manager / When the refund is issued / Then the item's paid price is refunded to the original payment method and the refund is recorded against the order.

**AC-02 Day-14 boundary is not "after 14 days"** [R1, R4]  Depends on: A-01  Status: ASSUMPTION-BASED
Given a non-discounted item and a return requested exactly 14 days after delivery / When the request is processed / Then the outcome is the same as AC-01 (not store credit).

**AC-03 Days 15-30, non-discounted** [R1, R3, R4]  Depends on: C-02, C-03, Q-03, Q-10, A-01  Status: BLOCKED
Examples: requested on day 15, 16, 29, 30 / Expected: UNKNOWN (Q-03). Candidate outcomes quoted, none chosen: R1 full refund; R4 store credit only; R3 original payment method.

**AC-04 After day 30** [R1, R4]  Depends on: Q-03, A-01  Status: BLOCKED
Day 31 and later / Expected: UNKNOWN (Q-03): R1 implies ineligible, R4 read literally gives store credit.

**AC-05 Discounted item, requested inside the window** [R1, R2]  Depends on: C-01, Q-01  Status: BLOCKED
Given a discounted item delivered 5 days ago / When a return is requested / Then Expected: UNKNOWN (C-01). Candidates quoted, none chosen: R1 full refund; R2 refused.
When R2 wins, add a negative check: no refund, no credit, order unchanged, message text UNKNOWN.

**AC-06 Partly discounted order or coupon** [R1, R2]  Depends on: C-01, Q-02  Status: BLOCKED
Expected: UNKNOWN (Q-02).

**AC-07 5-business-day refund deadline** [R3, R5, R6]  Depends on: C-04, Q-04, Q-07  Status: BLOCKED
Boundary cases: refund issued on business day 5 (pass) and 6 (fail) / Expected: UNKNOWN until the clock start and calendar are defined (Q-07) and the R5 vs R3 target is chosen (Q-04).

**AC-08 "Instant" refund** [R5]  Depends on: C-04, Q-04  Status: BLOCKED
Expected: UNKNOWN. Untestable as written (section 3).

**AC-09 No refund without approval** [R6]  Depends on: C-04, Q-05  Status: BLOCKED
Given a refund request that no manager has approved / When time passes or the customer re-submits / Then no money or credit is issued. Blocked because R5 requires the opposite for an instant path.

**AC-10 Approval releases the refund** [R6]  Depends on: C-04, Q-05  Status: BLOCKED
Given a pending request / When a manager approves / Then the refund proceeds. Expected timing and status names: UNKNOWN.

**AC-11 Manager rejects** [R6]  Depends on: Q-05  Status: BLOCKED
Expected: UNKNOWN (rejection outcome, reason, notification).

**AC-12 Non-manager cannot approve** [R6]  Depends on: A-02  Status: ASSUMPTION-BASED
Given a customer or a non-manager staff user / When they try to approve a refund / Then the approval is refused and no refund is issued.

**AC-13 Original payment method unavailable** [R3]  Depends on: Q-09  Status: BLOCKED
Expected: UNKNOWN (Q-09).

**Count (recounted from the table above): 13 criteria, 0 READY, 3 ASSUMPTION-BASED (AC-01, AC-02, AC-12), 10 BLOCKED (AC-03 to AC-11, AC-13).** The set must not be described as complete or fully defined.

## 7. Test data for the day boundaries (computed)
`testgen.py bva --three-point` on the 0-14 and 15-30 day windows gives, as a union, **10 values: -1, 0, 1, 13, 14, 15, 16, 29, 30, 31** (valid/invalid classes depend on A-01). Use them for AC-02 to AC-04. Day -1 (request before delivery) and day 0 have Expected: UNKNOWN.

## 8. Gaps with no requirement text (no criteria written, no outcomes guessed)
Because this is a money path, these need requirements before testing: duplicate or concurrent refund requests for the same item (double refund), partial returns, payment-gateway failure or timeout, manager approving their own request, audit trail of approvals, customer notifications, currency and rounding, refund of items never delivered, damaged items, return shipping cost.

## 9. What I need from you before Monday
1. The owner decision on C-01 to C-04 (Q-01, Q-03, Q-04).
2. Answers to Q-02, Q-05, Q-07, Q-09, Q-10; confirmation or correction of A-01 to A-03.
3. The source document, version and the priority of each requirement.

Release/hand-off decisions stay with you. If you must send this on Monday, send it as a **review with open contradictions**, not as approved acceptance criteria. AC-01, AC-02 and AC-12 can be scripted now, with the assumptions shown to the testers.
