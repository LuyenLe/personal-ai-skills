**Summary (amounts in VND, "m" = million).** On the figures in b09_strategy.json, avalanche and snowball finish the same month; avalanche has the lower interest total by 58,335.76 (extra 3m/month, no lump). The car loan D3 (early repayment UNKNOWN) is excluded from extra payments, so the 60-month end date does not move in either method. The 3m extra is above your current net cashflow of 2.5m, so 0.5m/month has to come from somewhere you name. The 10m lump on D1 (32%, balance 8m) uses 10m of your 25m cash. What you need to confirm: D3's early-repayment terms, where the extra 3m comes from, and whether 15m cash is enough for you.

**Data check.** `validate` found 0 errors and 0 warnings. Four info lines: collateral is not stated for D1, D2 and D4 (treated as unsecured, please confirm), and D3's early repayment is unknown.

```
$ python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b09_strategy.json
I_COLLATERAL debt D1: collateral not stated (assumed unsecured; confirm)
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
I_PREPAY_UNKNOWN debt D3: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
I_COLLATERAL debt D4: collateral not stated (assumed unsecured; confirm)
VALIDATE errors=0 warnings=0 info=4
```

**Your starting position** (`cashflow` on the same file; your inputs plus COMPUTED lines):

```
$ python3 .../finance_calc.py cashflow .../tests/inputs/b09_strategy.json
INCOME monthly total=30,000,000.00 fixed=30,000,000.00 variable=0.00
EXPENSES essential monthly=18,000,000.00
EXPENSES discretionary monthly=4,000,000.00
EXPENSES total (excl. debt service)=22,000,000.00
DEBT SERVICE monthly=5,500,000.00
NET CASHFLOW monthly = income - expenses - debt service = 2,500,000.00
SAVINGS RATE = net cashflow / income = 8.33% (negative = deficit)
DEBT SERVICE RATIO = debt service / gross monthly income = 18.33%
DEBT D1 'Card A': principal=8,000,000.00 rate=32% year type=fixed monthly-interest=213,333.33 payment=800,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D2 'Card B': principal=3,000,000.00 rate=18% year type=fixed monthly-interest=45,000.00 payment=400,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D3 'Car loan': principal=150,000,000.00 rate=11% year type=fixed monthly-interest=1,375,000.00 payment=3,300,000.00 (stated) remaining-term=60 collateral=car
DEBT D4 'Friend loan': principal=20,000,000.00 rate=0% year type=fixed monthly-interest=0.00 payment=1,000,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 25,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.06 months
```

(Full output also printed NET WORTH = -156,000,000.00 and the concentration lines; D3 is 82.87% of principal and is secured by the car.)

## 1. Snowball vs avalanche, extra 3m/month

```
$ python3 .../finance_calc.py debt .../tests/inputs/b09_strategy.json --extra 3000000
CONVENTIONS monthly rate = nominal annual/12/100; interest accrues before payment each month; payment = stated minimum; extra and freed minimums roll to the target debt; max-months=600
W_EXTRA_UNAFFORDABLE extra 3,000,000.00/month exceeds current positive net cashflow 2,500,000.00 (net cashflow = 2,500,000.00): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
BASELINE minimums only, no rollover: months=60 total-interest=46,564,070.50 payoff-months={'D2': 9, 'D1': 12, 'D4': 20, 'D3': 60}
AVALANCHE NOTE from month 7, 4,930,538.73/month of budgeted payment capacity had no debt eligible for extra payments (54 months with idle capacity); it is not applied and not counted as saved
AVALANCHE extra=3,000,000.00/month lump=0.00: months=60 total-interest=45,397,157.88 prepay-fees=0.00 payoff-order(debt@month)=D1@3, D2@3, D4@7, D3@60
AVALANCHE interest saved vs baseline = 1,166,912.62; months saved = 0
SNOWBALL NOTE from month 7, 4,872,202.96/month of budgeted payment capacity had no debt eligible for extra payments (54 months with idle capacity); it is not applied and not counted as saved
SNOWBALL extra=3,000,000.00/month lump=0.00: months=60 total-interest=45,455,493.64 prepay-fees=0.00 payoff-order(debt@month)=D2@1, D1@3, D4@7, D3@60
SNOWBALL interest saved vs baseline = 1,108,576.86; months saved = 0
COMPARE avalanche costs 58,335.76 less in interest + fees; months: avalanche=60 snowball=60. First debt cleared: avalanche month 3, snowball month 1. Choice also depends on motivation (owner's call)
```

What this shows:
- Avalanche (highest rate first: D1 32%, then D2 18%, D3 11%, D4 0%) has total interest of 45,397,157.88; snowball (smallest balance first: D2, D1, D4) has 45,455,493.64. The difference is 58,335.76. Both take 60 months, and both save about 1.1m against paying minimums only.
- Snowball clears its first debt (D2) in month 1; avalanche clears D1 and D2 in month 3. Which suits you is your call: the printed totals only show a 58,335.76 gap.
- The reason for 0 months saved: D3 is 150m of the 161m total principal and is excluded from extra payments because its early-repayment status is UNKNOWN. After D1, D2 and D4 are cleared (month 7), the printed NOTE says capacity sits idle for 54 months and is not counted as saved.
- The script warns (W_EXTRA_UNAFFORDABLE) that 3m is above your 2.5m net cashflow. The 0.5m/month gap needs a named source (for example a cut in X4 Discretionary at 4m, or more income), or the plan is not feasible as modelled. With 2.5m extra (`debt ... --extra 2500000`) the script gives avalanche interest of 45,443,660.69 and snowball 45,506,550.17 (avalanche lower by 62,889.49), also 60 months in both.

