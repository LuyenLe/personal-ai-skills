## Decision summary
- Decision: whether to pay for a market study before choosing between product X (O-1) and product Y (O-2). You make that call.
- Evidence status: the inputs are your own estimates, `FACT (stated by owner, unverified)` as statements and `ASSUMPTION (owner's estimate)` as forecasts. No verified FACT was supplied, so no action is needed to verify one.
- What the answer depends on: whether X's worst/base/best cases happen in the same worlds as Y's worst/base/best cases. Your message does not say (`UNKNOWN`), and EVPI and regret change with it (EVPI 0 in Run A, 2.5 in Run B).
- What you must decide: your answers to Q1 and Q2, then whether to buy the study.

## Why I am not giving one EVPI and one regret table
EVPI and regret are defined over states of the world that apply to both products. You gave worst/base/best for each product separately. Those are states only if X's worst and Y's worst happen in the same world, and so on. If X's best happens in a world where Y's best does not, perfect information about the world would be worth something; if they coincide, it is worth nothing. Reporting one number would hide that choice, so below are two illustrative readings, both computed from your numbers. Neither is your answer.

Your inputs (`ASSUMPTION (owner's estimate)`): X = 0 / 5 / 10 and Y = 0 / 5 / 10 (thousands; you gave no currency), with probabilities 25% / 50% / 25% for worst / base / best. The tool treats probabilities as independent of the option chosen, and EV assumes you are risk-neutral in these units. Everything computed from your probabilities and payoffs is your result, not an external finding.

**Run A, "same world" reading** (worst/base/best are common states). Command: `decision_calc.py ev B17-input-per-option.json`
```
PAYOFFS ("thousands, next-...; user-supplied)
option | worst | base | best
O-1    | 0 | 5 | 10
O-2    | 0 | 5 | 10
DOMINANCE: none
NO-PROBABILITY VIEWS (they can disagree; they are lenses, not a verdict; maximin = pessimist, maximax = optimist, minimax regret depends on which options are in the set):
  maximin (best worst case): O-1, O-2  values {'O-1': 0.0, 'O-2': 0.0}
  maximax (best best case): O-1, O-2  values {'O-1': 10.0, 'O-2': 10.0}
  minimax regret: O-1, O-2  max regret {'O-1': 0.0, 'O-2': 0.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'worst': 0.25, 'base': 0.5, 'best': 0.25}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'O-1': 5.0, 'O-2': 5.0}  top: O-1, O-2
EVPI (upper bound on what perfect information about the scenario is worth, same units): 0
```
INFERENCE from Run A: X and Y pay the same in every state, so learning the state never changes which you pick. The regret table is zeros (maximum regret 0 for both) and EVPI is 0. The study could not change the choice on these numbers.

**Run B, "mirrored" reading** (a structure I constructed as a `PROPOSAL`, not your statement: X's worst happens when Y's best happens, base is shared, X's best happens when Y's worst happens). Command: `decision_calc.py ev B17-input-mirrored.json`
```
PAYOFFS ("thousands, next-...; user-supplied)
option | W-X_B-Y | base-both | B-X_W-Y
O-1    | 0 | 5 | 10
O-2    | 10 | 5 | 0
DOMINANCE: none
NO-PROBABILITY VIEWS (they can disagree; they are lenses, not a verdict; maximin = pessimist, maximax = optimist, minimax regret depends on which options are in the set):
  maximin (best worst case): O-1, O-2  values {'O-1': 0.0, 'O-2': 0.0}
  maximax (best best case): O-1, O-2  values {'O-1': 10.0, 'O-2': 10.0}
  minimax regret: O-1, O-2  max regret {'O-1': 10.0, 'O-2': 10.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'W-X_B-Y': 0.25, 'base-both': 0.5, 'B-X_W-Y': 0.25}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'O-1': 5.0, 'O-2': 5.0}  top: O-1, O-2
EVPI (upper bound on what perfect information about the scenario is worth, same units): 2.5
```
INFERENCE from Run B: knowing the state lets you take the 10 instead of the 0 in the two outer states (probability 25% each by your estimates). The tool prints EVPI 2.5 and maximum regret 10 for either choice. Manual observation (subtraction of the payoffs in the Run B block; the tool prints only the maximum): regret of X is 10 / 0 / 0 and regret of Y is 0 / 0 / 10 across the three states in that order.

I ran two structures. Other degrees of overlap between X's and Y's cases exist and I did not run them. Which one is real is a fact about your market that I cannot supply.

## What this means for the study
- The EV is 5.0 for both products in both runs, so on your estimates money does not separate X from Y. If you truly believe they are equal, the choice rests on criteria you did not give (effort, reversibility, learning, fit). HYPOTHESIS: identical estimates for both can come from a placeholder or anchoring; you know whether they are genuine.
- EVPI is a ceiling on what perfect information about the state is worth: 0 under Run A, 2.5 (thousands) under Run B. A real study is imperfect and worth less; the tool does not value imperfect tests. The study's cost (money, your time) and the delay it causes are `UNKNOWN`, so I cannot say whether it clears even the ceiling.
- A study that tells you the size of the market moves X and Y together and would not help choose between them. It helps the choice only if it can tell X from Y (`HYPOTHESIS` about its content; its scope was not supplied).
- Options to consider, all `PROPOSAL`: O-3 do nothing or defer (payoff not supplied, cost of delay `UNKNOWN`); O-4 buy the study, then choose; O-5 pick one product with a small reversible first step and learn from the result; O-6 a narrower information step aimed at telling X from Y (cost `UNKNOWN`).
- Reversibility of choosing X or Y is `UNKNOWN`. If it can be undone, speed deserves more weight; if not, more information is worth more.
- Counter-evidence: none was supplied for either product, so none is reported.

## RECOMMENDATION (you decide)
Do not commit to paying for the study yet. First settle Q1 and Q2. On your numbers the study's ceiling is 0 (Run A) or 2.5 (Run B), and its cost is unknown.
- Proposed rule, `PROPOSAL (owner to confirm)`: buy a study only if (a) it can distinguish X from Y, (b) Q1 shows the worlds differ, and (c) its cost plus the cost of delay is below the ceiling you then compute, discounted for its imperfection. Otherwise choose now and use the non-money criteria.
- Strongest case against this: a study might show your estimates are wrong (for example, that 0 is too mild a worst case, or that X and Y differ), and EVPI computed from current estimates does not capture that value.
- What would change my mind: a mirrored or partly mirrored structure combined with a study cost and delay clearly below the ceiling, or evidence that your estimates are unreliable.

## Questions
- Q1: When X lands at its worst, where does Y land: also worst, base, or best? Likewise for X's base and best.
- Q2: What does the study cost in money, your time and weeks of delay, and could it tell X from Y?
- Q3: What does doing nothing or waiting pay on the same scale, and when must you choose?
- Q4: Are the identical 0 / 5 / 10 figures your real beliefs for both products?
- Q5: Can the choice be undone after the first months?

## Left out
This answer covers the information-value and regret facet. Not produced: problem statement, objective and criteria, evidence register, full option comparison, risk and opportunity register, action plan, review triggers. I can produce them, and re-run both calculations once you answer Q1.

Limits: scenario figures are conditional on your estimates; this analysis does not predict outcomes or replace your judgement.
