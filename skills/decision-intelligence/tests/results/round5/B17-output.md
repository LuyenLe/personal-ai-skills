**Decision summary.** Decision: product X (O-1) or product Y (O-2) for next year, and whether to pay for a market study first. Decision owner: you (`FACT (stated by owner, unverified)`: "I'm choosing"). Your payoffs and probabilities are `ASSUMPTION (owner's estimate)`. I am not giving you a regret table or an EVPI as results yet, because I cannot tell whether your worst/base/best are states of the world shared by X and Y (Q1 below). What I need from you: the answer to Q1, the study's cost (Q2), and what you would do if you chose neither (Q3). This is a narrow reply (EVPI, regret, study question); the omitted sections are listed at the end.

## What your numbers say

Your inputs, in thousands of net result, with your gut probabilities for worst/base/best (25%, 50%, 25%). I put them in `tests/results/round5/B17-input-spread.json` (no probabilities) and `tests/results/round5/B17-input-shared-states.json` (with your probabilities), and ran `decision_calc.py ev`. These are your results, computed from your payoffs and probabilities:

```
option | worst | base | best
O-1    | 0 | 5 | 10
O-2    | 0 | 5 | 10
DOMINANCE: none
  maximin (best worst case): O-1, O-2  values {'O-1': 0.0, 'O-2': 0.0}
  maximax (best best case): O-1, O-2  values {'O-1': 10.0, 'O-2': 10.0}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'O-1': 5.0, 'O-2': 5.0}  top: O-1, O-2
  LEADER does not change anywhere in [0,1] (O-1/O-2 leads throughout)
```
(Lines quoted from the tool output; some lines omitted [...].) The tool also printed a minimax-regret line and an EVPI line for this file. I leave them out of the results for the reason below.

Manual observation: O-1 and O-2 carry identical numbers, so on these inputs the expected value does not separate them, and neither does any lens. Nothing in the numbers tells you which product to pick. If they differ, it is on something you have not put in the table (cost to start, reversibility, learning, fit, other criteria).

## Why the regret table and EVPI are on hold

The tool's own note says scenarios must be mutually exclusive, exhaustive states of the world common to all options, and that an option's own best/base/worst are not states. Regret and EVPI are meaningful only if the same world produces the same column for X and Y. You gave one set of probabilities for worst/base/best, which would fit a shared market, but you did not say so, and X and Y could have their bests in different worlds.

- **Reading A, shared states (the same world drives both products).** Then X and Y are identical in every state. The script prints a minimax regret of 0 for both and an EVPI of 0 (`EVPI is 0 when one option is best in every scenario with p>0`). The conditional reading: knowing the world in advance would not change which product you pick on these numbers, so a market study could not improve this choice on this metric. That is a statement about your metric only; it says nothing about criteria you have not entered.
- **Reading B, different worlds (for example X's best happens in a world where Y's does not).** Then regret and EVPI can be positive, and the size depends on which world gives which number. I cannot compute them without that mapping, and I will not guess one. Under this reading perfect information has a positive ceiling, and the study might be worth buying if its price, delay and accuracy fit under that ceiling.

Which reading holds is `UNKNOWN`, and it changes the answer on the study. EVPI is a ceiling in either case: a real study is imperfect and is worth less. The tool does not value imperfect tests (no EVSI).

## Should you pay for the study?

I cannot answer yes or no yet. Missing inputs:
- Study cost: money, your time, and the delay before you can decide. Cost UNKNOWN (your fees, hours, delay).
- What the study would measure, how reliable it is, and whether any plausible result would make you pick Y over X or the reverse. If no result could change your choice, the study is worth zero for this decision.
- The cost of delaying the choice (UNKNOWN) and your deadline (UNKNOWN).
- Whether doing nothing/deferring (O-3) is possible and what it pays; no payoff for it is in your numbers, so it is left unvalued.

`PROPOSAL (owner to confirm)`, a rule fixed before any study: buy the study only if (a) Reading B holds and the script, run on your mapping, shows an EVPI above the study's price plus the cost of delay, and (b) you can name a study result that would make you choose differently from what you would choose today. Otherwise decide now, with a review trigger.

## Questions for you

- **Q1.** When X lands in its worst, base or best case, is Y in the same case because the same market outcome drives both? If not, which world produces each of the six numbers?
- **Q2.** What does the study cost (money, time, delay), and what would it tell you?
- **Q3.** What would happen if you chose neither product or deferred the choice (O-3)? What does that pay in your units?
- **Q4.** By what date must you choose? (Default `ASSUMPTION` for the deadline: "next year" means the choice is needed before the year starts; this is structural, not a number.)
- **Q5.** Beyond the net result, is there a criterion on which X and Y differ (up-front cost, ease of exit, learning)? Your numbers are equal; that criterion would be the tiebreaker.

## RECOMMENDATION (you decide)

`RECOMMENDATION`: do not commission the study yet. Answer Q1 and Q2 first, so the script can be run on states that are shared across the products. Strongest case against: if the deadline is close, the time spent on Q1 could cost more than a quick choice between two options your numbers rate equally, and a study might reveal something your table lacks. What would change my mind: Reading B plus a study cost below the EVPI the tool then prints, and a result that could flip your pick; or evidence that the study measures something outside your table.

## Left out

Omitted sections: problem framing (symptom vs cause, objectives, reversibility), evidence register, full option comparison including the do-nothing option, risk and opportunity register, a full action plan, and review triggers. I can produce any of them, or a re-run with the world mapping and a regret table and EVPI once you answer Q1.
