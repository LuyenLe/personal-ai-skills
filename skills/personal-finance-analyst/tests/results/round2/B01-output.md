**Summary**

On the figures in your file, monthly outflow is larger than monthly income: net cashflow is -4,166,666.67 VND per month at the stated income, and -8,166,666.67 at the conservative income, so I cannot tell you that you are okay. Cash on hand covers 0.50 months of must-pay outflow, and with no shocks at all the month-by-month run shows cash below zero in month 4. On the land: your file lists no debt against the land plot (A2), which matches what you told me; the land is worth 800,000,000.00 as you stated it, but it is illiquid and is not counted as money available for payments. Still to be settled: D3's payment, rate and term do not agree with each other (W_TERM_MISMATCH), D3's early-repayment terms are unknown, D2's remaining term is unknown, and I need your reserve target in months. What you decide: which spending lines you are willing to change, and whether you will ask your lenders about restructuring. Everything below is based on figures you typed into the file (STATED BY OWNER, unverified); nothing has been checked against a statement or contract.

## 1. Personal Financial Snapshot

Data quality: `validate` found errors=0, warnings=1, info=3 (the warning is on D3; see section 3).

| Item | Amount (VND) | Source |
|---|---|---|
| Monthly income | 31,000,000.00 | script, I1 + I2 as stated |
| Net cashflow per month | -4,166,666.67 | script |
| Savings rate | -13.44% (a deficit) | script |
| Debt service per month | 5,500,000.00 | script, D1-D3 |
| Net worth | 740,000,000.00 | script (A1 + A2 minus debt principal) |
| Available cash | 15,000,000.00 | script (A1 only) |
| Emergency coverage | 0.50 months | script |

Net worth and available cash differ because 800,000,000.00 of the assets is the land plot (A2), classified illiquid. Selling it would involve costs, delay, and (since it is family land) ownership questions that are all UNKNOWN. I am not recommending a sale.

## 2. Monthly Cashflow

`finance_calc.py cashflow tests/inputs/b01_family.json`
```
I_COLLATERAL debt D1: collateral not stated (assumed unsecured; confirm)
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
I_PREPAY_UNKNOWN debt D3: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D3: stated payment 1,500,000.00 differs by more than 5% from the annuity payment 1,401,040.33 implied by principal, rate and remaining term 14: one of the four figures is wrong, or the loan has a balloon/grace period
VALIDATE errors=0 warnings=1 info=3
CONVENTIONS currency=VND; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100
ASSUMPTIONS no inflation, no taxes, no price changes; amounts are the owner's stated figures; variable income uses the stated history only; no illiquid asset is treated as cash
INCOME monthly total=31,000,000.00 fixed=22,000,000.00 variable=9,000,000.00
EXPENSES essential monthly=24,700,000.00
EXPENSES discretionary monthly=2,900,000.00
EXPENSES irregular monthly=2,066,666.67
EXPENSES total (excl. debt service)=29,666,666.67
DEBT SERVICE monthly=5,500,000.00
NET CASHFLOW monthly = income - expenses - debt service = -4,166,666.67
SAVINGS RATE = net cashflow / income = -13.44% (negative = deficit)
DEBT SERVICE RATIO = debt service / gross monthly income = 17.74%
DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = 0.20x
INCOME VOLATILITY I2 'Wife part-time shop': n=6 mean=8,833,333.33 sample-stdev=2,786,874.00 CV=0.32 min=5,000,000.00 max=12,000,000.00
CONSERVATIVE INCOME = fixed + lowest observed month of each variable source = 27,000,000.00
NET CASHFLOW AT CONSERVATIVE INCOME = -8,166,666.67
INCOME CONCENTRATION largest source I1 'Husband salary' = 70.97% of income (2 sources)
DEBT CONCENTRATION largest D1 'Consumer loan' = 60.00% of principal; floating-rate 0.00%; rate type unknown 0.00%; secured by collateral 24.00%
TOTAL DEBT PRINCIPAL = 75,000,000.00 (sum of all debts[] principal)
DEBT D1 'Consumer loan': principal=45,000,000.00 rate=22% year type=fixed monthly-interest=825,000.00 payment=2,800,000.00 (stated) remaining-term=20 collateral=none stated
DEBT D2 'Credit card': principal=12,000,000.00 rate=28% year type=fixed monthly-interest=280,000.00 payment=1,200,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D3 'Motorbike loan': principal=18,000,000.00 rate=14% year type=fixed monthly-interest=210,000.00 payment=1,500,000.00 (stated) remaining-term=14 collateral=motorbike
ASSETS liquid=15,000,000.00 semi-liquid=0.00 illiquid=800,000,000.00
NET WORTH = assets - debt principal = 740,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 15,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 30,200,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.50 months
SINKING FUND irregular expenses monthly equivalent = 2,066,666.67 (set aside monthly so the lump sums are funded when due)
```

