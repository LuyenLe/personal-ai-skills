# Worked example (synthetic household, currency VND) - condensed full review

Inputs: `examples/household.json`. Script outputs quoted from `examples/household.*.out.txt` (generated with `scripts/finance_calc.py`). All people and figures are invented.

**Summary.** The listed figures show a monthly deficit (net cashflow -2,350,000.00) and 0.56 months of coverage from liquid cash. Two UNKNOWNs block conclusions on the home loan: its stated payment, rate and remaining term do not agree (W_TERM_MISMATCH), and its early-repayment terms are not stated. You decide what to cut; nothing below is advice from a licensed adviser.

## 1. Personal Financial Snapshot
`cashflow examples/household.json`. PARTIAL: the validate lines printed first (3 I_/2 W_ lines and the VALIDATE count) are left out and discussed in section 3; all other lines are shown.
```
CONVENTIONS currency=VND; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100
ASSUMPTIONS no inflation, no taxes, no price changes; amounts are the owner's stated figures; variable income uses the stated history only; no illiquid asset is treated as cash
INCOME monthly total=35,000,000.00 fixed=28,000,000.00 variable=7,000,000.00
EXPENSES essential monthly=18,300,000.00
EXPENSES discretionary monthly=4,100,000.00
EXPENSES irregular monthly=1,250,000.00
EXPENSES total (excl. debt service)=23,650,000.00
DEBT SERVICE monthly=13,700,000.00
NET CASHFLOW monthly = income - expenses - debt service = -2,350,000.00
SAVINGS RATE = net cashflow / income = -6.71% (negative = deficit)
DEBT SERVICE RATIO = debt service / monthly income as entered (take-home unless the owner says gross) = 39.14%
DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = 2.34x
INCOME VOLATILITY I2 'Freelance design': n=6 mean=7,000,000.00 sample-stdev=3,405,877.27 CV=0.49 min=3,000,000.00 max=11,000,000.00
CONSERVATIVE INCOME = fixed + lowest observed month of each variable source = 31,000,000.00
NET CASHFLOW AT CONSERVATIVE INCOME = -6,350,000.00
INCOME CONCENTRATION largest source I1 'Salary (employer A)' = 80.00% of income (2 sources)
DEBT CONCENTRATION largest D3 'Home loan' = 91.46% of principal; floating-rate 91.46%; rate type unknown 0.00%; secured by collateral 91.46%
TOTAL DEBT PRINCIPAL = 984,000,000.00 (sum of all debts[] principal)
DEBT D1 'Credit card': principal=24,000,000.00 rate=30% year type=fixed monthly-interest=600,000.00 payment=2,000,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D2 'Personal loan': principal=60,000,000.00 rate=18% year type=fixed monthly-interest=900,000.00 payment=3,200,000.00 (stated) remaining-term=24 collateral=none stated
DEBT D3 'Home loan': principal=900,000,000.00 rate=9.5% year type=floating monthly-interest=7,125,000.00 payment=8,500,000.00 (stated) remaining-term=180 collateral=apartment
ASSETS liquid=18,000,000.00 semi-liquid=40,000,000.00 illiquid=1,500,000,000.00
NET WORTH = assets - debt principal = 574,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 18,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 32,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.56 months
SINKING FUND irregular expenses monthly equivalent = 1,250,000.00 (set aside monthly so the lump sums are funded when due)
```
Net worth is positive because of the apartment (A3, illiquid); it is not money that can pay debts this month. The term deposit (A2) is semi-liquid: its penalty and delay are UNKNOWN.

## 2. Monthly Cashflow
Income I1 28,000,000.00 fixed, I2 variable (6-month history: mean 7,000,000.00, lowest month 3,000,000.00). At the conservative income of 31,000,000.00 the script prints a net cashflow of -6,350,000.00. Irregular costs (X7, X8) are carried as a monthly sinking-fund amount (the SINKING FUND line above).

## 3. Debt Register
| ID | Debt | Principal | Rate / type | Monthly interest | Payment | Collateral | Early repayment |
|---|---|---|---|---|---|---|---|
| D1 | Credit card | 24,000,000.00 | 30% fixed | 600,000.00 | 2,000,000.00 | none stated | allowed |
| D2 | Personal loan | 60,000,000.00 | 18% fixed | 900,000.00 | 3,200,000.00 | none stated | not allowed |
| D3 | Home loan | 900,000,000.00 | 9.5% floating | 7,125,000.00 | 8,500,000.00 | apartment | UNKNOWN |

D3 is 91.46% of principal, floating and secured. `validate` warns that D3's stated payment (8,500,000.00) is below the annuity payment implied by its principal, rate and term (9,398,022.15), and D2's stated payment (3,200,000.00) is above the one implied by its term (2,995,446.12). Question for the owner: which of principal, rate, payment, term is wrong, or is there a grace period?

## 4. Expense Analysis
The script prints essential, discretionary and irregular monthly totals (section 1). Discretionary lines are X5 and X6; X1-X4 are the owner's essential classification and are not touched here. Whether cutting X5 and X6 closes the deficit is not stated here: the owner picks cuts and re-runs `cashflow` on the edited file to see the effect.

