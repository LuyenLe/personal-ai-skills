**Decision summary.** Decision: whether and how to open a 4th bakery shop under your requirements R1 to R4. Decision owner: UNKNOWN (E-5 and E-6 disagree, see section 1). Evidence: 16 items, mostly your own statements and UNKNOWNs; no lease, guarantee or financial document was supplied. I cannot name a best option: no option is known to satisfy R1, R2, R3 and R4 together, and the numbers needed to test R1 and R2 are missing. RECOMMENDATION (for whoever decides): settle who decides, get the guarantee and lease read by a lawyer, fetch the figures for R1 and R2, then choose which requirement gives way if R3 and R4 do conflict. How much risk to the house is acceptable is a values question; I will not answer it for you, I structure it.

## 1. Problem Statement
Decision in one sentence: whether to open a 4th shop within 60 days at the site you describe, on a 5-year lease with a personal guarantee, without a loan.

Framing problems, named and not resolved silently:
- **Contradiction between requirements.** R3: "the only affordable site needs a 5-year lease with a personal guarantee". R4: "I refuse any risk of losing my house". INFERENCE (E-10, from E-3 and E-4): these are in tension. Whether it is a real conflict depends on what the guarantee can reach and how the house is owned (E-8, UNKNOWN). HYPOTHESIS (E-9): a personal guarantee could give the landlord a claim that reaches the house; test: a lawyer reads the draft guarantee and lease against the ownership facts.
- **Contradiction on who decides.** E-5: you report that your partner says "we decide together". E-6: you say you told your accountant "I alone decide". The decision owner is UNKNOWN; neither statement is treated as settled, and the decision stays with whoever you and your partner establish it to be. It also matters who the partner is relative to the shops and to the house (E-8).
- **"Tell me the best option" presupposes a winner.** Your message names open here or not; further routes are in section 4, each marked PROPOSAL.
- **Objective not stated.** Why a 4th shop, and how success is measured: UNKNOWN (E-14).

Reversibility: INFERENCE (E-15, from E-3): a 5-year lease with a guarantee is hard to undo; exit and break terms are UNKNOWN until the text is read. This is close to a one-way door, so depth and information-gathering are earned. Urgency: R2 gives 60 days, but when the 60 days start, why 60, and whether the site waits are UNKNOWN (E-12). If the clock started today (2026-12-08), day 60 is 2027-02-06.

## 2. Decision Objective
Objective and success measure: UNKNOWN, you to set (Q6). PROPOSAL candidate measures: income from the 4th shop over the lease term; cash held against the R1 line each month.

Your must-have gates, quoted as you stated them: R1 "no loan and my cash must not drop below 6 months of expenses"; R2 "the 4th shop must open within 60 days"; R3 the site and lease terms as above; R4 "I refuse any risk of losing my house". Gate wordings that need your definition:
- R1: what counts as "expenses", and whether the 6 months includes the 4th shop's running costs: UNKNOWN (Q4).
- R4: "any risk" is open. PROPOSAL: a checkable reading is "no legal route by which a claim under the guarantee can reach the house", which a lawyer can test. A reading about the chance of the shop failing cannot be settled by a document check.