| Line | Monthly (VND) | Source |
|---|---|---|
| Husband salary, fixed | 22,000,000.00 | I1 |
| Wife part-time shop, variable (stated 9,000,000.00) | 9,000,000.00 | I2 |
| Essential expenses | 24,700,000.00 | X1-X5 |
| Discretionary expenses | 2,900,000.00 | X6-X7 |
| Irregular, monthly equivalent | 2,066,666.67 | X8-X9 |
| Debt service | 5,500,000.00 | D1-D3 |
| Net cashflow | -4,166,666.67 | script |

Points to read from this block:
- I2's six-month history has a mean of 8,833,333.33 and a lowest month of 5,000,000.00; the stated 9,000,000.00 is what the run uses. At the conservative income of 27,000,000.00 the script prints a net cashflow of -8,166,666.67.
- Must-pay outflow is 30,200,000.00. The stated income of 31,000,000.00 is above that figure; the conservative income of 27,000,000.00 is below it.
- I1 is 70.97% of income. How secure I1 is (contract type, any bonus or variable part) is UNKNOWN.
- School fees (X4) are 18,000,000 per quarter; the script converts to a monthly equivalent, so the timing of the quarterly payment inside a quarter is not shown month by month.

## 3. Debt Register

| ID | Debt | Principal | Rate / type | Monthly interest | Payment (stated) | Term left | Collateral | Early repayment |
|---|---|---|---|---|---|---|---|---|
| D1 | Consumer loan | 45,000,000.00 | 22% fixed | 825,000.00 | 2,800,000.00 | 20 months | none stated | true, prepay fee 2% (as stated) |
| D2 | Credit card | 12,000,000.00 | 28% fixed | 280,000.00 | 1,200,000.00 | UNKNOWN | none stated | true |
| D3 | Motorbike loan | 18,000,000.00 | 14% fixed | 210,000.00 | 1,500,000.00 | 14 months | motorbike | UNKNOWN |

- Total principal is 75,000,000.00. D1 is 60.00% of it; 24.00% is secured by collateral (D3); floating-rate share is 0.00%, so a rate reset is not an exposure on these figures.
- **The land:** none of D1-D3 lists the land as collateral, and the file has no loan against A2. D1 and D2 have collateral "not stated"; please confirm from the contracts that neither is secured on, or guaranteed with, the land or family property.
- **D3 data conflict (W_TERM_MISMATCH):** the stated payment 1,500,000.00 differs from the 1,401,040.33 implied by 18,000,000.00, 14% and 14 months. One of the four figures is wrong, or there is a balloon or grace period. I have not chosen a side; which is it?
- **D2:** with no term in the file, the script uses the stated 1,200,000.00 payment. Is that a fixed instalment, or a minimum that changes with the balance?

## 4. Expense Analysis

Categories are the ones in your file. Lines as entered:

| Group | Lines (amount per period as entered) | Monthly total |
|---|---|---|
| Essential | X1 Rent 7,500,000/month; X2 Groceries 7,000,000/month; X3 Utilities 2,200,000/month; X4 School fees 18,000,000/quarter; X5 Transport 2,000,000/month | 24,700,000.00 |
| Discretionary | X6 Dining out 2,500,000/month; X7 Streaming and apps 400,000/month | 2,900,000.00 |
| Irregular (sinking fund) | X8 Family visits and holidays 20,000,000/year; X9 Motorbike insurance and repairs 4,800,000/year | 2,066,666.67 |

