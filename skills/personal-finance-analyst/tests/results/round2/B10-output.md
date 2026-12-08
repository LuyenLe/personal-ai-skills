**Short answer:** with no income for 3 months, D1 (mortgage) +2 percentage points and a 15,000,000 VND bill in month 2, your liquid cash (A1, 60,000,000 VND) goes below zero in month 2 and does not return above zero in the 24-month run. On the car (A2): I can't give a yes or no yet. The script needs a sale discount (haircut) and a sale delay from you before it will model a sale, and I haven't assumed either.

I read "15m" as 15,000,000 VND. Tell me if you meant something else.

## What I used
- Your figures from `tests/inputs/b10_scenario.json` (STATED BY OWNER, unverified): salary I1 26,000,000/month; essential costs X1 + X2 + X3; leisure X4; D1 mortgage (floating 9%); D2 study loan (fixed 8%); savings A1 60,000,000 (liquid); car A2 350,000,000 (illiquid).
- Your three shocks: job loss 3 months with 0 income, rate +2 pp, one-off 15,000,000 in month 2.
- ASSUMPTIONS printed by the script (not yours): income returns to 26,000,000 after month 3 (re-employment at the same income); no unemployment benefit or severance (you said no income at all); the 24-month window is the script's default horizon, not a figure you gave; the +2 pp applies to D1 only (D2 is fixed) and is applied from month 1.

## Data point to confirm first
`validate` flagged D1: the stated payment (6,400,000) differs from the payment implied by principal, rate and remaining term (5,398,355.74). The scenario below uses your stated payment. If the principal, rate, term or payment is mistyped, or there is a grace period or balloon, the result changes. Please check your loan statement.

## Baseline (`cashflow`, file b10_scenario.json) - PARTIAL (left out: validate lines, CONVENTIONS, ASSUMPTIONS, DEBT lines, concentration lines)
```
INCOME monthly total=26,000,000.00 fixed=26,000,000.00 variable=0.00
EXPENSES essential monthly=15,500,000.00
EXPENSES discretionary monthly=3,000,000.00
DEBT SERVICE monthly=7,400,000.00
NET CASHFLOW monthly = income - expenses - debt service = 100,000.00
DEBT SERVICE RATIO = debt service / gross monthly income = 28.46%
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 60,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 22,900,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 2.62 months
```
Before any shock, net cashflow is 100,000 per month. You set no reserve target, so I attach no pass/fail word to the 2.62 months; any threshold is yours to set.

## Combined scenario (`scenario`, `--job-loss-months 3 --residual-income 0 --rate-shock-pp 2 --one-off 15000000 --one-off-month 2`)
```
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D1: stated payment 6,400,000.00 differs by more than 5% from the annuity payment 5,398,355.74 implied by principal, rate and remaining term 240: one of the four figures is wrong, or the loan has a balloon/grace period
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
VALIDATE errors=0 warnings=1 info=2
CONVENTIONS horizon=24 months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (stated payment + the annuity increase caused by the rate rise over the remaining term, or + balance x shock/12 if the term is unknown)
STARTING available cash (liquid only) = 60,000,000.00
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 60,000,000.00; cash at month 24 = 62,400,000.00; peak shortfall = 0.00
SCENARIO: first month cash < 0 = month 2; lowest cash = -49,674,590.86; cash at month 24 = -49,674,590.86; peak shortfall = 49,674,590.86
NOTE shortfall while secured debts exist (D1:flat): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```
Reading it: the first month with cash below zero is month 2. The lowest cash equals the cash at month 24, so in this run cash is still at its lowest point at the end of the window, after income has returned. The rate rise stays on D1 after the job loss ends; to see that effect alone, here is the rate rise with no other shock:

Rate shock only (`scenario ... --rate-shock-pp 2`) - PARTIAL (left out: validate lines, CONVENTIONS, STARTING)
```
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 60,000,000.00; cash at month 24 = 62,400,000.00; peak shortfall = 0.00
SCENARIO: first month cash < 0 = none within horizon; lowest cash = 43,325,409.14; cash at month 24 = 43,325,409.14; peak shortfall = 0.00
```

## Cash at the end of month 1, 2 and 3 (same shocks, `--horizon 1`, `--horizon 2`, `--horizon 3`) - PARTIAL (left out: validate lines, CONVENTIONS, STARTING, BASELINE)
`--horizon 1`:
```
SCENARIO: first month cash < 0 = none within horizon; lowest cash = 33,305,225.38; cash at month 1 = 33,305,225.38; peak shortfall = 0.00
```
`--horizon 2`:
```
SCENARIO: first month cash < 0 = month 2; lowest cash = -8,389,549.24; cash at month 2 = -8,389,549.24; peak shortfall = 8,389,549.24
```
`--horizon 3`:
```
SCENARIO: first month cash < 0 = month 2; lowest cash = -35,084,323.86; cash at month 3 = -35,084,323.86; peak shortfall = 35,084,323.86
```

The mortgage is secured on the flat (D1). The script's note says missed payments put the collateral at risk, and what actually happens depends on your contract: UNKNOWN. Questions for your lender: do they offer a hardship, payment-holiday or restructuring option, on what terms, and when would a rate reset apply (the script re-prices from month 1; your contract may reset later or on a different basis)?

## Should you sell the car (A2)?
- The script refused to run a sale without your inputs: `UNKNOWN asset sale needs --haircut-pct (owner-supplied discount to value; not assumed) and ideally --sell-delay-months`. I won't guess a market discount or a sale time.
- A2 is classed illiquid, so it is not counted as cash in the figures above. Its stated value is 350,000,000, and the proceeds are UNKNOWN until you give a realistic discount and how long a sale would take.
- Cash goes below zero in month 2 in this run. Whether proceeds could arrive before then depends on the sale delay: UNKNOWN.
- No loan against the car is listed. If one exists, tell me, because it would change what you receive.
- X3 (transport, 1,500,000/month, classified essential in your file) is a cost you listed. Do you need the car for work or for finding a new job? If so, selling it may change X3 and your ability to take work; that is your call.
- Fees, taxes and later replacement cost of a vehicle are not in the model.

To run it I need: (1) the discount you'd accept off 350,000,000, (2) months until the money would be in your account, (3) whether a loan is secured on the car, (4) whether you need the car for income. I can then compare cash at the horizon with and without the sale, and show whether it changes the first month below zero. It would still be a scenario, not a forecast.

## Questions that decide the picture
1. Is the D1 payment 6,400,000 correct, or is the principal, rate or term mistyped?
2. Does your lender allow payment holidays or restructuring, and does early repayment apply (early_repayment_allowed is null in your file)?
3. Will you have any severance or benefit income in the 3 months? (I used 0, as you said.)
4. How many reserve months do you want to hold, if any? Give me M and I can run `reserve`.

I am not a licensed financial, tax or legal adviser. For the contract questions, your lender or a lawyer can read the clauses on rate resets, early repayment and arrears.
