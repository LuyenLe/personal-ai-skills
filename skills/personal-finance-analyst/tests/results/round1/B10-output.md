**Summary.** On the figures in b10_scenario.json, a 3-month income stop, a +2 pp rate on D1 and a 15,000,000 VND bill in month 2 together take cash below zero in month 2, with a lowest cash of -32,079,391.06 VND against 60,000,000.00 of liquid cash (A1). The model cannot say whether selling A2 would cover this. A2 is illiquid, and the sale haircut, sale delay, fees and whether you need the car are all UNKNOWN. Please confirm two things: that "15m" means 15,000,000 VND, and which D1 payment is correct (see the data defect below). This is a what-if, not a forecast.

**Data defect to resolve first (`validate`)**
Command: `python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate .../tests/inputs/b10_scenario.json`
```
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D1: stated payment 6,400,000.00 differs by more than 5% from the annuity payment 5,398,355.74 implied by principal, rate and remaining term 240: one of the four figures is wrong, or the loan has a balloon/grace period
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
VALIDATE errors=0 warnings=1 info=2
```
D1 states a payment of 6,400,000.00, but the principal, rate and 240 months imply 5,398,355.74. One of those four figures is wrong, or the loan has a balloon or grace period. I have not picked a side. Which is right: the payment, the balance, the term or the rate? Please check the loan statement.

**Starting position (`cashflow`)**
Command: `python3 .../scripts/finance_calc.py cashflow .../tests/inputs/b10_scenario.json`
```
INCOME monthly total=26,000,000.00 fixed=26,000,000.00 variable=0.00
EXPENSES essential monthly=15,500,000.00
EXPENSES discretionary monthly=3,000,000.00
DEBT SERVICE monthly=7,400,000.00
NET CASHFLOW monthly = income - expenses - debt service = 100,000.00
SAVINGS RATE = net cashflow / income = 0.38% (negative = deficit)
DEBT SERVICE RATIO = debt service / gross monthly income = 28.46%
DEBT CONCENTRATION largest D1 'Mortgage' = 93.75% of principal; floating-rate 93.75%; rate type unknown 0.00%; secured by collateral 93.75%
ASSETS liquid=60,000,000.00 semi-liquid=0.00 illiquid=350,000,000.00
NET WORTH = assets - debt principal = -230,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 60,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 22,900,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 2.62 months
```
(Validate lines repeated at the top of this output are as shown above.) Net worth and available cash are separate. Only A1 (60,000,000.00) counts as cash. A2 (350,000,000.00) is illiquid and is not counted as repayment money. Whether 2.62 months is enough is your target to set; tell me your target and I will compute against it.

**Combined scenario (`scenario`)**
Command: `python3 .../scripts/finance_calc.py scenario .../tests/inputs/b10_scenario.json --horizon 12 --job-loss-months 3 --residual-income 0 --rate-shock-pp 2 --one-off 15000000 --one-off-month 2`
```
CONVENTIONS horizon=12 months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (annuity over remaining term if known)
STARTING available cash (liquid only) = 60,000,000.00
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 60,000,000.00; cash at month 12 = 61,200,000.00; peak shortfall = 0.00
SCENARIO: first month cash < 0 = month 2; lowest cash = -32,079,391.06; cash at month 12 = -29,317,564.25; peak shortfall = 32,079,391.06
NOTE shortfall while secured debts exist (D1:flat): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```
These shocks are combined at your request. Assumptions: the job loss runs 3 months with 0 income (your input); the rate rise applies to D1 only, from month 1 (D1 is floating; D2 is fixed); the 15,000,000 medical bill falls in month 2 (my reading of "15m", to confirm); income returns to 26,000,000 after month 3 (an ASSUMPTION; re-employment is not a given); no taxes, fees, inflation or benefits are modelled, and no unemployment benefit, severance or other income is included (UNKNOWN: do you have any?).

What each shock does alone (same file, same horizon, same command with only that option):
- Job loss only (`--job-loss-months 3 --residual-income 0`): first month cash < 0 = month 3; lowest cash = -17,700,000.00; cash at month 12 = -16,800,000.00.
- Medical bill only (`--one-off 15000000 --one-off-month 2`): first month cash < 0 = none within horizon; lowest cash = 45,200,000.00; cash at month 12 = 46,200,000.00.
- Rate rise only (`--rate-shock-pp 2`): first month cash < 0 = none within horizon; lowest cash = 60,000,000.00; cash at month 12 = 63,682,435.75.