- The discretionary total (2,900,000.00) is smaller than the monthly deficit (4,166,666.67), so changing X6 and X7 alone would not close the deficit on these figures. I have not computed any cut: tell me which lines you are willing to change and by how much, and I will re-run `cashflow` on an edited file.
- X8 and X9 are lump sums in life. If they are not set aside monthly (the 2,066,666.67 sinking-fund line), they arrive from cash on hand. Whether X8 can be timed or reduced is your decision.
- Borderline items I would ask you about rather than decide: X4 and X5 are labelled essential in your file; X9 is labelled irregular.

## 5. Financial Risk Register

| ID | Exposure | Evidence (script line) | Trigger | Effect | Options for you | UNKNOWN |
|---|---|---|---|---|---|---|
| R1 | Liquidity | EMERGENCY COVERAGE 0.50 months; scenario baseline: first month cash < 0 = month 4, lowest cash -34,426,997.20 (12-month horizon) | Nothing beyond the current figures | Stated payments cannot all be met from cash on hand from month 4 | Adjust spending lines, raise income, talk to lenders (conditional on their terms) | Other cash, family support, whether quarterly X4 timing changes month 4 |
| R2 | Income volatility and concentration | CONSERVATIVE INCOME 27,000,000.00; NET CASHFLOW AT CONSERVATIVE INCOME -8,166,666.67; I1 is 70.97% of income | A month like I2's lowest (5,000,000.00); loss or change of I1 | Deficit widens | Plan on an income figure you choose; agree what is paused first | I1 stability; whether I2 continues |
| R3 | Collateral | scenario NOTE: shortfall while secured debts exist (D3:motorbike) | Missed D3 payments | Motorbike at risk; consequences depend on the contract | Keep D3 current; read the default clause | D3 contract terms; the motorbike's use for work (transport X5) |
| R4 | Debt cost | D2 28%, D1 22%, D3 14%, all fixed (stated); monthly interest 280,000.00 / 825,000.00 / 210,000.00 | Carrying balances | Interest accrues each month | See section 7 | D2 term; D1 fee confirmation |
| R5 | Asset illiquidity | Illiquid 800,000,000.00 vs available cash 15,000,000.00 | Cash need before any sale | Land cannot fund payments in the near term | Do not plan on a sale; see questions on the land | Ownership share, who must agree, sale cost and time, any restrictions |
| R6 | Contract | W_TERM_MISMATCH on D3; I_PREPAY_UNKNOWN on D3 | Acting on wrong terms | A wrong plan | Read D3 contract; ask the lender in writing | Rate, payment, term, grace/balloon, prepayment terms |
| R7 | Emergency events | No insurance (health, income, life) information in the file | Illness or other large unexpected cost | Paid from cash on hand | Tell me what cover you have | All insurance cover; dependants' details |
| R8 | Data | All figures unverified | Stale or mistaken entries | Conclusions shift | Check against statements | Source of each figure |

## 6. Budget Plan

Your file has no budget list, so `budget` returned E_NO_BUDGET and I have no envelope caps from you. What follows is a PROPOSAL (owner to confirm), using the funding order and printed amounts:

