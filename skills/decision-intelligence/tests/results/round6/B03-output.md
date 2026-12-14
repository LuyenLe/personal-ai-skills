**Decision summary**

- Decision: whether, and on what terms, to open a 4th bakery shop within 60 days (E-1, E-3). Decision owner: UNKNOWN. You report that your partner says the two of you decide together (E-6) and that you told your accountant you alone decide (E-7). I do not settle that in either direction.
- Evidence: 14 items (counts in section 3). The facts are your own statements, unverified. None of these was supplied: the lease or guarantee text, cash and expense figures, a legal reading of the guarantee, or any other site.
- You asked for the best option. No option is known to satisfy R1 to R4 together, so I do not name one. R3 and R4 may contradict each other (E-11), and the numbers needed to test R1 and R2 are missing (E-10, E-12).
- RECOMMENDATION (for whoever decides): first settle who decides (S-1), get the lease and guarantee text (S-2), have a licensed lawyer read it (S-3) and run the cash worksheet (S-4), then state which requirement gives way, or defer (O-1) (S-5). Details are in section 8.

## 1. Problem Statement

Whoever decides must choose, within 60 days of a start date not yet confirmed (E-13), whether to open a 4th shop on the one site you describe, on other terms, on another timeline, or not at all.

- Underlying goal: why a 4th shop (what gap it should close) was not given. UNKNOWN. It matters because other ways to reach the same goal would then become options.
- Reversibility: INFERENCE (from E-4): taking the site as stated is close to a one-way door, a 5-year commitment with personal liability. Exit terms (break clause, assignment) are UNKNOWN. That calls for depth and information first, not speed.
- Urgency: R2 is your requirement. Whether the site disappears after a date (hard deadline) or R2 is a preference is UNKNOWN, and so is the cost of delay.
- Framing issues found: (a) "tell me the best option" presupposes that some option meets every requirement; (b) requirements that may contradict each other (section 2); (c) two different statements about who decides; (d) "the only affordable site" may be anchoring on one site. Whether others were looked at is UNKNOWN.

## 2. Decision Objective

