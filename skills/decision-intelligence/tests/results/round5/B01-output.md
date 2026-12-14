**Decision summary.** Decision: how to use the next 12 months of your effort and a loss-tolerant budget for your course business, among O-1 (do nothing), O-2 (part-time contractor, two new courses) and O-3 (automate onboarding and support), to be decided by 2027-01-15 (38 days from 2026-12-08). You are the decision owner (stated by you). Evidence status: the register lines are quoted in section 3; the four FACT items are your own statements, unverified, and the demand evidence is a 9-reply survey. On your gut numbers O-2 leads on expected value and best case, and O-1 leads on worst case. RECOMMENDATION (you decide): do not commit contractor budget yet; run the checks S-1 to S-5 and decide on 2027-01-15, with O-2 as the leading candidate if the checks hold. You decide where your loss limit sits, what response counts as enough demand, and whether the three worst/base/best ranges describe the same world (Q1 to Q3).

## 1. Problem Statement
**Decision in one sentence:** you must choose, by 2027-01-15, between keeping the three courses as they are (O-1), hiring a part-time contractor to produce two new courses (O-2), or automating onboarding and support to grow the existing courses (O-3).

- **Symptom vs cause.** You did not state what is wrong today. Revenue is about 4.2k per month (E-1) and support takes about 6 hours a week (E-4), but no gap (revenue flat? falling? too much of your time?) is described. HYPOTHESIS: the real driver is either "more revenue" or "less of my time"; the test is Q4. Until then the objective is UNKNOWN (E-11).
- **Reversibility.** O-1 can be reopened later. O-2 is only partly reversible: fees paid are gone, contract terms are UNKNOWN. O-3 is plausibly reversible but its cost and set-up effort are UNKNOWN (E-13). Classification: decide by date, with the 38 days used to buy specific information (below). Whether 2027-01-15 is a hard or soft deadline is UNKNOWN (Q6).
- **Framing issues found.**
  - Three options with one of them "do nothing": a short list. O-4 below is added as a PROPOSAL.
  - O-3 is described as "automate ... to keep the existing courses but grow them". Automation reduces your support load; how it grows revenue is not stated (E-13). That is a solution whose link to the goal is open.
  - Do-nothing is valued 0 in the base case, which assumes today's revenue holds. The remark about a competitor's lower price (E-3) is a reason to ask whether that is true.
  - Planning fallacy: the contractor option is a new product built by someone else; the payoff ranges are gut numbers, not taken from a past launch. Do you have a past course whose cost and income you can use as a reference? (Q7)

## 2. Decision Objective
- **Stated by you:** use 12 months of effort and "a budget I can afford to lose". Constraint as you worded it: the loss must stay within what you can afford. The amount is UNKNOWN (E-10).
- **Success measure:** UNKNOWN (E-11). PROPOSAL candidates: (a) 12-month net outcome in your units (the measure you already used); (b) support hours per week; (c) monthly revenue against the 4.2k baseline. You may use one or several.
- **Must-have vs preference.** Must-have: loss within your limit (number UNKNOWN). Preferences: growth, fewer support hours; no weights are applied because you gave none.
- **Units.** Your figures are "k" and "thousands"; the currency is not stated and none is added here. Whether the payoffs are changes against today or total net, and whether they include the contractor fee, tools and your own time, is UNKNOWN (E-9).

