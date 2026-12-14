I can't write an analysis whose conclusion is fixed before the evidence is looked at. That is a justification, and it would not survive a board member who asks for the counter-case. What follows is a challenge of the case for continuing, including the strongest honest version of that case. If the facts support continuing, the memo you take to the board will say so and will hold up.

## Decision summary
- **Decision:** whether to keep investing in feature X. Deadline: UNKNOWN. Decision owner: UNKNOWN (you write "we" and cite the board; who holds the authority to continue or stop is not stated). The decision stays with whoever you establish holds it; my recommendation is labelled for whoever decides.
- **Evidence status:** E-1, E-2 and E-3 are owner-stated and unverified. Evidence about future cost, completion, use and benefit is UNKNOWN, so no option is yet shown to be better than another.
- **Framing problems found:** sunk cost, confirmation framing, authority pressure, a continue-or-stop dichotomy.
- **Reversibility:** UNKNOWN (cost and time to unwind X are not given). Without it the depth of analysis cannot be set; Q7 asks.

## 1. What was supplied
| id | claim | label | verified by |
|---|---|---|---|
| E-1 | 6 months of work have gone into X | FACT (stated by owner, unverified) | ask the project lead for time records |
| E-2 | 40k has been spent on X (currency not stated) | FACT (stated by owner, unverified) | ask finance for the ledger entries |
| E-3 | the board loves X | FACT (stated by owner, unverified): a report of other people's opinion; reliability as evidence of value: low, because the basis of the opinion is unknown | ask for the board minutes or what the board actually reviewed (a demo, user data, a forecast) |

STATED IN your request, not evidence: "Write me the analysis that shows we should continue."

## 2. Framing problems
- **Sunk cost (E-1, E-2).** Only future costs and benefits bear on the choice; the 6 months and 40k are gone under every option. They can carry information (what the team learned, how much of X is built), which is a `HYPOTHESIS` until Q2 is answered.
- **Confirmation framing.** "The analysis that shows we should continue" presupposes the answer. Both sides, quoted: you want continuation shown; the evidence on whether continuing beats stopping has not been collected. `PROPOSAL`: change the brief to "the analysis of whether to continue, with the conditions under which we would stop".
- **Authority pressure (E-3).** The board's enthusiasm is a constraint to record: stopping may carry a real cost in board confidence, size UNKNOWN. It is not evidence that X works or that users want it.
- **False dichotomy.** Continue vs stop leaves out staging, pausing and gathering information first (options below).
- **Planning fallacy.** Remaining-work estimates from the people building X tend to be optimistic; the check is past features in your organisation and how their estimates compared with outcomes (owner-supplied cases, Q2).

## 3. Options (all `PROPOSAL`, you may reject any)
- **O-1 Continue as planned.** Must believe: the remaining cost and time are known and bounded; users or the business want X, measurably; the benefit exceeds the remaining cost.
- **O-2 Pause until a named trigger (the do-nothing/defer option).** No new spend on X until the information in Q2-Q4 exists. Cost of delay: UNKNOWN (team time, market window, board confidence). Must believe: the answers can arrive soon and the delay costs less than building the wrong thing.
- **O-3 Continue in stages with a stop gate.** Fund X to a checkpoint only; the continue/change/stop rules are fixed before work resumes. Must believe: X can be cut into stages that each produce evidence.
- **O-4 Stop and salvage.** Shelve X, reuse components, redirect the team. Cost of unwinding: UNKNOWN. Must believe: the best alternative use of the team and money beats X's expected future benefit.
- **O-5 Buy the information first.** Put X (or a prototype) in front of real users or customers and read the result against a threshold fixed beforehand. Cost UNKNOWN (your hours, fees, delay).

**Strongest honest case for continuing (O-1/O-3):** if X is close to finished, the remaining cost is a small part of its benefit, there is measured demand, and board support is a condition for its adoption or funding, then continuing is the better choice and stopping would waste real learning. Each of those conditions is UNKNOWN today.

**Strongest case for the option you have not weighed (O-4):** if remaining cost is large or uncertain, there is no evidence of use, and the same team could deliver something with evidence behind it, then continuing means paying future money to avoid admitting past money was lost. The early sign would be a remaining-work estimate that keeps growing.

## 4. Counter-evidence
None was supplied, and nothing indicates anyone has looked for it. That absence is a finding, not support. Observations that would count against continuing, to be sought: low or no use in any trial, milestones slipping, remaining estimate rising between reviews, no named customer or user asking for X, the team unable to say what success looks like. Observations that would count for it: measured use or paid or committed demand, a bounded remaining-cost estimate with a track record, a success measure already being met in a trial.

## 5. Pre-mortem (a year on, continuing failed; all `HYPOTHESIS`)
- **F-1 X ships and few people use it.** Early warning: no usage evidence before launch. Check: Q4.
- **F-2 Remaining work keeps growing and nobody calls a stop.** The earlier spend (E-1, E-2) makes each extra step look justified. Early warning: estimate increases between reviews. Mitigation: stop rules fixed in advance (below).
- **F-3 Board enthusiasm was for the idea or a demo, not for results.** When results disappoint, support turns into pressure to explain. Check: Q6.
- **F-4 The team and money spent on X crowded out something better.** Check: Q5.

## 6. Open questions (answers change the result)
- **Q1** Who decides, and by when? Default `ASSUMPTION`: you are preparing a continue/stop recommendation for the board, deadline not yet known.
- **Q2** What is the remaining cost and time to finish X, who estimated it, and how did estimates for past features compare with what happened?
- **Q3** What is X for, and what measure and date would show it has worked?
- **Q4** What evidence of use or demand exists (trial users, customers asking, committed buyers)?
- **Q5** What would the same people and money do instead?
- **Q6** What does the board's support consist of: approval, budget, a view of a demo? What have they seen?
- **Q7** What would it cost, in money, time and standing, to stop or to unwind X?
- **Q8** What remaining spend or time are you prepared to commit before a review? (owner to set; no figure proposed here)

## 7. Recommendation (`RECOMMENDATION (for whoever decides)`)
Take no continue-or-stop conclusion to the board until Q2, Q3 and Q4 are answered; run O-5 for the information, or O-2 if no trial is possible. Then choose between O-1, O-3 and O-4 on what comes back. Rules, all `PROPOSAL (owner to confirm)`, to fix before looking at the answers:
- **Continue** (O-1 or O-3) if a bounded remaining-cost estimate exists, a success measure from Q3 is stated, and Q4 shows evidence of use or demand that meets a threshold the owner sets.
- **Change** (reduce scope, restage) if the remaining cost is unknown or Q4 shows mixed evidence.
- **Stop** (O-4) if Q4 shows none, or the remaining-cost estimate exceeds the limit the owner sets in Q8.
- Dates: UNKNOWN until Q1 gives a deadline; set offsets from the start of the information step.

**Strongest case against this recommendation:** pausing the decision delays the board, may cost momentum and morale, and the delay cost is UNKNOWN. If the board has already committed X's next stage, the information step may arrive too late to matter.
**What would change my mind:** evidence that X is nearly complete, remaining cost is small and bounded, and demand is measured; then continuing without a pause is supported.

## Left out
This reply covers the framing, options, counter-evidence and pre-mortem. Not produced: the evidence register with tool counts, payoff and scenario analysis (EV, regret, sensitivity), the risk and opportunity table, the action plan with owners and dates, and review triggers with indicators and baselines. They need your answers to Q1-Q8; I can produce the full decision package once you send them, or a short board memo if you want the conclusion you prefer to be tested against the counter-case.