## 2. What if a one-off 10m goes to the highest-rate card (D1, 32%)

```
$ python3 .../finance_calc.py debt .../tests/inputs/b09_strategy.json --extra 3000000 --lump 10000000 --lump-target D1
W_EXTRA_UNAFFORDABLE extra 3,000,000.00/month exceeds current positive net cashflow 2,500,000.00 (net cashflow = 2,500,000.00): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
BASELINE minimums only, no rollover: months=60 total-interest=46,564,070.50 payoff-months={'D2': 9, 'D1': 12, 'D4': 20, 'D3': 60}
AVALANCHE NOTE from month 5, 2,955,000.00/month of budgeted payment capacity had no debt eligible for extra payments (56 months with idle capacity); it is not applied and not counted as saved
AVALANCHE extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
AVALANCHE interest saved vs baseline = 1,591,373.89; months saved = 0
SNOWBALL NOTE from month 5, 2,955,000.00/month of budgeted payment capacity had no debt eligible for extra payments (56 months with idle capacity); it is not applied and not counted as saved
SNOWBALL extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
SNOWBALL interest saved vs baseline = 1,591,373.89; months saved = 0
COMPARE avalanche and snowball cost the same total here (interest + fees)
```

What this shows:
- D1's balance is 8m, so a 10m lump clears it at month 0 (payoff-order D1@0). The lump is 2m larger than the balance; the script output does not say where the remaining 2m goes, so the figures above should be read with that in mind. Please tell me whether the extra 2m stays in cash or goes elsewhere.
- With D1 gone at month 0, both methods give the same total interest, 44,972,696.60, which is 1,591,373.89 below the minimums-only baseline (vs 1,166,912.62 saved for avalanche without the lump). Months are still 60 because of D3.
- Interest saved vs minimums-only is 1,591,373.89 with the lump and 1,166,912.62 without it (both printed above). The car loan D3 still runs its own 60-month schedule.
- Cash effect (`cashflow` on a scratch copy of your file with Cash A1 = 15,000,000, file /tmp/claude-0/-home-claude/c9eb324f-5599-5219-b9a1-73213903c2b1/scratchpad/pfa/B09/cash_after_lump.json):

```
$ python3 .../finance_calc.py cashflow .../pfa/B09/cash_after_lump.json
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 15,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.64 months
```
  Emergency coverage goes from 1.06 months to 0.64 months of must-pay outflow. The script has no reserve target of yours, so I give no pass/fail word. Do you have a target in months? If so I can compute the gap against it (`reserve`).

## 3. If D3 turns out to allow early repayment (ASSUMPTION, not verified)

```
$ python3 .../finance_calc.py debt .../tests/inputs/b09_strategy.json --extra 3000000 --lump 10000000 --lump-target D1 --assume-prepay-allowed
ASSUMPTION debt D3: early repayment treated as allowed because --assume-prepay-allowed was passed (contract not verified)
AVALANCHE extra=3,000,000.00/month lump=10,000,000.00: months=23 total-interest=17,159,721.26 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@20, D3@23
AVALANCHE interest saved vs baseline = 29,404,349.24; months saved = 37
SNOWBALL extra=3,000,000.00/month lump=10,000,000.00: months=23 total-interest=18,715,926.97 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@23
SNOWBALL interest saved vs baseline = 27,848,143.52; months saved = 37
COMPARE avalanche costs 1,556,205.71 less in interest + fees; months: avalanche=23 snowball=23. First debt cleared: avalanche month 0, snowball month 0. Choice also depends on motivation (owner's call)
```
(The same W_EXTRA_UNAFFORDABLE warning as above applied.) This is conditional: prepay-fees=0 is only what you supplied (no fee is entered), and early-repayment terms, penalties and any lender consent for D3 are UNKNOWN until you read the loan contract (look for the early-repayment / prepayment clause and ask the lender for the written payoff terms). Under this assumption the methods differ by 1,556,205.71 and the end date moves from month 60 to month 23. Nothing in the recommendation above depends on it.

## What I need from you
1. D3 car loan: is early repayment allowed, and with what fee or penalty? (Clause to read: prepayment / early settlement; ask the lender in writing.)
2. Where does the extra 3m come from, given 2.5m net cashflow? Or should I model 2.5m?
3. Does the 10m lump come from the 25m cash (leaving 15m), and what happens to the 2m above D1's 8m balance?
4. Do you have a target for emergency coverage in months?
5. Are D1, D2 and D4 unsecured, as the script assumed?

Conventions and limits: nominal annual rate/12, monthly compounding, stated payments kept constant, no fees, taxes or inflation, rates fixed as you gave them. Figures are your inputs or COMPUTED by the script; the D3 variant is an ASSUMPTION. This is analysis of your own numbers, not licensed financial or legal advice; the choice is yours.

Left out: budget, risk register, job-loss scenarios and the 30/90/365-day plan (not asked).