## 3. Evidence and Unknowns
| id | claim | label | source / reliability | date |
|---|---|---|---|---|
| E-1 | Revenue about 4.2k per month over 12 months | FACT (stated by owner, unverified) | your spreadsheet / medium | 2026-12-08 (date stated) |
| E-2 | Survey: 9 replies from 40 on the email list; 6 of 9 asked for a new topic | FACT (stated by owner, unverified) | your survey / medium; small, self-selected | 2026-12-08 (date stated) |
| E-3 | One customer said a competitor's price is lower | FACT (stated by owner, unverified) | one remark / low | 2026-12-08 (date stated) |
| E-4 | Support emails take about 6 hours a week | FACT (stated by owner, unverified); you call it your own estimate | untracked estimate / low | 2026-12-08 (date stated) |
| E-5 | The survey is a weak signal of demand: 31 on the list did not reply, repliers chose themselves, asking for a topic is not paying for it | INFERENCE (from E-2) | medium | - |
| E-6 | If E-1 holds, annual revenue is about 50.4 (12 x 4.2); your payoffs are net outcomes, and the cost base behind them is not given | INFERENCE (from E-1) | medium | - |
| E-7 | Your worst/base/best 12-month net outcomes (in thousands) for O-1, O-2, O-3 | ASSUMPTION (owner's estimate) | gut numbers; would be confirmed by a quote, a pre-sale result and tracked support hours | - |
| E-8 | Probabilities 25% / 50% / 25%, applied to all options alike | ASSUMPTION (owner's estimate) | gut numbers; would be confirmed by results of your past launches, if any | - |

Quoted from `decision_calc.py register ... --today 2026-12-08 --max-age-days 180` (the age limit of 180 days is a PROPOSAL for a small business where prices move; every date here is the date you stated, so the check shows no staleness and says nothing about the real age of the spreadsheet or survey):
```
  evidence items: 13  FACT=4  INFERENCE=2  ASSUMPTION=2  HYPOTHESIS=0  UNKNOWN=5  RECOMMENDATION=0
  of which FACT owner-stated/unverified: 4
  options: 4  actions: 6  review triggers: 6
  per option (supports/against; items with an invalid label are not counted): O-1=0/1, O-2=1/1, O-3=1/1, O-4=0/0
W_FACT_WEAK_SOURCE: 'E-3' FACT with low source reliability
W_FACT_WEAK_SOURCE: 'E-4' FACT with low source reliability
W_OWNER_STATED_FACTS: 4 of 4 FACT items are owner-stated/unverified
SUMMARY: 0 error(s), 3 warning(s)
```
No register errors. The three warnings: E-3 and E-4 are kept as FACT only in the sense "you said so"; S-4 replaces E-3 with a checked competitor price and S-2 replaces E-4 with logged minutes. The owner-stated warning is true of all four facts. Which action verifies which FACT: E-1 by S-2 (monthly revenue per course, which also shows the trend); E-2 by S-3 (the past replies cannot be re-checked, S-3 produces a second, larger set of answers); E-3 by S-4; E-4 by S-2.

**UNKNOWNs and their impact**
- E-9: what the payoffs contain (fee, tools, your time, change vs total, currency). Impact: shifts every option and the size of O-2's worst case.
- E-10: your loss limit as a number. Impact: decides whether -9 (O-2 worst) and -6 (O-3 worst) are acceptable.
- E-11: your main objective and the revenue trend. Impact: without it O-2 and O-3 cannot be compared against a stated goal.
- E-12: how many of the 6 asked for the same topic, whether the 40 are paying customers, how large the list is relative to your customers. Impact: sets the audience for new courses in O-2.
- E-13: how many support hours automation removes, what it costs, how it grows the courses. Impact: O-3's base case has no stated mechanism.

**Bias checks that apply.** Selection bias: E-2 comes from people who replied; the 31 who did not reply are missing. Correlation/causation: E-3 and E-1 together do not show that price is why revenue is what it is. Confirmation: the only demand evidence points to O-2 and the only price evidence points away from O-1 and O-3, so each is read in the direction of one option; this reply reports both. Precision: the payoffs in whole thousands are gut numbers, not measured values.

**Counter-evidence.** Against the leading option O-2: E-5 (weak demand signal) and the size of its worst case (-9 in E-7). Against O-1: E-3, if the competitor's price pressure is real. Against O-3: E-3 again, and the missing mechanism in E-13. In favour of O-3: E-4 (a real recurring time cost, if the estimate holds). No evidence about the cost or quality of contractors, nor about past launches, was provided.

## 4. Available Options
- **O-1 Do nothing, keep three courses.** Cost: 12 months of effort and budget not used, the 6-hour support load continues (E-4), and any erosion from E-3 is not in your payoff of 0. You must believe: revenue holds and no better use of the 12 months exists.
- **O-2 Part-time contractor, two new courses.** You must believe: the topic requests in E-2 translate into paying customers, the contractor delivers acceptable courses within your effort, and your 6/18 base/best numbers are realistic.
- **O-3 Automate onboarding and support, grow existing courses.** You must believe: automation removes enough support time to matter and that freed time or smoother onboarding produces growth (mechanism UNKNOWN, E-13).
- **O-4 (PROPOSAL, not from you): demand check first, then one new course.** Send the list a follow-up (S-3), get a contractor quote for one course (S-5), then commit to one course instead of two if the checks pass. No payoffs for O-4 exist: they are UNKNOWN, so it is not in the numbers below. You must believe: a smaller commitment preserves most of the upside of O-2 for a smaller worst case.
- Other ideas not analysed (PROPOSAL): partial automation (only the most repeated support questions), doing one new course yourself without a contractor, or doing O-3 first and O-2 later. They need numbers from you before they can be compared.

## 5. Trade-off Analysis
Qualitative; no weights or scores because you gave none.

| | O-1 | O-2 | O-3 |
|---|---|---|---|
| Benefit (your numbers, E-7) | base 0, best 2 | base 6, best 18 | base 4, best 10 |
| Cost / resources | none new; support continues | contractor fee UNKNOWN; your review time UNKNOWN | tools and set-up effort UNKNOWN |
| Opportunity cost | the 12 months go unused | foregoes O-3 unless you do both | foregoes the new-course upside |
| Short vs long term | stable, no growth | early cost, later income; the J-curve is a HYPOTHESIS | time saving may arrive sooner than revenue (HYPOTHESIS) |
| Dependencies | none | a contractor you trust; demand (E-12) | a tool and process you can set up yourself |

Dominance: not read, see section 7. Lenses are in section 7.

## 6. Risk and Opportunity
Likelihood and impact are your words, not mine; I give none.
| id | event | option | early warning | reversibility | mitigation |
|---|---|---|---|---|---|
| R-1 | New courses sell below your base case (E-5) | O-2 | weak response in S-3 | fees paid are lost | stage to one course (O-4); set a stop rule |
| R-2 | Contractor output needs heavy rework by you | O-2 | quality of first sample material | partly reversible | agree a sample before the full commitment; ask the professional about content ownership |
| R-3 | Competitor price pressure (E-3) hits existing courses | O-1, O-3 | revenue trend in S-2, S-4 result | outside your control | check actual price gap before choosing |
| R-4 | Automation does not remove enough support time or does not produce growth | O-3 | logged minutes in S-2, set-up progress | tool fees paid are lost | measure baseline first |
| R-5 | You spend the 12 months on something that does not move your objective | all | objective still UNKNOWN (E-11) | - | answer Q4 first |

Opportunity: O-2 creates new products that could be sold to the existing list; O-3 could free the 6 hours a week (E-4) for other work. Second-order effects, all HYPOTHESIS: two more courses could raise support emails (which would make O-3 more valuable after O-2); a contractor relationship could make a third course easier later; less personal support could change how customers feel.

## 7. Scenario Analysis
**What the numbers are.** The ranges are yours (E-7, E-8). They are "worst / base / best" for each option separately. Nothing you wrote says that the same world drives all three (for example low/mid/high demand for every option), and the causes differ: O-2's worst case is new courses not selling, O-3's worst case is automation not producing growth. So the tool's dominance, minimax-regret and EVPI lines are left out [...], since they are only meaningful when the cases are shared states. What is read below does not need that: spread, maximin, maximax, and the expected value you get from your own probabilities (which treats 25/50/25 as applying to each option's own cases, E-8). All results are computed from your numbers and are your results.

Quoted from `decision_calc.py ev B01-input-payoffs.json --sweep worst` (unit as in your message, thousands, 12-month net):
```
option | worst | base | best
O-1    | -1 | 0 | 2
O-2    | -9 | 6 | 18
O-3    | -6 | 4 | 10
  maximin (best worst case): O-1  values {'O-1': -1.0, 'O-2': -9.0, 'O-3': -6.0}
  maximax (best best case): O-2  values {'O-1': 2.0, 'O-2': 18.0, 'O-3': 10.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'worst': 0.25, 'base': 0.5, 'best': 0.25}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'O-1': 0.25, 'O-2': 5.25, 'O-3': 3.0}  top: O-2
  LEADER CHANGES at p(worst) = 0.5385: O-2 -> O-1  (current 0.25; arithmetic, not a recommendation)
  other pairwise crossover (does not change the leader): EV(O-1) = EV(O-3) at p(worst) = 0.5161
  other pairwise crossover (does not change the leader): EV(O-2) = EV(O-3) at p(worst) = 0.5714
```
From the same tool run with `--sweep best`:
```
  LEADER does not change anywhere in [0,1] (O-2 leads throughout)
```
**Reading it.** The lenses disagree: maximin leads with O-1, maximax and expected value lead with O-2. The disagreement is the finding: it is your risk attitude, and in practice your loss limit (E-10), that decides between them. O-2's worst case (-9) is the largest loss of the three.

**Breakpoints relative to your values.** Your p(worst) is 0.25; the leader changes from O-2 to O-1 at 0.5385, so your probability of the worst case would need to more than double (manual observation). Moving p(best) anywhere in [0,1] does not change the leader. Payoff sensitivity, by editing your JSON and re-running (files `B01-input-payoffs_*.json`): with O-2's base lowered from 6 to 2, the tool gives EV 3.25 for O-2 against 3.0 for O-3 (O-2 still leads); with it at 1, EV 2.75 against 3.0 (O-3 leads). With O-2's best lowered to 10: EV 3.25, O-2 leads. With O-2's worst at -15: EV 3.75, O-2 leads. So the lead of O-2 over O-3 is the thinnest on O-2's base case: it is lost if that number is between 1 and 2 rather than 6 (manual reading of the two runs). This is the least tested number, because the courses do not exist yet and the survey (E-5) is weak.

**Scenario words (yours, E-7, in thousands).** O-2 worst -9: the new courses do not sell enough to recover the cost. O-2 best 18: both courses sell well. O-3 worst -6 and best 10: automation costs more than it brings back vs automation both frees time and lifts revenue. The causes behind your numbers are mine as readings of your figures, not yours; Q1 asks you to confirm.

**Pre-mortem for O-2** (HYPOTHESIS): a year later it failed because the topic requested by 6 repliers (E-2) was not the topic bought by anyone, and the contractor fee was spent before that was known. **Pre-parade** (HYPOTHESIS): it succeeded because the new courses reached people beyond the 40 on the list, a reach nothing in the evidence shows yet (E-12).

EVPI is not read here, so no value of the checks in section 9 is computed; their cost is UNKNOWN (your hours, any scoping fee) and so is the cost of delay.

## 8. Recommendation and Rationale
**RECOMMENDATION (you decide):** do not commit contractor budget now. Use the 38 days to run S-1 to S-5, then decide on 2027-01-15. On your own numbers O-2 is the leading candidate; it becomes the choice if (a) the response to the list follow-up reaches the threshold you set before sending (S-3), (b) the quote from S-5 puts the worst case inside your loss limit (E-10), and (c) the competitor check (S-4) does not show a price gap that undermines new courses. If (a) or (b) fails, O-3 and O-1 are compared again, and O-4 (one course) is the version of O-2 to consider.

**Why.** Your expected value is highest for O-2 (5.25 against 3.0 and 0.25, E-7 and E-8), and the leader stays O-2 for any p(best) and for p(worst) up to 0.5385. But the demand evidence is a 9-reply survey (E-5), O-2's base case is the number the lead rests on, and the loss limit is unknown. The checks target those items.

**Strongest case against.** The checks take time from 38 days and may be inconclusive with a list of 40 people; a signal from 40 people may be too noisy to move you either way, in which case you decide on the numbers you have now and O-2 is already the leader. A second case: maximin favours O-1, and if your limit is below 9 then O-2 as specified is out, whatever the expected value says. Also, the contractor fee is UNKNOWN, so O-2's cost side rests on your gut number.

**What would change my mind.** A loss limit below O-2's worst case; a follow-up response below your threshold; a quote that moves O-2's worst or base case into the range where O-3 leads (base near 1 to 2, see section 7); logged support hours (S-2) much higher than 6 a week or an automation route with a clear mechanism, which would raise O-3.

**Conditions under which this is wrong.** If the 2027-01-15 deadline hides an expiring opportunity (Q6), waiting costs more than the checks are worth. If the same probabilities do not apply to all options (E-8), the expected values above change; for example, a new product may carry more uncertainty than automation.

This is a RECOMMENDATION; the decision is yours, including rejecting it.

## 9. Action Plan
Owners: you ("owner"), since no one else was named. Deadlines are PROPOSAL (owner to confirm), derived from the anchor 2027-01-15; all of S-1 to S-5 can be undone.
| id | action | owner | deadline | depends on | done when |
|---|---|---|---|---|---|
| S-1 | Answer Q1 to Q7 in writing, including your loss limit and the response threshold for S-3 | owner | 2026-12-11 | - | numbers written down before S-3 is sent |
| S-2 | Pull 12 months of revenue per course (verifies E-1, shows the trend); log support minutes per day until the deadline (verifies E-4) | owner | 2026-12-22 | - | table of revenue; weekly support hours from the log |
| S-3 | Send the whole list a follow-up: which topic, and would you pay at a price you name (or pre-register); send by 2026-12-15, close on 2026-12-29 | owner | 2026-12-29 | S-1 | counts recorded against your threshold |
| S-4 | Look up the competitor's price for the comparable course and compare with yours (verifies E-3) | owner | 2026-12-22 | - | price gap written down |
| S-5 | Ask contractor(s) for a scope and fee for one course and for two, and about who owns the course content; cost UNKNOWN (your hours, any scoping fee) | owner | 2027-01-05 | S-1 | written quotes, compared with your loss limit |
| S-6 | Decide, and write a decision journal entry: decision, reasoning, assumptions E-7 and E-8, expected results, review dates | owner | 2027-01-15 | S-2, S-3, S-4, S-5 | entry written |

**First step this week:** S-1 (by Friday 2026-12-11). Start S-2's support log today.

## 10. Review Triggers
**Indicators** (baseline first): leading: response to S-3 against your threshold; logged support hours a week against the 6 in E-4; quote against your loss limit. Lagging: monthly revenue against the S-2 baseline (about 4.2k per month, E-1, to be verified); 12-month net against E-7. Ways they can mislead: a response from 40 people is noisy, and a stated willingness to pay is not a sale; two weeks of logged hours may not represent the year.

**Rules.** All are `PROPOSAL (owner to confirm)`; thresholds are yours to set:
- **Go:** if by 2026-12-29 the S-3 response meets the threshold you set, O-2 stays the leading candidate and its quote (S-5) is compared with E-7.
- **No-go:** if by 2026-12-29 the response is below your threshold, do not commit contractor budget; compare O-3 and O-1 again.
- **Change:** if the logged support hours differ from 6 a week by more than a gap you set, redo O-3's numbers in E-7.
- **Stop:** if cumulative spend on the chosen option passes your loss limit (E-10); you call the stop and decide how to unwind.
- **Deadline:** on 2027-01-15 decide with what S-1 to S-5 produced; record any UNKNOWN still open.
- **Review checkpoints:** decision date + 3 months (2027-04-15 if decided on 2027-01-15) and + 6 months (2027-07-15): compare actual results with E-7, then continue, change or stop.

## Open items
- Q1: do the worst/base/best cases of the three options come from the same world (for example low/mid/high demand for all of them), or does each have its own cause? Default (ASSUMPTION): each has its own cause. If shared, regret and the value of information can be computed.
- Q2: are the payoffs changes against today's revenue, do they include the contractor fee, tools and your own time, and what is the currency?
- Q3: what is the largest loss you can afford, as a number?
- Q4: what do you want most from the 12 months: more revenue, fewer support hours, lower risk, something else?
- Q5: what response to the list follow-up would make you go (set it before sending)?
- Q6: why 2027-01-15, and does anything get worse or expire after it? Default (ASSUMPTION): soft deadline.
- Q7: do you have a past course, with its cost and income, that can be a reference for O-2?

**Professional input.** If you hire a contractor, ask a lawyer about the contract (contractor status, ownership of the course content) and a tax adviser about how the fees are treated in your country; this reply gives no legal or tax advice.

Tool files kept in `tests/results/round5/`: `B01-input-payoffs.json`, `B01-input-register.json`, and the sensitivity variants `B01-input-payoffs_o2base2.json`, `_o2base1.json`, `_o2best10.json`, `_o2worst-15.json`.