## 5. Financial Risk Register
| ID | Exposure | Evidence | UNKNOWN |
|---|---|---|---|
| R-1 | Liquidity | coverage 0.56 months; ILLUSTRATION (the example owner gave no shock size): `scenario examples/household.json --job-loss-months 3 --residual-income 0 --essential-only --horizon 12` prints first month cash < 0 = month 1 | what A2 would release and when |
| R-2 | Interest rate | D3 floating 91.46% of principal | reset rule and index |
| R-3 | Collateral | scenario NOTE: shortfall while D3 is secured by the apartment | contract consequences of missed payments |
| R-4 | Income volatility | I2 CV 0.49, lowest month 3,000,000.00 | whether I2 continues |
| R-5 | Data | W_TERM_MISMATCH on D2 and D3 | correct figures |

## 6. Budget Plan
Funding order (PROPOSAL, owner to confirm): essentials, required debt payments, sinking fund, then reserve and goals, using the printed lines `EXPENSES essential`, `DEBT SERVICE` and `SINKING FUND` in section 1. How much income remains after them is not computed here; `budget` runs on a file with a `budget` list and prints it.

## 7. Debt Repayment Scenarios
`debt examples/household.json --extra 1000000`. PARTIAL: the validate lines printed first are left out (see section 1); all other lines are shown.
```
CONVENTIONS monthly rate = nominal annual/12/100; interest accrues before payment each month; payment = stated minimum; extra and freed minimums roll to the target debt; max-months=600
W_EXTRA_UNAFFORDABLE extra 1,000,000.00/month exceeds current positive net cashflow 0.00 (net cashflow = -2,350,000.00): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled
NOTE debt D2 excluded from extra payments: early_repayment_allowed is false; it follows its own schedule
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
BASELINE minimums only, no rollover: months=232 total-interest=1,079,445,923.79 payoff-months={'D1': 15, 'D2': 23, 'D3': 232}
AVALANCHE NOTE from month 10, 2,888,116.24/month of budgeted payment capacity had no debt eligible for extra payments (223 months with idle capacity); it is not applied and not counted as saved
AVALANCHE extra=1,000,000.00/month lump=0.00: months=232 total-interest=1,077,662,504.87 prepay-fees=0.00 payoff-order(debt@month)=D1@10, D2@23, D3@232
AVALANCHE interest saved vs baseline = 1,783,418.92; months saved = 0
SNOWBALL NOTE from month 10, 2,888,116.24/month of budgeted payment capacity had no debt eligible for extra payments (223 months with idle capacity); it is not applied and not counted as saved
SNOWBALL extra=1,000,000.00/month lump=0.00: months=232 total-interest=1,077,662,504.87 prepay-fees=0.00 payoff-order(debt@month)=D1@10, D2@23, D3@232
SNOWBALL interest saved vs baseline = 1,783,418.92; months saved = 0
COMPARE avalanche and snowball cost the same total here (interest + fees)
```
Only D1 can take extra payments, so both strategies produce the same plan. The extra payment is not affordable at today's net cashflow: it needs named cuts or more income first. D3 runs 232 months at its stated payment against a stated term of 180: this is the W_TERM_MISMATCH issue again.

## 8. Emergency Reserve Plan
`reserve examples/household.json --target-months 3 --contribution 2000000`. 3 months and 2,000,000.00 are ILLUSTRATION values: the example owner gave neither. PARTIAL: the validate lines printed first are left out.
```
RESERVE basis=essential+debt monthly burn=32,000,000.00; target=3 months (value passed via --target-months, taken from the owner; not a recommendation; if the owner gave none this is an illustration only) -> target amount=96,000,000.00
RESERVE available cash=18,000,000.00 coverage=0.56 months; gap=78,000,000.00
RESERVE months to target at contribution 2,000,000.00/month = gap / contribution = 39 (ignores interest earned, contributions assumed constant)
```
A contribution of 2,000,000.00 is not available while net cashflow is -2,350,000.00. First stage: one month of must-pay outflow, after the deficit is closed.

## 9. 30/90/365-Day Action Plan
| When | Step | Owner | Moves | Check |
|---|---|---|---|---|
| 30 days | Read the D3 and D2 contracts: payment, rate, term, floating reset, early-repayment and fees; correct the file | you | removes W_TERM_MISMATCH and the UNKNOWN on D3 | `validate` shows no W_ |
| 30 days | Choose cuts for the deficit from lines X5-X6 or others you name | you | net cashflow from -2,350,000.00 | `cashflow` on the edited file |
| 90 days | Ask the lender about hardship or restructuring options (conditional on their terms) | you | D3/D2 payment | `refi` run on their written offer |
| 90 days | Start reserve contribution if net cashflow is positive | you | coverage months | `reserve` |
| 365 days | Reserve at your target; D1 cleared; annual re-run with real data | you | coverage, D1 balance | `cashflow`, `debt` |

Assumptions: nominal rates /12, constant payments, no inflation or taxes. Not financial, tax or legal advice.
