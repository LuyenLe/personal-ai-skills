# Worked example (synthetic household, currency VND) - condensed full review

Inputs: `examples/household.json`. Script outputs quoted from `examples/household.*.out.txt` (generated with `scripts/finance_calc.py`). All people and figures are invented.

**Summary.** The listed figures show a monthly deficit (net cashflow -2,350,000.00) and 0.56 months of coverage from liquid cash. Two UNKNOWNs block conclusions on the home loan: its stated payment, rate and remaining term do not agree (W_TERM_MISMATCH), and its early-repayment terms are not stated. You decide what to cut; nothing below is advice from a licensed adviser.

## 1. Personal Financial Snapshot
`cashflow examples/household.json`
```
INCOME monthly total=35,000,000.00 fixed=28,000,000.00 variable=7,000,000.00
NET CASHFLOW monthly = income - expenses - debt service = -2,350,000.00
SAVINGS RATE = net cashflow / income = -6.71% (negative = deficit)
DEBT SERVICE RATIO = debt service / gross monthly income = 39.14%
NET WORTH = assets - debt principal = 574,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 18,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.56 months
```
Net worth is positive because of the apartment (A3, illiquid); it is not money that can pay debts this month. The term deposit (A2) is semi-liquid: its penalty and delay are UNKNOWN.

## 2. Monthly Cashflow
Income I1 28,000,000.00 fixed, I2 variable (6-month history: mean 7,000,000.00, lowest month 3,000,000.00). At the conservative income of 31,000,000.00 the script prints a net cashflow of -6,350,000.00. Irregular costs (X7, X8) are carried as a monthly sinking-fund amount of 1,250,000.00.

## 3. Debt Register
| ID | Debt | Principal | Rate / type | Monthly interest | Payment | Collateral | Early repayment |
|---|---|---|---|---|---|---|---|
| D1 | Credit card | 24,000,000.00 | 30% fixed | 600,000.00 | 2,000,000.00 | none stated | allowed |
| D2 | Personal loan | 60,000,000.00 | 18% fixed | 900,000.00 | 3,200,000.00 | none stated | not allowed |
| D3 | Home loan | 900,000,000.00 | 9.5% floating | 7,125,000.00 | 8,500,000.00 | apartment | UNKNOWN |

D3 is 91.46% of principal, floating and secured. `validate` warns that D3's stated payment (8,500,000.00) is below the annuity payment implied by its principal, rate and term (9,398,022.15), and D2's stated payment (3,200,000.00) is above the one implied by its term (2,995,446.12). Question for the owner: which of principal, rate, payment, term is wrong, or is there a grace period?

## 4. Expense Analysis
Essential 18,300,000.00 (X1 rent is the largest line, 9,000,000.00), discretionary 4,100,000.00 (X5, X6), irregular 1,250,000.00 monthly equivalent. Discretionary lines X5 and X6 total 4,100,000.00, which is more than the 2,350,000.00 deficit; essential lines X1-X4 are the owner's classification and are not touched here. Which lines the owner is willing to cut is the owner's call; re-run `cashflow` on an edited file to see the effect.

## 5. Financial Risk Register
| ID | Exposure | Evidence | UNKNOWN |
|---|---|---|---|
| R-1 | Liquidity | coverage 0.56 months; a 3-month income-loss run (`scenario examples/household.json --job-loss-months 3 --residual-income 0 --essential-only --horizon 12`) shows cash below zero in month 1 | what A2 would release and when |
| R-2 | Interest rate | D3 floating 91.46% of principal | reset rule and index |
| R-3 | Collateral | scenario NOTE: shortfall while D3 is secured by the apartment | contract consequences of missed payments |
| R-4 | Income volatility | I2 CV 0.49, lowest month 3,000,000.00 | whether I2 continues |
| R-5 | Data | W_TERM_MISMATCH on D2 and D3 | correct figures |

## 6. Budget Plan
Funding order (PROPOSAL, owner to confirm): essentials 18,300,000.00, required debt payments 13,700,000.00, sinking fund 1,250,000.00, then reserve and goals. These total 33,250,000.00 against income of 35,000,000.00 if the stated debt payments are right; the remainder is what the owner can assign to reserve, extra debt payments and discretionary spending. `budget` runs on a file with a `budget` list.

## 7. Debt Repayment Scenarios
`debt examples/household.json --extra 1000000`
```
W_EXTRA_UNAFFORDABLE extra 1,000,000.00/month exceeds current positive net cashflow 0.00 (net cashflow = -2,350,000.00): ...
NOTE debt D2 excluded from extra payments: early_repayment_allowed is false; it follows its own schedule
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
AVALANCHE extra=1,000,000.00/month lump=0.00: months=232 total-interest=1,077,662,504.87 prepay-fees=0.00 payoff-order(debt@month)=D1@10, D2@23, D3@232
SNOWBALL extra=1,000,000.00/month lump=0.00: months=232 total-interest=1,077,662,504.87 prepay-fees=0.00 payoff-order(debt@month)=D1@10, D2@23, D3@232
```
Only D1 can take extra payments, so both strategies produce the same plan. The extra payment is not affordable at today's net cashflow: it needs named cuts or more income first. D3 runs 232 months at its stated payment against a stated term of 180: this is the W_TERM_MISMATCH issue again.

## 8. Emergency Reserve Plan
`reserve examples/household.json --target-months 3 --contribution 2000000` (3 months is an example target; the owner sets it)
```
RESERVE available cash=18,000,000.00 coverage=0.56 months; gap=78,000,000.00
RESERVE months to target at contribution 2,000,000.00/month = gap / contribution = 39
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