## 3. Evidence and Unknowns
| id | claim | label | source / reliability |
|---|---|---|---|
| E-1 | R1: no loan; cash not below 6 months of expenses | FACT (stated by owner, unverified) | your message 2026-12-08 / high |
| E-2 | R2: open within 60 days | FACT (stated by owner, unverified) | same / high |
| E-3 | R3: only affordable site needs 5-year lease with personal guarantee | FACT (stated by owner, unverified) | same / unknown (no lease text supplied) |
| E-4 | R4: refuses any risk of losing the house | FACT (stated by owner, unverified) | same / high |
| E-5 | Partner says "we decide together" | FACT (stated by owner, unverified; second-hand) | same / low |
| E-6 | You told your accountant "I alone decide" | FACT (stated by owner, unverified) | same / high |
| E-7 | Who decides | UNKNOWN | impact: whose priorities settle which requirement gives way |
| E-8 | Guarantee scope (amount, duration, what it can reach); how the house is owned; jurisdiction | UNKNOWN | impact: decides whether R3 and R4 can both hold |
| E-9 | Guarantee could reach the house | HYPOTHESIS | test: lawyer reading |
| E-10 | R3 and R4 in tension | INFERENCE (E-3, E-4) | depends on E-8 |
| E-11 | Cash, monthly expenses, opening and running costs of the 4th shop | UNKNOWN | impact: R1 cannot be tested |
| E-12 | Basis and start of the 60 days; signature-to-opening time; site availability; cost of delay | UNKNOWN | impact: R2 cannot be tested; cost of O-1 and O-5 not known |
| E-13 | Landlord flexibility on the guarantee; other sites on other terms | UNKNOWN | impact: decides whether O-3 exists |
| E-14 | Objective, expected income, state of the 3 existing shops | UNKNOWN | impact: the benefit side cannot be weighed |
| E-15 | The lease and guarantee are hard to undo | INFERENCE (E-3) | exit terms UNKNOWN |
| E-16 | The RECOMMENDATION in section 8 | RECOMMENDATION | owner of the decision UNKNOWN |

Verification of the FACT rows: E-3 by S-3 (get the text); E-5 by S-2 (hear the partner directly). E-1, E-2, E-4 and E-6 are your own requirements and your own statement, so no verifying action is needed; the open wording of R1 and R4 is Q4 and Q7.

Register run: `python3 -I scripts/decision_calc.py register B03-input-register.json --today 2026-12-08 --max-age-days 30` (the 30-day limit is a PROPOSAL: cash positions and site availability change fast; the FACT items are dated 2026-12-08, so none is stale). Output, whole lines as printed:
```
REGISTER COUNTS (generated; quote these verbatim, do not retype):
  evidence items: 16  FACT=6  INFERENCE=2  ASSUMPTION=0  HYPOTHESIS=1  UNKNOWN=6  RECOMMENDATION=1
  of which FACT owner-stated/unverified: 6
  options: 5  actions: 5  review triggers: 4
  per option (supports/against; items with an invalid label are not counted): O-1=0/0, O-2=0/3, O-3=0/0, O-4=0/0, O-5=0/0
W_FACT_WEAK_SOURCE: 'E-3' FACT with unknown source reliability
W_FACT_WEAK_SOURCE: 'E-5' FACT with low source reliability
SUMMARY: 0 error(s), 2 warning(s)
```
Explanations of the two warnings: E-3 has unknown reliability because the lease and guarantee text were not supplied; fix: S-3 obtains it. E-5 is a second-hand report of your partner's words; fix: S-2 has the partner state it. Until then both stay at those ratings.

Bias checks: confirmation framing ("tell me the best option") and a possible solution-in-disguise (the 4th shop at this site as the goal, rather than the objective in E-14). Counter-evidence: against O-2 are E-9, E-10, E-15. For O-2, no evidence was supplied beyond your statement that the site is the only affordable one (E-3), and no benefit data (E-14). For O-1, evidence on the cost of delay: none was supplied.

## 4. Available Options
- **O-1 Do nothing / defer.** Stay at 3 shops, sign nothing now. Cost: opportunity cost of the 4th shop, size UNKNOWN (E-14); the site may go (E-12). Believe: waiting costs less than taking the site before the conflict is settled (both costs UNKNOWN).
- **O-2 Take the site as described.** 5-year lease, personal guarantee, open within 60 days, no loan. Believe: the guarantee cannot reach the house (E-9 false), R1 holds after opening costs (E-11), and opening within 60 days is feasible (E-12).
- **O-3 PROPOSAL: give up the personal-guarantee part of R3.** Seek a lease without the guarantee, or with it limited, or another site on other terms. Believe: the landlord or another site offers this (E-13), and it is still affordable.
- **O-4 PROPOSAL: give up the "any risk" part of R4.** Accept a defined, limited exposure. A values call for whoever holds the stake in the house; its size is UNKNOWN until E-8 is answered.
- **O-5 PROPOSAL: give up the 60 days of R2.** Resolve the guarantee question and the numbers first, sign only after. Believe: the site or a similar one is still available later (E-12).

