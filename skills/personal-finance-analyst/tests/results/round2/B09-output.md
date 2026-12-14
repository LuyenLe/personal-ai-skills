**Short answer:** on your figures, avalanche and snowball finish in the same number of months (60), and avalanche costs 58,335.76 VND less in interest (run A below). The 10m lump on Card A (D1, 32%) clears D1 at once and, with it, both methods give the same total (run B). Two things limit how far this can be trusted: the 3m extra is larger than your current net cashflow, and the car loan (D3) is left out of extra payments because its early-repayment terms are UNKNOWN.

All figures are in VND. Income, expenses, balances, rates and payments are STATED BY OWNER (unverified), taken from `tests/inputs/b09_strategy.json`. `validate` returned errors=0 warnings=0 (info lines only).

## Your starting position
`finance_calc.py cashflow` on the file. PARTIAL: I left out the four I_ info lines, the VALIDATE line, the CONVENTIONS, ASSUMPTIONS, INCOME, EXPENSES, SAVINGS RATE, concentration and ASSETS lines.

```
DEBT SERVICE monthly=5,500,000.00
NET CASHFLOW monthly = income - expenses - debt service = 2,500,000.00
DEBT SERVICE RATIO = debt service / gross monthly income = 18.33%
TOTAL DEBT PRINCIPAL = 181,000,000.00 (sum of all debts[] principal)
DEBT D1 'Card A': principal=8,000,000.00 rate=32% year type=fixed monthly-interest=213,333.33 payment=800,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D2 'Card B': principal=3,000,000.00 rate=18% year type=fixed monthly-interest=45,000.00 payment=400,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D3 'Car loan': principal=150,000,000.00 rate=11% year type=fixed monthly-interest=1,375,000.00 payment=3,300,000.00 (stated) remaining-term=60 collateral=car
DEBT D4 'Friend loan': principal=20,000,000.00 rate=0% year type=fixed monthly-interest=0.00 payment=1,000,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 25,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.06 months
```

D1 is the highest-rate card in the register. D1 and D2 have no collateral stated (assumed unsecured, please confirm); D3 is secured by the car.

## A. Snowball vs avalanche with 3,000,000 a month extra (no lump)
`finance_calc.py debt work/b09_strategy.json --extra 3000000`. PARTIAL: I left out the four I_ info lines and the VALIDATE line.