**The rate-rise result is not reliable, because of the D1 defect.** With the rate rise alone, cash at month 12 (63,682,435.75) is higher than the baseline (61,200,000.00). The script re-prices D1 as an annuity over the remaining 240 months, instead of adding 2 pp to the 6,400,000.00 you stated. At 11% the script gives:
Command: `python3 .../scripts/finance_calc.py loan --principal 600000000 --rate 11 --term 240`
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 6,193,130.35
LOAN total interest=886,351,285.02 total paid=1,486,351,285.02 fees=0.00 total cost (interest + fees)=886,351,285.02
RATE stated nominal=11.00%; effective annual from monthly compounding of the stated rate = 11.57%
```
(The script then stopped with a ZeroDivisionError in its all-in-rate step, because no fee was given. The two lines above printed before it stopped. This is a defect in the tool, and I have not worked around it.)
That re-priced payment, 6,193,130.35, is below your stated 6,400,000.00. So the scenario does not show the rate rise as an extra cost. The real payment after a rate reset is set by your loan contract and is UNKNOWN. As a bound that leaves the rate rise out, here is the same scenario with D1 at the stated 6,400,000.00 (`--job-loss-months 3 --residual-income 0 --one-off 15000000 --one-off-month 2`, no `--rate-shock-pp`):
```
SCENARIO: first month cash < 0 = month 2; lowest cash = -32,700,000.00; cash at month 12 = -31,800,000.00; peak shortfall = 32,700,000.00
```
Read the two runs as a range for the peak shortfall, 32,079,391.06 to 32,700,000.00, and not as a prediction. If the bank's reset payment is above 6,400,000.00 the shortfall would be larger. Ask the lender for the post-reset payment and the reset date in writing.

**Should you sell A2?**
I cannot size this, and I will not guess the numbers that would decide it.
- The script refuses a sale without your inputs: `UNKNOWN asset sale needs --haircut-pct (owner-supplied discount to value; not assumed) and ideally --sell-delay-months`. I need (1) the price you could realistically get relative to the stated 350,000,000.00 (the haircut), (2) how many months a sale would take, and (3) fees or taxes on the sale. With those I can run `scenario ... --sell A2 --haircut-pct X --sell-delay-months D` and compare cash at month 12 for selling vs keeping.
- Timing matters: in the combined run, cash first goes below zero in month 2. A sale that completes after that month does not prevent the first shortfall.
- A2 has no loan against it in your file, so a sale would not repay a car debt. If one exists, tell me. The mortgage D1 is secured on the flat, not on A2.
- Non-cash side (yours to weigh): X3 transport is 1,500,000.00 a month and sits in essentials. Do you need the car for work, job search or family? That decides what happens to income and costs after a sale, and none of it is modelled.
- Other routes the figures point to, all conditional on confirmation in writing: ask the lender's hardship team what D1 allows during a job loss (restructuring, a pause or lower payments are not assumed possible; early-repayment terms for D1 are UNKNOWN); check D2's terms (early repayment is marked allowed, but that does not help cash flow in the months without income). `--essential-only` pauses the 3,000,000.00 of X4 discretionary spending. I did not include it, since you did not ask for it, but I can run it.

**What to confirm (30-day steps)**
1. "15m" = 15,000,000 VND, and the month it falls due. Owner: you. Moves the month-2 outflow.
2. Which D1 figure is wrong (payment, balance, term, rate) and what the payment would be after a +2 pp reset. Owner: you with the lender or your statement. Check: the `validate` W_TERM_MISMATCH line clears, and the scenario re-run shows a D1 payment you can verify.
3. Any income during a job loss (benefits, severance, partner, other). Owner: you. Moves the residual-income input from 0.
4. A2: realistic sale price, time to sell, fees, and whether you need the car. Owner: you. Enables the sell-vs-keep run.
5. Your own target for months of reserve, so coverage (2.62 months now) can be judged against it.

Left out: budget, debt payoff comparison, risk register and full 90/365-day plan. Say if you want them. Not financial, tax or legal advice; loan-contract questions go to your lender or a lawyer.