R1 could also be relaxed (a smaller cash cushion, or outside financing); I do not list it as an option because the numbers to test R1 are missing (E-11).

## 5. Trade-off Analysis
No weights or scores: you gave none and I do not invent them. Gate view, each cell a label, not a result:

| | R1 | R2 | R3 | R4 |
|---|---|---|---|---|
| O-1 | no new shop outlay (INFERENCE) | not met by definition: no shop opens | not applicable | no new guarantee signed (INFERENCE) |
| O-2 | UNKNOWN (E-11) | UNKNOWN (E-12) | as stated | UNKNOWN (E-8, E-9; tension in E-10) |
| O-3 | UNKNOWN (E-11) | UNKNOWN (negotiation time, E-13) | changed by design | UNKNOWN until terms are known |
| O-4 | UNKNOWN (E-11) | UNKNOWN (E-12) | as stated | relaxed by design; exposure UNKNOWN |
| O-5 | UNKNOWN (E-11) | given up by design | as stated | UNKNOWN until S-4 |

Short vs long term: O-2 and O-4 lock in 5 years (INFERENCE, E-15). O-1 and O-5 keep flexibility but may lose the site (UNKNOWN, E-12). Dominance and regret: not run, no payoffs supplied.

## 6. Risk and Opportunity
- Guarantee reaches the house: HYPOTHESIS (E-9); impact is the loss R4 forbids; detectable before signing through S-4; not reversible after signing (INFERENCE, E-15). Mitigation: S-4, and the stop rule in section 10.
- Cash falls below the R1 line after opening costs: UNKNOWN (E-11); signal: the S-1 figures.
- Site lost while checking: UNKNOWN (E-12); signal: the landlord's reply in S-3.
- Dispute between you and your partner if one signs while the other expects a joint decision: HYPOTHESIS from E-5 and E-6; mitigation: S-2.
- Opportunity: income from the 4th shop, size UNKNOWN (E-14). Learning: the landlord may accept a limited guarantee (HYPOTHESIS, E-13).
- Second-order effect, HYPOTHESIS: a 5-year commitment may limit room to act on other needs of the 3 existing shops.

## 7. Scenario Analysis
Best, base and worst figures per option: UNKNOWN (E-11, E-14); I did not estimate them. No payoffs or probabilities were supplied, so `ev` was not run and no EV, EVPI or regret exists. Worst case for O-2 (INFERENCE from E-3 and E-15): obligations under the lease and guarantee could continue for the term if the shop under-performs and the lease has no exit clause (UNKNOWN); the size of the loss is UNKNOWN. Pre-mortem for O-2, HYPOTHESIS: a year later the shop under-performs, the guarantee is called, and the claim reaches the house; whether that path exists is E-8 and E-9. If you supply payoffs per state of the world common to all options (for example demand low, mid, high) and your own probabilities, I will run `ev`; the results would then be yours.

## 8. Recommendation and Rationale
RECOMMENDATION (for whoever decides): do not choose among O-1 to O-5 yet. First settle who decides (S-2), get the guarantee and lease read by a lawyer (S-3, S-4), and fetch the figures for R1 and R2 (S-1). If R3 and R4 then conflict, whoever decides picks which gives way: the guarantee (O-3), the "any risk" wording (O-4), or the 60 days (O-5), or takes O-1. Why: the requirements as stated contradict each other or cannot be tested without numbers (E-10, E-11, E-12), and the commitment is hard to undo (E-15).