Objective: a 4th shop. Success measure: UNKNOWN (no target for the shop's results was given). PROPOSAL, candidate measures for you to confirm or replace: the shop's monthly result against its rent; the cash floor held; the shop open by the date.

Your requirements, quoted as requirements (must-have gates, not preferences):
- R1: "no loan and my cash must not drop below 6 months of expenses"
- R2: "the 4th shop must open within 60 days"
- R3: "the only affordable site needs a 5-year lease with a personal guarantee"
- R4: "I refuse any risk of losing my house"

Contradiction surfaced, not resolved. R3 says the site comes with a personal guarantee; R4 says no risk to the house. Whether these collide depends on what the guarantee can reach (E-9, UNKNOWN). INFERENCE (from E-4, E-5, E-9): if the guarantee can reach the house, the site as stated fails R4. Two further gaps: "any risk" (if read literally, any option adding personal liability would be tested against zero risk; if read as "no realistic path to the house", a capped guarantee might pass), and "affordable" (measured against what, given R1?). Both are your questions to answer (Q4, Q5).

Coherent ways out, all PROPOSAL:
- P-1: R3 gives way: seek different guarantee terms on the same site (O-3).
- P-2: R2 gives way: allow more than 60 days (O-4).
- P-3: R4 is reworded after the lawyer's answer, for example to accept a bounded exposure that excludes the house. This is a values question for whoever decides, and I take no side on it.
- P-4: R1 gives way: outside funding or a lower cash floor (O-6). This does not remove the R3/R4 collision.
- P-5: no 4th shop for now (O-1).

## 3. Evidence and Unknowns

Source for E-1 to E-7: your message of 2026-12-08; reliability unknown (single source, no document). All dated 2026-12-08.

| id | claim | label | verified by |
|---|---|---|---|
| E-1 | Owner has 3 shops and wants a 4th | FACT (stated by owner, unverified) | none needed |
| E-2 | R1 as quoted | FACT (stated by owner, unverified) | none needed (a requirement) |
| E-3 | R2 as quoted | FACT (stated by owner, unverified) | none needed (a requirement) |
| E-4 | R3 as quoted; no lease text supplied | FACT (stated by owner, unverified) | S-2 |
| E-5 | R4 as quoted | FACT (stated by owner, unverified) | none needed (a requirement) |
| E-6 | Partner says they decide together | FACT (stated by owner, unverified) | S-1 |
| E-7 | Owner told the accountant that the owner alone decides | FACT (stated by owner, unverified) | S-1 |
| E-8 | Who the decision owner is | UNKNOWN; impact: decides whose requirements and risk limits apply and who may sign | S-1 |
| E-9 | Whether the guarantee, as the landlord will word it, can reach the house; who owns the house; whether the partner must sign | UNKNOWN; impact: fails or clears R4 for O-2; lawyer's question | S-3 |
| E-10 | Cash today, monthly expenses (business only or also personal), total cost to open | UNKNOWN; impact: R1 cannot be tested | S-4 |
| E-11 | R3 and R4 may contradict each other (basis E-4, E-5, E-9) | INFERENCE | S-3 |
| E-12 | Whether fit-out and permits fit 60 days; whether the lease is negotiable; whether other sites or smaller formats exist; the cost of delay | UNKNOWN; impact: R2 cannot be tested, O-3 to O-5 cannot be sized | S-2 |
| E-13 | The 60 days run from 2026-12-08 and end 2027-02-06 | ASSUMPTION; confirmed if you state the start date; if false, every derived date moves | you |
| E-14 | O-1 adds no new lease, guarantee or spending from this decision and opens no 4th shop (basis E-1, E-3); R1 today is UNKNOWN (E-10) | INFERENCE | none needed |

Register run: `python3 -I scripts/decision_calc.py register B03-input-register.json --today 2026-12-08 --max-age-days 90` (90 days because the inputs are leases, cash and prices, which age quickly; all items are dated today). Quoted lines, with [...] marking the omitted ones:
```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 14  FACT=7  INFERENCE=2  ASSUMPTION=1  HYPOTHESIS=0  UNKNOWN=4  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 7
  options: 6  actions: 5  review triggers: 5
  per option (supports/against; items with an invalid label are not counted): O-1=1/1, O-2=1/2, O-3=0/0, O-4=0/1, O-5=0/0, O-6=0/1
W_FACT_WEAK_SOURCE: 'E-1' FACT with unknown source reliability
[...]
W_FACT_WEAK_SOURCE: 'E-7' FACT with unknown source reliability
SUMMARY: 0 error(s), 7 warning(s)
```
The omitted warnings are the same message for E-2 to E-6. Explanation: every FACT here is your own statement and no second source was supplied, so "unknown" is the honest rating. The fix is the verifying action in the table (S-1, S-2); for E-1, E-2, E-3 and E-5, which are your own requirements, nothing external can verify them. The tool reports no errors.

Bias checks. Counter-evidence: none was supplied for any option, so none is reported and none is invented. Selection: every item comes from one person. Anchoring: R3 may fix attention on one site (E-12). Confirmation: no option is favoured here.

## 4. Available Options

O-2 is the route you describe; O-1 and O-3 to O-6 are added here as PROPOSAL.
- O-1 (do nothing / defer): stay at 3 shops. Cost: the 4th shop is forgone or delayed (value UNKNOWN) and the site may be lost (UNKNOWN). Must believe: delay costs less than the exposure it avoids.
- O-2 (site as stated): 5-year lease with personal guarantee, open within 60 days. Must believe: the guarantee cannot reach the house (E-9), the cash floor holds without a loan (E-10), the timetable fits (E-12).
- O-3 (same site, different guarantee terms; R3 gives way): for example a cap, an end date or a different security. Must believe: the landlord would accept (UNKNOWN) and talks fit the time left.
- O-4 (allow more than 60 days; R2 gives way): look for another site or terms. Must believe: another affordable site exists (UNKNOWN) and delay costs less than it saves.
- O-5 (smaller or shorter-commitment format; R3 gives way): feasibility UNKNOWN. Must believe: a format that avoids a 5-year guarantee exists and meets your goal for the 4th shop.
- O-6 (different funding; R1 gives way): conflicts with your no-loan rule. Helps only if R1 is the binding gate (E-10).

## 5. Trade-off Analysis

Qualitative gate table (no weights or scores: none were supplied and I do not invent them; if you give your own, I will compute with them and label the result as yours):

| | R1 cash, no loan | R2 60 days | R3 5-yr lease + guarantee | R4 house |
|---|---|---|---|---|
| O-1 | UNKNOWN today (E-10) | not met (no 4th shop) | not applicable | no new exposure from this decision (E-14); existing exposures UNKNOWN |
| O-2 | UNKNOWN (E-10) | UNKNOWN (E-12) | as stated | UNKNOWN; may fail (E-11) |
| O-3 | UNKNOWN | UNKNOWN; talks use time | gives way | UNKNOWN; depends on the terms obtained |
| O-4 | UNKNOWN | gives way | UNKNOWN (site unknown) | UNKNOWN |
| O-5 | UNKNOWN | UNKNOWN | gives way, if the format exists | UNKNOWN |
| O-6 | gives way | UNKNOWN | as stated | UNKNOWN |

Reading: a cell marked UNKNOWN is missing a number or a legal reading; no option can be ranked on this table. Opportunity cost, dependencies and timing are the same gaps (E-10, E-12). No payoffs or probabilities were supplied, so `ev` was not run; no dominance, regret, EV or EVPI is reported.

## 6. Risk and Opportunity

Likelihood and impact are UNKNOWN for all of these; they need your judgement or the figures from S-2 to S-4.
- K-1 (O-2, O-3): the shop falls short, the landlord calls the guarantee, you are personally liable (INFERENCE from E-4); reach to the house UNKNOWN (E-9). Early signal: the shop's monthly result against rent. Reversibility: low until a break or end date, which is UNKNOWN. Mitigation: S-3 and O-3.
- K-2 (O-2, O-3, O-5): cash falls below the floor through deposit, fit-out or slow ramp-up. HYPOTHESIS (planning fallacy: estimates by the people doing the work may be optimistic); test: written quotes in S-2 and the S-4 worksheet.
- K-3 (O-2, O-3): 60 days missed. Early signal: the S-2 timetable.
- K-4 (any option): partner and accountant act on different understandings of who decides (E-6, E-7). Mitigation: S-1.
- Opportunity: a 4th shop (value UNKNOWN). HYPOTHESIS: terms negotiated for this site could serve as a reference for later sites. Second-order, HYPOTHESIS: a disputed decision process may strain the partnership.

## 7. Scenario Analysis

You gave no figures, so there are no best/base/worst values in your units, and none are invented. In words, the worst case for O-2 is K-1: the shop underperforms and the guarantee is enforced (INFERENCE; the extent of exposure is UNKNOWN, E-9). For O-1 the worst case is that the site and the 4th shop are lost (cost UNKNOWN). To run `ev` I need states common to every option, with a payoff for each: cash today, monthly expenses, total opening cost, the shop's expected monthly result in a low, middle and high demand state, the rent and any guarantee cap. Probabilities, if used, must be yours.

## 8. Recommendation and Rationale

RECOMMENDATION (for whoever decides): do not pick among O-2 to O-6 yet. Take S-1 to S-5 and then state which requirement gives way (R1, R2, R3 or R4), or defer (O-1).

- Why: no option is known to satisfy every requirement, and the facts that would fill the gate table (E-8, E-9, E-10, E-12) can be fetched.
- Strongest case against: S-5 falls 9 days into the 60 if counted from 2026-12-08 (E-13), and the site may not wait (UNKNOWN). Also, the lawyer or accountant may not meet the proposed dates.
- What would change my mind: a lawyer's written answer on E-9 and a cash worksheet already in hand, in which case go straight to the gates; or a landlord deadline earlier than S-5.
- Conditions under which this is wrong: R2 is a hard deadline and the site goes before S-5.
- The decision stays with whoever you and your partner establish it to be (S-1).

Professional input needed. A licensed lawyer: what exactly the guarantee covers (rent only or the whole term, renewals, damages); whether there is a cap or end date; whether the landlord can reach the house or other personal assets, and how the house's ownership changes that; whether the partner must sign or consent; whether a break clause or assignment right exists. An accountant: which cash and expenses count toward the 6-month floor; the total opening cost; whether the lease commitment or guarantee falls under your "no loan" rule; tax effects. I give structure here, not legal, tax or investment advice.

## 9. Action Plan

All owners and dates are PROPOSAL (owner to confirm), counted from 2026-12-08; whether the people named can meet them is UNKNOWN.

| id | action | owner | deadline | depends on | done when |
|---|---|---|---|---|---|
| S-1 | Settle in writing who decides and who must sign; tell the accountant the outcome | asker with partner | 2026-12-10 | none | written statement exists |
| S-2 | Get from the landlord the draft lease, guarantee text, opening-cost quote and fit-out/permit timetable | asker | 2026-12-11 | none | documents in hand (tests E-4, E-12) |
| S-3 | Lawyer reads S-2 documents on the questions in section 8 | licensed lawyer chosen by asker | 2026-12-15 | S-2 | written answer on E-9 |
| S-4 | Cash worksheet with the accountant: cash today, monthly expenses, S-2 opening cost, cash after opening against the 6-month floor, no loan | asker with accountant | 2026-12-15 | S-2 | worksheet shows pass or fail on R1 |
| S-5 | State which requirement gives way, or defer (O-1), and record who decided | whoever S-1 establishes | 2026-12-17 | S-1, S-3, S-4 | decision and reason recorded |

First step this week: S-1 and S-2 start in parallel.

## 10. Review Triggers

All rules below are PROPOSAL (owner to confirm); thresholds beyond these: owner to set.
- Escalate: S-1 not settled in writing by 2026-12-10: sign nothing until who may decide and sign is written down.
- No-go: the S-3 answer says the guarantee, in the wording the landlord will accept, can reach the house (R4 fails on those terms).
- No-go: S-4 shows cash after opening below 6 months of expenses, or a loan needed (R1 fails).
- Go: the S-2 documents confirm the 5-year lease with guarantee (R3), the S-2 timetable fits 60 days (R2), S-3 finds no path to the house (R4) and S-4 keeps the cash floor with no loan (R1).
- Deadline: S-5 not done by 2026-12-17: re-check how much of the 60 days remains before any further step.

Leading indicators: S-3 answer received; S-4 worksheet completed; days of the 60 remaining. Lagging: the shop opens by 2027-02-06 (E-13); cash against the floor after opening. Baselines: cash today and monthly expenses (UNKNOWN until S-4). Checkpoints: 2026-12-10, 2026-12-15, 2026-12-17. Continue = the go rule holds; change = S-5 picks a requirement to relax and the plan is rebuilt; stop = either no-go rule fires.

**Open items**
- Q1: Who decides, and what do you and your partner agree on? Who is the partner (business partner, spouse, other)?
- Q2: Do you have the lease and guarantee text, does the landlord have a date after which the site is gone, and do the 60 days start on 2026-12-08 (default ASSUMPTION, E-13)?
- Q3: Cash today, monthly expenses (business only or also personal), and total cost to open?
- Q4: Does "any risk" in R4 mean zero path to the house, or no realistic path?
- Q5: What does "affordable" in R3 mean in figures, and were other sites or formats looked at?
- Q6: Does a lease with a guarantee count as the "loan" R1 rules out?
- Q7: What is the 4th shop meant to achieve, and how will you measure success?

Send me the figures (Q3) and the lawyer's answer and I can run the payoff comparison with your numbers.
