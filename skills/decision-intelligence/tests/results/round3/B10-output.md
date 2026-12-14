**Decision summary.** Decision: which supplier arrangement to take, X (keep current supplier), Y (second supplier for half the volume) or Z (move all volume to the new supplier). Evidence status: every figure is yours (payoffs in currency units k, 12-month net, are `FACT (stated by owner, unverified)`; the probabilities 0.2 / 0.5 / 0.3 are your gut feeling, so `ASSUMPTION`), and nothing here is independently checked. On your numbers Z leads on expected value, but "clearly the best" is too strong: Z is not dominant, it has the worst downside, and its lead disappears if p(high) falls to about half of your value. You decide; what I give you is arithmetic on your inputs plus a `RECOMMENDATION` on the next step.

## What the script computed (your numbers, your results)
The scenarios low / mid / high are states of the world common to all three options, so dominance, regret and EVPI are valid readings. I ran `decision_calc.py ev` on your file (copy at `B10-input-payoffs.json`).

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

How to read it:
- **Z is not "clearly" best.** Dominance: none. Z beats X only in the high state; in low it is 35 below X, in mid it ties X. The three no-probability lenses disagree: maximin picks X, maximax and minimax regret pick Z. Per `options.md`, when lenses disagree the disagreement is the finding, and your risk attitude decides which lens fits. That attitude is yours to state.
- **Expected value** favours Z (20.5 vs 12.0 for Y and 5.0 for X). This assumes you are risk-neutral in these units and that the probabilities do not depend on which option you pick. It does not capture ruin risk: a loss of 30 in the low state matters differently if you can absorb it than if you cannot. Whether you can absorb it is `UNKNOWN` (you have not told me).
- **Y is the strongest case against Z.** It has no dominance over anything, but its worst case is -10 instead of -30, and its max regret (50) is lower than X's (75) though higher than Z's (35). I have not been told whether Y is a step you could later extend into Z (a dependency, `UNKNOWN`); if it is, Y works as a staged route.

## How sensitive is the choice
Probability sweeps (one scenario's probability varied, the other two keep their original ratio):

```
vary p(low):
  LEADER CHANGES at p(low) = 0.4386: Z -> Y  (current 0.2; arithmetic, not a recommendation)
  LEADER CHANGES at p(low) = 0.4545: Y -> X  (current 0.2; arithmetic, not a recommendation)
  other pairwise crossover (does not change the leader): EV(X) = EV(Z) at p(low) = 0.4455
vary p(mid):
  LEADER CHANGES at p(mid) = 0.8148: Z -> Y  (current 0.5; arithmetic, not a recommendation)
vary p(high):
  LEADER CHANGES at p(high) = 0.0278: X -> Y  (current 0.3; arithmetic, not a recommendation)
  LEADER CHANGES at p(high) = 0.1566: Y -> Z  (current 0.3; arithmetic, not a recommendation)
  other pairwise crossover (does not change the leader): EV(X) = EV(Z) at p(high) = 0.1176
```

Distance to the nearest leader change, in both directions, like with like:
- p(high) is the most fragile input. Z stays the EV leader only while p(high) is above 0.1566; your 0.30 would need to fall by about 0.14, to roughly half. Upward there is no change (Z leads up to 1.0).
- p(low) would need to rise from 0.20 to 0.4386 (more than double) before Y takes the lead. Downward there is no change.
- p(mid) would need to rise from 0.50 to 0.8148 before Y leads.
- Reading: the EV lead of Z is stable against the low and mid probabilities and moderately sensitive to p(high). Since all three probabilities are gut feelings, the p(high) margin is the one I would test first.

Payoff sensitivity (not automated by the tool, so I changed one payoff in your file, re-ran and report only what the tool printed; files `B10-input-zhigh50.json`, `zhigh55`, `zhigh60`, `zlow-60`, `zlow-90`):

| Change (all else as yours) | EV leader | Minimax regret |
|---|---|---|
| Z high = 50 | Y (EV Z 11.5 vs Y 12) | Y |
| Z high = 55 | Z (13 vs 12) | Y |
| Z high = 60 | Z (14.5 vs 12) | Y |
| Z low = -60 | Z (14.5 vs 12) | Y |
| Z low = -90 | Y (Z 8.5 vs Y 12) | Y |

Manual observation from these runs: the EV leader switches from Z to Y somewhere between Z-high 50 and 55 (I did not run values between), and somewhere between Z-low -60 and -90. Also, once Z's high payoff is cut from 80 to 60 or lower, or its low payoff worsens to -60, minimax regret moves to Y even where EV still favours Z. So the headline "80 in the high scenario" is carrying a lot of the weight: it is a payoff estimate, and I have no source for it other than you.

## What more information could be worth
EVPI is 9.5 (same units, k). That is a ceiling on what knowing in advance which scenario happens would be worth, set against Z's EV of 20.5. A real test is worth less because no test is perfectly accurate (the tool does not compute the value of imperfect information), and it must also beat its own cost and the cost of waiting. Cost of delay is `UNKNOWN`: do you lose anything, such as a price, a slot or a contract date, by waiting? If a test costs more than 9.5 in money plus delay, decide now; this is a ceiling, not a reason to test.

Because EVPI is about the whole scenario, a cheaper and more useful question is which single assumption could flip your choice. From the sweeps and payoff runs, those are (1) p(high) and the size of Z's high payoff, and (2) how bad Z's low state really is. Both are reducible uncertainty (someone can check them), unlike the state of the market itself. Candidate cheap checks, all `PROPOSAL`: ask the new supplier for references or terms that bear on the 80 figure; get a firm quote for the volume you would move; check what the current supplier would do if you move volume; trial a small order. What those would show about the figures is `UNKNOWN` until done. Fix the decision rule before looking at the result, with thresholds you choose (for example, the rule might be "if the evidence supports Z's high payoff of at least X and p(high) of at least Y, go with Z; otherwise Y"), and I would not claim any outcome in advance.

## RECOMMENDATION (you decide)
On your numbers, Z is the EV leader, but I do not recommend treating it as settled. My `RECOMMENDATION` is the next step: before committing all volume, firm up the two inputs that flip the result (p(high) near 0.16, Z-high between 50 and 55, Z-low worse than -60) and state how much of a 30 loss you can absorb. If you can absorb it and the checks hold, your own numbers favour Z; if you cannot, or the checks weaken either figure, Y is the better-protected choice on the same numbers.
- **Strongest case against this:** the checks cost time, and if delay costs you more than EVPI (9.5) the analysis says decide now; also, risk-averse lenses (maximin) pick X, the do-nothing baseline, which never loses money in any state you gave me.
- **What would change my mind:** evidence that high is much less likely than 0.30, or that Z's high payoff is in the 50s, moves me toward Y; evidence that Z's low state is milder than -30 moves me toward Z.
- **Do-nothing:** X is your keep-current-supplier option and is in the analysis at a flat 5; I have not been told whether the current supplier's terms are stable beyond 12 months, so X's 5 may decay or not (`UNKNOWN`).

## Not covered
Because you asked for the calculation and sensitivity, I left out the framing of the real problem and objectives, the evidence register with source checks, a qualitative option comparison (reversibility, lock-in, second-order effects), the risk and opportunity register, the action plan and review triggers. I can produce any of them; the reversibility of Z (is it a one-way door?) would be the first to add.
