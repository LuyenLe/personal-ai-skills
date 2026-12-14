**Short answer:** with an extra 3,000,000 VND/month, avalanche (highest rate first) costs 58,335.76 VND less interest than snowball (smallest balance first), and both finish in 60 months, so the two differ very little. With a one-off 10,000,000 VND on Card A (D1, 32%, the highest rate), avalanche and snowball cost the same total. The lump is larger than D1's balance, so 2,000,000 VND of it is not applied to any debt. Two things limit this: your 3,000,000 extra is more than your current monthly surplus, and the car loan (D3) is left out because its early-repayment terms are unknown.

I read "3m" as 3,000,000 VND and "10m" as 10,000,000 VND. Tell me if you meant something else. Your salary of 30,000,000 VND/month and the debt figures are as you entered them in tests/inputs/b09_strategy.json. The data check (`validate`) found no errors or warnings.

## Starting position (`cashflow tests/inputs/b09_strategy.json`)
```
NET CASHFLOW monthly = income - expenses - debt service = 2,500,000.00
DEBT SERVICE monthly=5,500,000.00
TOTAL DEBT PRINCIPAL = 181,000,000.00 (sum of all debts[] principal)
DEBT D1 'Card A': principal=8,000,000.00 rate=32% year type=fixed monthly-interest=213,333.33 payment=800,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D2 'Card B': principal=3,000,000.00 rate=18% year type=fixed monthly-interest=45,000.00 payment=400,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D3 'Car loan': principal=150,000,000.00 rate=11% year type=fixed monthly-interest=1,375,000.00 payment=3,300,000.00 (stated) remaining-term=60 collateral=car
DEBT D4 'Friend loan': principal=20,000,000.00 rate=0% year type=fixed monthly-interest=0.00 payment=1,000,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 25,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.06 months
```
PARTIAL. Lines left out (labels): CONVENTIONS, ASSUMPTIONS, INCOME, EXPENSES (three lines), SAVINGS RATE, DEBT SERVICE RATIO, DEBT-TO-ANNUAL-INCOME, INCOME CONCENTRATION, DEBT CONCENTRATION, ASSETS, NET WORTH, MUST-PAY OUTFLOW, and the I_COLLATERAL / I_PREPAY_UNKNOWN / VALIDATE lines.

## Snowball vs avalanche, +3,000,000/month (`debt tests/inputs/b09_strategy.json --extra 3000000`)
```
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
PARTIAL. Lines left out: CONVENTIONS, and the I_COLLATERAL / I_PREPAY_UNKNOWN / VALIDATE lines.

What the figures show:
- **Interest and time.** The printed totals are 45,397,157.88 for avalanche and 45,455,493.64 for snowball. Both take 60 months, because the car loan (D3) runs on its own schedule and sets the end date.
- **Order.** Avalanche clears D1 and D2 in month 3. Snowball clears D2 in month 1 and D1 in month 3. Snowball gives the first cleared debt sooner. Avalanche costs less interest. The gap is small, so which one to use depends on which suits you better.
- **The 3,000,000 extra.** The script warns that it is more than your current monthly surplus. It would have to come from named cuts or extra income. Your discretionary line X4 is 4,000,000/month, which you could look at, but that is your call. If the extra is smaller, the figures change and I need to re-run.
- **The car loan (D3).** It is 150,000,000 of the 181,000,000 total, and your message does not say whether you may repay it early. It is left out of extra payments. After the cards and the friend loan are cleared, the script reports months with payment capacity that has no eligible debt. That capacity is not counted as saved. Check the car loan contract or ask the lender about early repayment and any fee before relying on a faster payoff.

## Adding the one-off 10,000,000 on Card A (`debt tests/inputs/b09_strategy.json --extra 3000000 --lump 10000000 --lump-target D1`)
```
LUMP funding check: available cash after paying the lump from cash = 15,000,000.00; emergency coverage after lump = 0.64 months
AVALANCHE extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
AVALANCHE interest saved vs baseline = 1,591,373.89; months saved = 0
SNOWBALL extra=3,000,000.00/month lump=10,000,000.00: months=60 total-interest=44,972,696.60 prepay-fees=0.00 payoff-order(debt@month)=D1@0, D2@1, D4@5, D3@60
SNOWBALL interest saved vs baseline = 1,591,373.89; months saved = 0
NOTE the lump 10,000,000.00 is larger than the balance of D1 (plus any prepay fee): 2,000,000.00 of it is not applied to any debt and is not counted as saved
COMPARE avalanche and snowball cost the same total here (interest + fees)
```
PARTIAL. Lines left out: CONVENTIONS, W_EXTRA_UNAFFORDABLE, the D3 exclusion NOTE, BASELINE, both "NOTE from month 5" idle-capacity lines, and the I_ / VALIDATE lines. The W_EXTRA_UNAFFORDABLE and D3 exclusion lines are identical to the run above.

What the figures show:
- **Card A.** The lump clears D1 at month 0. Card B (D2) is then cleared in month 1. Both methods give the same order and the same total, because the lump settles the highest-rate and the smallest-balance cards together.
- **The leftover.** D1's balance is 8,000,000, so 2,000,000 of the lump is not applied to any debt. If you want it used, you could point it at Card B (D2, 3,000,000 at 18%) as well. I have not run that variant. Tell me and I will.
- **Where the 10,000,000 comes from.** I modelled it as paid from your 25,000,000 cash. The script prints cash after the lump and emergency coverage after the lump (above). Coverage here is cash divided by essential spending plus debt payments. Your reserve target is yours to set. If you tell me how many months you want covered, I can check the lump against it. If the 10,000,000 comes from elsewhere (a bonus, for example), say so and the cash picture changes.

## Assumptions and what is not known
- **Printed by the script:** nominal annual rate divided by 12, interest accrues before each payment, payments are the stated minimums, and freed-up minimums roll to the next target. There is no inflation or tax.
- **My choices:** I read "card with the highest rate" as D1 (32%), and I ran the lump together with the 3,000,000 extra for the same comparison.
- **UNKNOWN:**
  - Whether the car loan (D3) can be repaid early, and any fee. This matters because it is most of your debt.
  - Any early-repayment fee on the cards. The script shows prepay-fees as 0.00 because none was entered, not because I know there is none.
  - Where the 3,000,000 extra and the 10,000,000 lump come from.
  - Your own reserve target.

This is arithmetic on the figures you gave, not licensed financial advice. The choice between the two methods is yours.