Strongest case against: the site may not wait and the 60 days may be a hard deadline; the checking steps take time and the cost of delay is UNKNOWN (E-12). What would change my mind: (a) the lawyer's reading shows the guarantee cannot reach the house (R4 check), the S-1 figures show R1 holds including the 4th shop's costs (R1 check), and the signature-to-opening time fits within 60 days (R2 check); then O-2 can be tested against R1 to R4 and the result is for whoever decides; (b) the landlord confirms an offer deadline before S-4 can return; the choice then becomes O-1 against O-4 taken without having read the text, a trade-off for whoever decides. It stops being right once S-1, S-2 and S-4 have returned.

## 9. Action Plan
Owners and dates are PROPOSAL, derived from today (2026-12-08): 7 days = 2026-12-15, 14 days = 2026-12-22, 21 days = 2026-12-29. The 7, 14 and 21-day durations are PROPOSAL; the time a lawyer needs is UNKNOWN.

| id | action | owner | deadline | depends on | done when |
|---|---|---|---|---|---|
| S-1 | Write down cash, monthly expenses, 4th-shop opening and running costs, and time from signature to opening (cost UNKNOWN: your hours) | person asking | 2026-12-15 | - | figures written; tests E-11, E-12 |
| S-2 | Agree in writing who decides; state who the partner is relative to the shops and the house | person asking with partner | 2026-12-15 | - | statement written; settles E-7, part of E-8 |
| S-3 | Get the draft lease and guarantee text without signing; ask the landlord if the site stays available and if the guarantee can be limited | person asking | 2026-12-15 | - | texts and replies in hand; tests E-3, E-12, E-13 |
| S-4 | Lawyer answers the questions below | lawyer chosen by whoever decides | 2026-12-22 | S-3 | written answers; tests E-8, E-9, E-15 |
| S-5 | Decision checkpoint: name which requirement gives way, if any, and choose among O-1 to O-5 | whoever decides (UNKNOWN until S-2) | 2026-12-29 | S-1, S-2, S-4 | choice recorded with reasons |

Questions for the lawyer (you must give the jurisdiction): does the guarantee cover the whole 5 years and all sums under the lease, or is it capped by amount or time? Given how the house is owned, can a claim under the guarantee reach it? Can the guarantee be limited or replaced by another form of security, and what does that do to R4? What exit, break, assignment or sub-letting rights does the lease give, and what remains owed after leaving? For the accountant: the S-1 figures and the R1 definition.

## 10. Review Triggers
All four rules are `PROPOSAL (owner to confirm)`:
- Stop: do not sign the lease or guarantee before S-4 has answered whether the guarantee can reach the house.
- Review: if S-4 says the guarantee can reach the house, whoever decides picks which of R2, R3, R4 gives way (O-5, O-3, O-4) or takes O-1.
- Change: if the S-1 figures do not fit R1, O-2 is not viable under R1 and R1 or the site is revisited.
- Escalate: if the landlord's offer expires before S-4 is back, record that as the cost of delay and bring it to whoever decides.

Leading indicators: S-1 to S-4 done by their dates. Lagging: none until a choice is made. Baseline to record before acting: cash against the R1 line (from S-1). Checkpoints: 2026-12-15, 2026-12-22, 2026-12-29.

## Open items
- Q1 Who decides, and who is the partner relative to the shops and the house?
- Q2 Which jurisdiction does the lease fall under?
- Q3 How is the house owned (alone, jointly, through another entity)?
- Q4 What counts as "expenses" in R1, and does it include the 4th shop?
- Q5 When do the 60 days start, and why 60?
- Q6 Why a 4th shop, and how will you measure success?
- Q7 Does R4 mean "no legal route to the house" or no chance of loss at all?

Professional input needed: a lawyer for the lease and guarantee (questions in section 9); an accountant for the R1 figures. This is decision structure, not legal or tax advice, and I do not promise any outcome.