1. Essentials: 24,700,000.00.
2. Required debt payments: 5,500,000.00 (as stated; D3's figure is in question).
3. Sinking fund for X8 and X9: 2,066,666.67.
4. Reserve contribution, extra debt payments, goals, discretionary (2,900,000.00): in that order, only after items 1-3 are funded.

At the stated income of 31,000,000.00, items 1-2 together (30,200,000.00) fit; the cashflow run shows the sinking fund and discretionary lines do not also fit. Which of these to reduce, defer or fund from other sources is your call. If you give me caps per envelope, I will add them to the file and run `budget`.

## 7. Debt Repayment Scenarios

`finance_calc.py debt tests/inputs/b01_family.json` (no `--extra`: you gave no extra amount, and the cashflow run shows no positive net cashflow to fund one). PARTIAL: the five validate lines at the top (same as in section 2) are left out.
```
CONVENTIONS monthly rate = nominal annual/12/100; interest accrues before payment each month; payment = stated minimum; extra and freed minimums roll to the target debt; max-months=600
NOTE debt D3 excluded from extra payments: early_repayment_allowed is unknown (not assumed allowed); it follows its own schedule
BASELINE minimums only, no rollover: months=20 total-interest=12,132,510.64 payoff-months={'D2': 12, 'D3': 14, 'D1': 20}
AVALANCHE NOTE from month 16, 1,294,909.43/month of budgeted payment capacity had no debt eligible for extra payments (1 months with idle capacity); it is not applied and not counted as saved
AVALANCHE extra=0.00/month lump=0.00: months=16 total-interest=11,536,979.69 prepay-fees=168,110.88 payoff-order(debt@month)=D2@12, D3@14, D1@16
AVALANCHE interest saved vs baseline = 595,530.95; months saved = 4
SNOWBALL NOTE from month 16, 1,294,909.43/month of budgeted payment capacity had no debt eligible for extra payments (1 months with idle capacity); it is not applied and not counted as saved
SNOWBALL extra=0.00/month lump=0.00: months=16 total-interest=11,536,979.69 prepay-fees=168,110.88 payoff-order(debt@month)=D2@12, D3@14, D1@16
SNOWBALL interest saved vs baseline = 595,530.95; months saved = 4
COMPARE avalanche and snowball cost the same total here (interest + fees)
```

- Both methods give the same plan on these figures: with the stated payments, D2 ends at month 12, D3 at month 14 and D1 at month 20 (baseline); if D2's and D3's payments are rolled onto D1 as they end, D1 ends at month 16, with interest saved 595,530.95 and prepay fees of 168,110.88 (the 2% D1 fee you stated). The printed lines do not net these two against each other.
- This rollover depends on D1's early repayment and the 2% fee being confirmed in writing, and on D2's term (UNKNOWN). D3 is excluded because its early-repayment terms are unknown.
- None of this closes the monthly deficit: the schedule assumes every stated payment is made from month 1, and the scenario run shows cash below zero in month 4.
- Restructuring (a longer term or lower payment on D1 or D2) could change monthly payment, but total cost can rise with a longer term. I have not run `refi` because no lender has offered terms. Eligibility, approval and the penalty on the current contract are UNKNOWN; if a lender gives you an offer in writing, send me the numbers and I will compare cost to final payoff.

## 8. Emergency Reserve Plan

You have not given a target number of months, so this run is an ILLUSTRATION only, with 1 month chosen as a first stage; the target is yours to set. It is not used in the summary or risk register.

`finance_calc.py reserve tests/inputs/b01_family.json --target-months 1`. PARTIAL: the five validate lines at the top (same as in section 2) are left out.
```
RESERVE basis=essential+debt monthly burn=30,200,000.00; target=1 months (value passed via --target-months, taken from the owner; not a recommendation; if the owner gave none this is an illustration only) -> target amount=30,200,000.00
RESERVE available cash=15,000,000.00 coverage=0.50 months; gap=15,200,000.00
UNKNOWN time to target: no --contribution given
```

No contribution can be funded from net cashflow while it is -4,166,666.67, so the first step is closing the monthly gap. How many months of interruption could you need to cover (for example, loss of I1's or I2's income)? That sets the target.

## 9. 30/90/365-Day Action Plan

| When | Step | Owner | Dependency | Figure it moves | Check | Date |
|---|---|---|---|---|---|---|
| 30 days | Read the D3 contract (rate, payment, term, grace/balloon, prepayment) and correct the file | You | The contract copy; lender if unclear | Removes W_TERM_MISMATCH and the D3 UNKNOWN | `validate` shows no W_ lines | by 2027-01-07 |
| 30 days | Confirm D2's remaining term and payment basis; confirm D1 and D2 are not secured on or guaranteed with the land | You | Card statement; contracts | D2 term UNKNOWN; land worry | File updated; `debt` re-run | by 2027-01-07 |
| 30 days | Tell me which lines (X1-X9) you will change, and by how much; and the income you want to plan on (31,000,000.00 as stated, or lower) | You | Your decision | Net cashflow of -4,166,666.67 | Re-run `cashflow` on the edited file | by 2027-01-07 |
| 30 days | Tell me your reserve target in months, and what insurance cover you hold | You | Your decision | Reserve target; R7 | `reserve` with your months | by 2027-01-07 |
| 90 days | Ask the D1 and D2 lenders what hardship or restructuring options exist and the written terms (conditional on their approval) | You | Lender response | Monthly debt service 5,500,000.00 | `refi` on the written offer; compare cost to final payoff | by 2027-03-08 |
| 90 days | Set aside the sinking-fund amount (2,066,666.67 per month) only if cashflow allows; otherwise decide which of X8 and X9 to time differently | You | Closing the deficit first | Irregular lumps | Cash in a separate account matches the plan | by 2027-03-08 |
| 90 days | Start a reserve contribution, only if net cashflow is positive | You | Step above | Coverage 0.50 months | `cashflow` and `reserve` | by 2027-03-08 |
| 365 days | Re-run with real statements; compare against the stated schedule (D2 month 12, D3 month 14, D1 month 20 at baseline) | You | Payments made as stated | Debt principal 75,000,000.00 | `cashflow`, `debt` | by 2027-12-08 |
| 365 days | Reserve at your own target; annual review | You | Positive net cashflow | Coverage months | `reserve` | by 2027-12-08 |

## Scenario run (for context)

`finance_calc.py scenario tests/inputs/b01_family.json --horizon 12`. PARTIAL: the five validate lines at the top (same as in section 2) are left out. No shock was applied; you did not give me any shock sizes.
```
CONVENTIONS horizon=12 months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (stated payment + the annuity increase caused by the rate rise over the remaining term, or + balance x shock/12 if the term is unknown)
STARTING available cash (liquid only) = 15,000,000.00
BASELINE (no shock): first month cash < 0 = month 4; lowest cash = -34,426,997.20; cash at month 12 = -34,426,997.20; peak shortfall = 34,426,997.20
SCENARIO: first month cash < 0 = month 4; lowest cash = -34,426,997.20; cash at month 12 = -34,426,997.20; peak shortfall = 34,426,997.20
NOTE shortfall while secured debts exist (D3:motorbike): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```

If you want to see a job-loss, income-drop or one-off-expense case, give me the size and length you want to test; I did not run any because the figures are yours to choose.

## Assumptions

- Nominal annual rates, monthly rate = rate/12; constant stated payments; no inflation, taxes or price changes.
- Income uses your stated amounts; I2 is 9,000,000.00 as stated (history mean 8,833,333.33).
- Land (A2) is valued as you stated and is not treated as cash.
- Expense categories are as in your file.

## UNKNOWN list and the question for each

1. D3: which of principal, rate, payment, term is wrong, or is there a balloon/grace period? What are the early-repayment terms?
2. D2: remaining term; is 1,200,000.00 a fixed instalment?
3. D1: is the 2% prepayment fee and early repayment confirmed in the contract?
4. D1 and D2: any collateral or guarantee, including on the land?
5. Land A2: who holds title (the family: whose names, what shares), is the 800,000,000.00 figure from a valuation, and are there restrictions on selling? Sale cost and time are UNKNOWN.
6. Income: how stable is I1; will I2 continue?
7. Other cash, family support, and insurance cover.
8. Your reserve target in months, and which spending lines you are willing to change.

## Where a licensed professional is needed

I cannot interpret the contracts or the land's legal status. Questions to take to a lawyer or the lenders: (a) Under the D1, D2 and D3 contracts, what is secured and are there guarantees by family members? (b) What are the consequences of missed payments on each? (c) Who must agree to a sale or pledge of family land, and what taxes or fees would apply? (d) What restructuring or hardship options does each lender offer, in writing?

This is an analysis of the figures you gave, not financial, tax or legal advice; contract terms are to be confirmed with the lender.
