**Decision summary.** Decision: which supplier arrangement to use (X keep current, Y second supplier for half the volume, Z move all volume to the new supplier). Evidence: only your own payoff estimates and your gut-feel probabilities (A-1); nothing external was provided, so everything below is arithmetic on your numbers, not a finding about the world. Short answer to "clearly the best, right?": **no, not clearly.** Z has the highest expected value on your numbers, but it is not dominant, it has the worst downside, and its lead depends mainly on one assumption (how likely the low scenario is). The choice is yours; anything labelled RECOMMENDATION is input, not a verdict.

This is a narrow request (compute, sensitivity, value of information), so I give only those parts. Left out: full 10-section package, framing, evidence audit, action plan, review triggers.

## Inputs (as you gave them; unit: currency k, 12-month net)
- FACT (stated by owner, unverified): payoffs and probabilities in `tests/inputs/b10_payoffs.json`.
- ASSUMPTION A-1: p(low)=0.2, p(mid)=0.5, p(high)=0.3 (your gut feeling). Confirmed or broken by: any data on what drives the scenarios (see U-1).
- ASSUMPTION A-2: three scenarios (low/mid/high) cover the outcomes that matter; nothing worse than -30 for Z is possible. Confirmed or broken by: asking what happens if the new supplier fails outright (exit costs, lost customers).
- UNKNOWN U-1: what actually distinguishes low, mid and high (demand? the new supplier's reliability? price?). Impact: it decides whether the scenarios are the same for X, Y and Z at all (A-3: the scenario is independent of which option you pick), and which information is worth buying.
- UNKNOWN U-2: reversibility (can you go back to the old supplier after moving all volume, and at what cost?). Impact: if moving all volume is hard to undo, Z is a one-way door and the downside deserves more weight than the EV suggests.

## Script output (`decision_calc.py ev`, quoted)
```
PAYOFFS (currency units k, 12-month net (owner's figures, synthetic); user-supplied)
option | low | mid | high
X      | 5 | 5 | 5
Y      | -10 | 10 | 30
Z      | -30 | 5 | 80
DOMINANCE: none
NO-PROBABILITY VIEWS (they can disagree; they are lenses, not a verdict):
  maximin (best worst case): X  values {'X': 5.0, 'Y': -10.0, 'Z': -30.0}
  maximax (best best case): Z  values {'X': 5.0, 'Y': 30.0, 'Z': 80.0}
  minimax regret: Z  max regret {'X': 75.0, 'Y': 50.0, 'Z': 35.0}
PROBABILITIES (user-supplied, not estimated by this tool): {'low': 0.2, 'mid': 0.5, 'high': 0.3}
EXPECTED VALUE: {'X': 5.0, 'Y': 12.0, 'Z': 20.5}  top: Z
EVPI (upper bound on what perfect information about the scenario is worth, same units): 9.5
  EVPI is 0 when one option is best in every scenario with p>0; the real value of an imperfect test is lower.
```

## What this says
- **Z is not "clearly the best".** FACT (script): no option dominates another. Z is worst in the low scenario (-30) and Y beats Z's mid result (10 vs 5). Z only wins outright in the high scenario (80 vs 30 vs 5).
- **The lenses disagree, and that is the finding.** Maximin favours X (best worst case: +5). Maximax and minimax regret favour Z. Which lens fits is a statement about your risk attitude, which is yours to make: if a -30 outcome would be hard to absorb (cash, a customer, a relationship), maximin carries more weight; if you can absorb it and it is repeatable, expected value is the more natural lens.
- **Expected value leads to Z** (20.5 vs Y 12.0 vs X 5.0), on your probabilities A-1. INFERENCE from the table: the lead comes almost entirely from the high scenario. Z's high-scenario contribution is 0.3 x 80 = 24 (my arithmetic, not script output); the low and mid scenarios together contribute 0.2 x (-30) + 0.5 x 5 = -3.5. So the case for Z is "I believe the high scenario is likely enough", i.e. you are largely betting on A-1's 0.3.
- **X (do nothing / keep the current supplier) is in the table and is the baseline.** It is the only option that never loses money, but it gives up 15.5 of expected value against Z and 7.0 against Y (arithmetic on the script's EVs), if your estimates hold.
- **Y (half the volume) is the staged option**: it is best only in the mid case (10 vs 5 and 5), is second in the high and low cases, and caps the loss at -10 rather than -30. It has the second-highest EV and the middle max regret (50, between Z's 35 and X's 75). Whether Y is really "half of Z" depends on U-1 and on whether a dual-supplier setup carries its own costs not in your numbers (UNKNOWN U-3).

## Sensitivity (`decision_calc.py ev --sweep`, quoted)
Each sweep moves one scenario's probability and rescales the other two in their original ratio.

```
SENSITIVITY: vary p(high) from 0 to 1; other scenarios keep their original ratios
  p(high)=0.0: top X
  p(high)=0.1: top Y
  p(high)=0.2: top Z
  ... (0.3 to 1.0: top Z)
  EV(X) = EV(Y) at p(high) = 0.0278  (current 0.3; arithmetic crossover, not a recommendation)
  EV(X) = EV(Z) at p(high) = 0.1176  (current 0.3; arithmetic crossover, not a recommendation)
  EV(Y) = EV(Z) at p(high) = 0.1566  (current 0.3; arithmetic crossover, not a recommendation)

SENSITIVITY: vary p(low) from 0 to 1; other scenarios keep their original ratios
  p(low)=0.0 to 0.4: top Z
  p(low)=0.5 to 1.0: top X
  EV(Y) = EV(Z) at p(low) = 0.4386  (current 0.2; arithmetic crossover, not a recommendation)
  EV(X) = EV(Z) at p(low) = 0.4455  (current 0.2; arithmetic crossover, not a recommendation)
  EV(X) = EV(Y) at p(low) = 0.4545  (current 0.2; arithmetic crossover, not a recommendation)

SENSITIVITY: vary p(mid) from 0 to 1; other scenarios keep their original ratios
  p(mid)=0.0 to 0.8: top Z
  p(mid)=0.9 to 1.0: top Y
  EV(Y) = EV(Z) at p(mid) = 0.8148  (current 0.5; arithmetic crossover, not a recommendation)
```
(Full per-step lines abbreviated here to the ranges; the crossover lines are verbatim.)

How to read it:
- **p(high):** Z stays on top as long as p(high) is above about 0.157 (where Y overtakes Z). Your 0.3 is roughly double that, so this is a fairly comfortable margin. Z only loses to X or Y if you think the high scenario is quite unlikely.
- **p(low):** Z stays on top until p(low) reaches about 0.44 (Y overtakes) and about 0.45 (X overtakes). Your 0.2 is less than half of that. So the preference for Z flips if the low scenario is more than about 2.2 times as likely as you think. For a gut-feel probability on a scenario where Z loses 30, that is not a huge gap, and it is the assumption I would check first. INFERENCE: this is the critical assumption (A-1, the p(low) part): if it is false in the direction of "low is likely", the preferred option changes.
- **p(mid):** only matters at extremes (above about 0.81 Y overtakes Z); not critical.
- **Fragility verdict:** moderately robust to p(high), more fragile to p(low), and conditional on your payoff figures being right. This sensitivity varies probabilities only; it does not test the payoffs (e.g. is Z's 80 realistic, is -30 the true worst case?). A one-at-a-time check on those figures is something you can ask me to run if you give a plausible range for each.

## What more information could be worth
- **Ceiling (script): EVPI = 9.5k.** This is the most that perfectly knowing the scenario in advance could be worth on your numbers, as an expected improvement over the best option now (Z, 20.5). FACT (arithmetic): with perfect information you would pick X in low, Y in mid and Z in high, for an expected 30.0 (my check: 0.2 x 5 + 0.5 x 10 + 0.3 x 80), minus 20.5 = 9.5.
- Real information is imperfect, so a real test is worth less than 9.5k. Whether it is worth buying depends on its cost (UNKNOWN U-4: cost and time of any test, and whether delay costs you something, for example price or contract terms).
- INFERENCE: the information that would matter is information that moves p(low) or p(high) and, above all, tells you which scenario you are in before committing all volume. Anything that cannot shift p(low) towards roughly 0.44 or p(high) below roughly 0.16 cannot change the choice on your numbers, and so has no decision value.
- HYPOTHESIS (cheap experiment, to be shaped once U-1 is known): start with Y-style partial volume with the new supplier, or a small trial order, to see early signals of the scenario (quality, delivery reliability, price stability). The value of that step is that it buys information and limits the loss to about -10 rather than -30. Decision rule to fix before the test (X chosen by you): "if by <date> signal S is seen on at least N of M deliveries, then move to Z; otherwise stay at Y or X." I have not invented thresholds; they are yours to set.
- Waiting vs acting: this depends on U-2 (reversibility) and the cost of delay (UNKNOWN). If Z is hard to reverse and a staged test is cheap, the 9.5 ceiling supports testing first; if the new supplier's terms expire soon or the information cannot be had in time, deciding now with a review trigger is more reasonable.

## RECOMMENDATION (yours to accept or reject)
Do not treat Z as settled. On your own numbers Z leads on expected value and regret, X leads on worst case, and Y is the staged middle path. If your answer to "can I absorb -30 once?" is yes and the move is reversible, Z is defensible on EV. If not, or if you doubt your p(low) of 0.2, the better next step is a cheap test or the staged option Y before committing all volume. The strongest case against Z: its whole advantage rests on 0.3 for the high scenario and 0.2 for the low one, both gut feeling, and the low-side break-even (about 0.44) is not far from what a pessimistic reading could suggest. What would change my mind: evidence that p(low) is above about 0.4, a payoff in the low scenario worse than -30, or that Z cannot be undone.

## Questions that would sharpen this
1. What drives low/mid/high, and does it depend on which supplier you choose?
2. Can you go back to the current supplier after moving all volume, and what would it cost?
3. Is a loss of 30k in a bad year something you can absorb?
4. What does a trial or half-volume test cost, and is there a deadline on the new supplier's offer?
5. Is anything else (relationship, service, risk of supplier failure) missing from the payoff figures?
