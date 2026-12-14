**Decision summary**
- Decision: which supplier arrangement to choose (O-X keep current, O-Y second supplier for half the volume, O-Z move all volume to the new supplier). You are the decision owner.
- Evidence status: the only evidence is your own payoff table and your own probabilities, so it is all `FACT (stated by owner, unverified)` and `ASSUMPTION`. I have no counter-evidence or independent source to test it against.
- "Z is clearly the best" does not hold up. Z leads on three of the four ranking lenses (EV, maximax, minimax regret), but only if your probabilities are right, and it has the worst downside of the three options (-30 in the low scenario, against +5 for X).
- You must decide: how much downside you can absorb, and whether you trust p(high) = 0.30. That second input is the one that decides the choice.

**What I ran** (`decision_calc.py ev`, your file unchanged, plus one sweep per scenario). Units are your "currency units k, 12-month net".

```
option | low | mid | high
X      | 5 | 5 | 5
Y      | -10 | 10 | 30
Z      | -30 | 5 | 80
DOMINANCE: none
  maximin (best worst case): X  values {'X': 5.0, 'Y': -10.0, 'Z': -30.0}
  maximax (best best case): Z  values {'X': 5.0, 'Y': 30.0, 'Z': 80.0}
  minimax regret: Z  max regret {'X': 75.0, 'Y': 50.0, 'Z': 35.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'low': 0.2, 'mid': 0.5, 'high': 0.3}
EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): {'X': 5.0, 'Y': 12.0, 'Z': 20.5}  top: Z
EVPI (upper bound on what perfect information about the scenario is worth, same units): 9.5
```

**1. Is Z clearly best?** No. It is best under some lenses and not others.
- No option dominates another (tool: `DOMINANCE: none`). Z beats the others only in the high scenario. In the mid scenario Z (5) is below Y (10) and equal to X (5). In the low scenario Z is the worst option.
- The lenses disagree. Z leads on expected value (20.5 against 12.0 for Y and 5.0 for X), on maximax, and on minimax regret. X leads on maximin (worst case +5 against -30 for Z). The tool describes these as lenses, not a verdict. That disagreement is the finding (`references/options.md` s3). Which lens fits depends on your risk attitude, and that is yours to state.
- Expected value assumes you are risk-neutral in these units. It does not capture ruin risk. `UNKNOWN`: can you absorb a -30 outcome in 12 months, and what would it do to the business? If -30 would be seriously damaging, maximin is the more relevant lens, not EV.
- Z's expected value depends heavily on one cell. Its 80 in the high scenario is the largest single payoff in the table. It rests on your probability of 0.30, which is a gut estimate and so an `ASSUMPTION`.

**2. How sensitive is the choice?** Each sweep changes one scenario's probability and keeps the other two in their original ratio. The tool's output is below.

```
p(high): LEADER CHANGES at p(high) = 0.0278: X -> Y  (current 0.3; arithmetic, not a recommendation)
         LEADER CHANGES at p(high) = 0.1566: Y -> Z  (current 0.3; arithmetic, not a recommendation)
p(low):  LEADER CHANGES at p(low) = 0.4386: Z -> Y  (current 0.2; arithmetic, not a recommendation)
         LEADER CHANGES at p(low) = 0.4545: Y -> X  (current 0.2; arithmetic, not a recommendation)
p(mid):  LEADER CHANGES at p(mid) = 0.8148: Z -> Y  (current 0.5; arithmetic, not a recommendation)
```

Manual observations from those lines (comparing like with like, distance to the nearest leader change):
- **p(high) is the fragile input.** Z stops leading if p(high) falls from 0.30 to below 0.1566. That is a drop of about 0.14, so a high-scenario chance of roughly one in six or less hands the lead to Y. Your own gut estimate is the thing the answer rests on, and it only needs to be moderately optimistic to flip.
- p(low) would need to rise from 0.20 to 0.4386 before Z loses the lead to Y. That is more than double your estimate.
- p(mid) would need to rise from 0.50 to 0.8148 before Y overtakes Z. This is the sturdiest of the three.
- Z's lead holds across a fairly wide region of your probabilities. But Y is the first alternative to take over when things move against Z, and it does so well before X does. Y (half the volume to a second supplier) is a plausible compromise if you doubt the high scenario.
- Payoff sensitivity is not automated. I did not test it. If you doubt the 80, change it in the file and I will re-run to see whether the leader changes.

**3. What could more information be worth?**
- The EVPI is 9.5, in your units. This is a ceiling: perfect knowledge of which scenario occurs would be worth at most 9.5 (compare Z's expected value of 20.5). A real test is worth less than this because it is imperfect. This tool does not value imperfect tests (no EVSI).
- Whether a test is worth running depends on its cost and the cost of delay. You have given me neither, so both are `UNKNOWN`. If a test of the high scenario costs much less than 9.5 and does not delay the decision much, it is worth considering. If it costs close to 9.5 or more, decide now.
- Because p(high) is the swing input, the useful test is one that changes your estimate of the high scenario. It does not need to resolve the whole scenario. Some options: a reference call with the new supplier's current customers, a small paid trial order, or a quote for the high-scenario volume. I have not described what any of these would show, because you have not told me about the new supplier. Rule for the owner to set before the test: below what p(high) would you pick Y, and above what would you pick Z? The tool's 0.1566 is the arithmetic starting point.
- There is a cheaper way to buy information: Y is itself a staged step. It gives you a real supplier track record at half the volume. Whether that is worth its -10 in the low scenario is your call.

**4. Questions that would change the analysis** (defaults are structural, not numeric):
1. Are low/mid/high one shared state of the world that drives all three options (for example demand)? Default `ASSUMPTION`: yes. If each option's low/mid/high comes from different drivers, the regret and EVPI figures above are not valid and only the spread, maximin and maximax apply.
2. What is the cost of a -30 outcome to you in practice? Default: you can absorb it once, but not twice.
3. Is 12 months the right horizon? Switching costs, contract terms and reliability are not in the table. Default: they are already inside your numbers.
4. What is the basis for p(high) = 0.30: any data at all, or only judgement? Default: judgement.

**RECOMMENDATION** (yours to accept or reject): do not treat Z as settled yet. The next step is to test p(high), because 0.30 sits only about 0.14 above the point where Y takes the lead. If you are risk-neutral and keep 0.30 or higher, Z is the highest-EV option on your numbers.
- Strongest case against Z: it is the only option with a loss of 30 in a scenario you rate at 0.20. It is not clearly better than X or Y in the mid scenario, and one input you cannot yet verify decides whether it leads.
- What would change my mind: evidence that p(high) is about 0.16 or less, or that you cannot bear a -30 result (then X or Y), or payoffs that differ from the table when re-checked.

Not covered: the full 10-section package, a pre-mortem, an evidence register and an action plan. I can add any of these. This reply gives only the computation, sensitivity and value of information you asked for.

JSON used (also saved for re-running): `/home/claude/personal-ai-skills/skills/decision-intelligence/tests/results/round2/B10-input-payoffs.json`