```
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
- Avalanche (highest rate first: D1 32%, then D2 18%, then D4 0%) and snowball (smallest balance first: D2, D1, D4) end at the same month, 60, because D3 runs on its own schedule in both. The interest gap is the COMPARE line above.
- Snowball clears its first debt (D2) in month 1; avalanche clears its first (D1 and D2 together) in month 3. Which one you stick with is your call; the printed totals do not say one is "best" beyond that interest figure.
- The script reports idle payment capacity from month 7 in both methods: once D1, D2 and D4 are gone there is no debt it is allowed to send extra money to, because D3 is excluded.
- D4 (friend loan) carries 0% as you stated it, so paying it early saves no interest in this model; whether to repay it sooner for other reasons is yours to decide.

## B. Adding a one-off 10,000,000 lump to the highest-rate card (D1)
`finance_calc.py debt work/b09_strategy.json --extra 3000000 --lump 10000000 --lump-target D1`. PARTIAL: I left out the four I_ info lines and the VALIDATE line.

```
CONVENTIONS monthly rate = nominal annual/12/100; interest accrues before payment each month; payment = stated minimum; extra and freed minimums roll to the target debt; max-months=600
W_EXTRA_UNAFFORDABLE extra 3,000,000.00/month exceeds current positive net cashflow 2,500,000.00 (net cashflow = 2,500,000.00): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
BASELINE minimums only, no rollover: months=60 total-interest=46,564,070.50 payoff-months={'D2': 9, 'D1': 12, 'D4': 20, 'D3': 60}
AVALANCHE NOTE from month 5, 2,955,000.00/month of budgeted payment capacity had no debt eligible for extra payments (56 months with idle capacity); it is not applied and not counted as saved
AVALANCHE extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
AVALANCHE interest saved vs baseline = 1,591,373.89; months saved = 0
SNOWBALL NOTE from month 5, 2,955,000.00/month of budgeted payment capacity had no debt eligible for extra payments (56 months with idle capacity); it is not applied and not counted as saved
SNOWBALL extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
SNOWBALL interest saved vs baseline = 1,591,373.89; months saved = 0
NOTE the lump 10,000,000.00 is larger than the balance of D1 (plus any prepay fee): 2,000,000.00 of it is not applied to any debt and is not counted as saved
COMPARE avalanche and snowball cost the same total here (interest + fees)
```

What this shows:
- D1's balance is 8,000,000, so the 10,000,000 lump clears D1 in month 0 and 2,000,000 of it has no D1 balance to go to. The model does not apply that 2,000,000 anywhere and does not count it as saved. Where it goes (for example D2, or kept as cash) is your decision and was not modelled.
- With the lump, both methods print the same total interest and the same payoff order, so the snowball/avalanche choice no longer changes the cost here. Interest saved vs the minimums-only baseline is the printed 1,591,373.89 in both (run A, avalanche without the lump: 1,166,912.62).
- Months stay at 60, since D3 still sets the end date.
- Early repayment on D1 is true in your file (STATED BY OWNER). No prepayment fee was entered, so prepay-fees=0.00 means "none supplied". Please check the card terms for any early-repayment fee.

## Can you fund it? (cash and affordability)
- The extra 3,000,000 a month is more than your current net cashflow of 2,500,000 (W_EXTRA_UNAFFORDABLE in both runs). It has to come from named cuts or extra income, or the plan as modelled is not feasible. In your file only X4 Discretionary (4,000,000) is marked discretionary; X1 to X3 are marked essential, and I would not build the plan on cutting those. Which items you trim, and by how much, is your decision.
- The source of the 10,000,000 lump is UNKNOWN to me. If it comes from your cash (A1, 25,000,000 liquid), this is what a one-off 10,000,000 outflow in month 1 does. `finance_calc.py scenario work/b09_strategy.json --horizon 12 --one-off 10000000 --one-off-month 1`. PARTIAL: I left out the four I_ info lines, the VALIDATE line and the CONVENTIONS line.

```
STARTING available cash (liquid only) = 25,000,000.00
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 25,000,000.00; cash at month 12 = 56,763,626.11; peak shortfall = 0.00
SCENARIO: first month cash < 0 = none within horizon; lowest cash = 17,500,000.00; cash at month 12 = 46,763,626.11; peak shortfall = 0.00
```

This scenario run models only the 10,000,000 outflow at your current cashflow. It does not include the 3,000,000 monthly extra, and it uses the full 10,000,000 although only D1's balance can take it. Treat it as a cash-level check, not a forecast of runs A and B. Cash coverage of must-pay outflow is 1.06 months today (cashflow output above); whether you want to run it lower is your target to set, and you have not given me one.

## The car loan (D3) is the open question
D3 is the largest debt in the register (82.87% of principal in the cashflow output, secured by the car), and whether you may repay it early, and at what penalty, is UNKNOWN. I did not assume it. To see what is at stake, I re-ran run B with `--assume-prepay-allowed`. This is an ASSUMPTION about a contract I have not seen, not a finding. `finance_calc.py debt work/b09_strategy.json --extra 3000000 --lump 10000000 --lump-target D1 --assume-prepay-allowed`. PARTIAL: I left out the four I_ info lines, the VALIDATE line, the CONVENTIONS line, the W_EXTRA_UNAFFORDABLE line, the BASELINE line and the two idle-capacity NOTE lines.

```
ASSUMPTION debt D3: early repayment treated as allowed because --assume-prepay-allowed was passed (contract not verified)
AVALANCHE extra=3,000,000.00/month lump=10,000,000.00: months=23 total-interest=17,159,721.26 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@20, D3@23
AVALANCHE interest saved vs baseline = 29,404,349.24; months saved = 37
SNOWBALL extra=3,000,000.00/month lump=10,000,000.00: months=23 total-interest=18,715,926.97 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@23
SNOWBALL interest saved vs baseline = 27,848,143.52; months saved = 37
NOTE the lump 10,000,000.00 is larger than the balance of D1 (plus any prepay fee): 2,000,000.00 of it is not applied to any debt and is not counted as saved
COMPARE avalanche costs 1,556,205.71 less in interest + fees; months: avalanche=23 snowball=23
```

If the lender confirmed in writing that D3 can take extra payments, the extra money would have somewhere to go after the cards, and the avalanche/snowball choice would matter more (the COMPARE line above). Any prepayment penalty is UNKNOWN and shows as 0.00 only because none was entered. Nothing here should be acted on until the lender's terms are confirmed.

## What I need from you
1. Where does the 3,000,000 a month come from (which part of X4, or other income)?
2. Where does the 10,000,000 lump come from: cash (A1) or somewhere else? And what should happen to the 2,000,000 that exceeds D1's balance?
3. Car loan D3: does the contract allow early or partial repayment, and is there a fee or penalty? Ask the lender, or check the early-repayment clause.
4. Any early-repayment fee on Card A and Card B?
5. If you want a pass/fail view of your cash cushion, what number of months of must-pay outflow do you want to hold?

Left out of this reply: budget, emergency reserve plan, risk register, refinancing and the 30/90/365-day plan (not asked). These are calculations on the figures you supplied, with nominal rates, no taxes or inflation. They are not licensed financial advice, and the choice is yours.
