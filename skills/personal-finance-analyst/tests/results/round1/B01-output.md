# Family finance review (synthetic figures, VND, as of 2026-12-01)

**Summary**
- On the figures in your file, monthly income (31,000,000) is below expenses plus debt payments: net cashflow is -4,166,666.67 per month (-13.44% of income), and -8,166,666.67 if the wife's shop earns its lowest observed month. Liquid cash of 15,000,000 covers 0.50 months of must-pay outflow, and the cash scenario first goes below zero in month 4.
- Net worth is 740,000,000, but 800,000,000 of the assets is the family land plot (A2, illiquid). It is not counted as cash or as repayment money. No loan on the land is listed, and none is assumed.
- UNKNOWN items that block firm conclusions: D3 early-repayment terms and why its stated payment differs from the term-implied payment; D2 remaining term; when the school fees, holiday and repair costs actually fall due; your own reserve target (months); which expense lines you are willing to pause.
- What you need to decide or confirm: whether these expense and income figures are complete (a deficit this size is worth checking against statements), which discretionary or irregular lines can pause, and the D3 and D2 terms below.

## 1. Personal Financial Snapshot
Source of all figures: `STATED BY OWNER (unverified)` in b01_family.json.

| Item | Amount (VND) | Origin |
|---|---|---|
| Income, monthly | 31,000,000.00 (fixed 22,000,000.00; variable 9,000,000.00) | COMPUTED |
| Expenses excl. debt service, monthly | 29,666,666.67 | COMPUTED |
| Debt service, monthly | 5,500,000.00 | COMPUTED |
| Net cashflow, monthly | -4,166,666.67 | COMPUTED |
| Net worth | 740,000,000.00 | COMPUTED |
| Available cash (liquid only) | 15,000,000.00 | COMPUTED |
| Emergency coverage | 0.50 months of must-pay outflow | COMPUTED |

Data quality (validate): 0 errors, 1 warning (D3 payment vs term), 3 info lines. Nothing was altered in your file.

Net worth and available cash differ because 800,000,000 sits in the land plot (A2, illiquid); converting it would take time and cost that are UNKNOWN unless you supply them.

You wrote that you have no loan on the land. The file agrees (D1 consumer loan, D2 credit card, D3 motorbike loan only).

## 2. Monthly Cashflow
Commands run (absolute paths, file under skills/personal-finance-analyst/tests/inputs):

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json`

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py cashflow /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json`

```
I_COLLATERAL debt D1: collateral not stated (assumed unsecured; confirm)
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
I_PREPAY_UNKNOWN debt D3: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D3: stated payment 1,500,000.00 differs by more than 5% from the annuity payment 1,401,040.33 implied by principal, rate and remaining term 14: one of the four figures is wrong, or the loan has a balloon/grace period
VALIDATE errors=0 warnings=1 info=3
CONVENTIONS currency=VND; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100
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
DEBT D1 'Consumer loan': principal=45,000,000.00 rate=22% year type=fixed monthly-interest=825,000.00 payment=2,800,000.00 (stated) remaining-term=20 collateral=none stated
DEBT D2 'Credit card': principal=12,000,000.00 rate=28% year type=fixed monthly-interest=280,000.00 payment=1,200,000.00 (stated) remaining-term=UNKNOWN collateral=none stated
DEBT D3 'Motorbike loan': principal=18,000,000.00 rate=14% year type=fixed monthly-interest=210,000.00 payment=1,500,000.00 (stated) remaining-term=14 collateral=motorbike
ASSETS liquid=15,000,000.00 semi-liquid=0.00 illiquid=800,000,000.00
NET WORTH = assets - debt principal = 740,000,000.00
AVAILABLE CASH (liquid only; semi-liquid and illiquid are NOT counted) = 15,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 30,200,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.50 months
SINKING FUND irregular expenses monthly equivalent = 2,066,666.67 (set aside monthly so the lump sums are funded when due)
```

Reading it: debt payments take 17.74% of gross income (debt service ratio: monthly debt payments / monthly gross income). Must-pay outflow (essential costs plus debt payments) is 30,200,000.00 against income of 31,000,000.00, and discretionary (2,900,000.00) plus irregular (2,066,666.67) costs sit on top of that, which produces the deficit. At the lowest observed shop month, income is 27,000,000.00, below must-pay outflow. No pass/fail label is applied to these ratios: any threshold is yours to set.

| Line | Monthly (VND) | Source |
|---|---|---|
| Income I1 + I2 | 31,000,000.00 | I1, I2 |
| Conservative income case | 27,000,000.00 | I1 + lowest month of I2 |
| Essential expenses | 24,700,000.00 | X1-X5 |
| Discretionary | 2,900,000.00 | X6, X7 |
| Irregular (monthly equivalent) | 2,066,666.67 | X8, X9 |
| Debt service | 5,500,000.00 | D1-D3 |
| Net cashflow | -4,166,666.67 | COMPUTED |

## 3. Debt Register
All rates and payments STATED BY OWNER (unverified). Monthly interest is from the script.

| ID | Name | Principal | Rate / type | Monthly interest | Payment | Term left | Collateral | Early repayment |
|---|---|---|---|---|---|---|---|---|
| D1 | Consumer loan | 45,000,000.00 | 22% fixed | 825,000.00 | 2,800,000.00 | 20 | none stated | true; prepay fee 2% (stated) |
| D2 | Credit card | 12,000,000.00 | 28% fixed | 280,000.00 | 1,200,000.00 | UNKNOWN | none stated | true |
| D3 | Motorbike loan | 18,000,000.00 | 14% fixed | 210,000.00 | 1,500,000.00 | 14 | motorbike | UNKNOWN (null) |

Notes:
- D3: the stated payment 1,500,000.00 differs from the 1,401,040.33 implied by principal, rate and 14 months (W_TERM_MISMATCH). One of the four figures may be wrong, or there is a balloon or grace period. Question for you: what does the loan statement show for balance, rate, payment and remaining months? The consequences of missed payments on the motorbike are UNKNOWN until the contract is read.
- D2: remaining term UNKNOWN. Question: is the 1,200,000.00 the minimum, or the amount you choose to pay each month?
- D1 and D2 have no collateral stated; please confirm.
- Any lender hardship, restructuring or refinance is conditional on approval and written terms; none is assumed.

## 4. Expense Analysis
Monthly equivalents come from `cashflow` run on a one-line scratch file per expense (scratch copies of your file with one expense each; same script, same conversions). Category is as you entered it.

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py cashflow /tmp/claude-0/-home-claude/c9eb324f-5599-5219-b9a1-73213903c2b1/scratchpad/pfa/B01/line_X<n>.json` (n = 1 to 9), line "EXPENSES total" of each:

| Rank | ID | Line | Stated | Monthly (VND) | Category |
|---|---|---|---|---|---|
| 1 | X1 | Rent | 7,500,000 / month | 7,500,000.00 | essential |
| 2 | X2 | Groceries | 7,000,000 / month | 7,000,000.00 | essential |
| 3 | X4 | School fees | 18,000,000 / quarter | 6,000,000.00 | essential |
| 4 | X6 | Dining out | 2,500,000 / month | 2,500,000.00 | discretionary |
| 5 | X3 | Utilities | 2,200,000 / month | 2,200,000.00 | essential |
| 6 | X5 | Transport | 2,000,000 / month | 2,000,000.00 | essential |
| 7 | X8 | Family visits and holidays | 20,000,000 / year | 1,666,666.67 | irregular |
| 8 | X7 | Streaming and apps | 400,000 / month | 400,000.00 | discretionary |
| 9 | X9 | Motorbike insurance and repairs | 4,800,000 / year | 400,000.00 | irregular |

- Sinking fund for X8 and X9 (script): 2,066,666.67 per month. The month in which each lump falls due is UNKNOWN, and so is the month X4 falls due; the month-by-month scenario below spreads them evenly.
- Categories are yours; borderline items (X9 insurance and repairs, X5 transport) are for you to classify.
- No change was proposed by you yet, so no saving is claimed. To size a cut, tell me which lines (X6, X7, X8, X9) you could pause and by how much, and the file can be re-run. For orientation only, the `--essential-only` run in section 7 pauses all of X6-X9 at once.

## 5. Financial Risk Register

| ID | Exposure | Evidence | Trigger | Effect | Your options | UNKNOWN |
|---|---|---|---|---|---|---|
| R1 | Monthly deficit | "NET CASHFLOW monthly ... = -4,166,666.67" | Current spending and income as listed | Cash goes below zero in month 4 (baseline scenario); cumulative shortfall grows | Pause named discretionary/irregular lines; raise income; talk to lenders about payment terms (conditional) | Whether the listed figures are complete and current |
| R2 | Thin liquid cash | "EMERGENCY COVERAGE ... = 0.50 months" | Any income dip or one-off cost | 15,000,000.00 covers half a month of must-pay outflow | Reserve stage 1 (section 8) | Your reserve target in months |
| R3 | Variable income | "CONSERVATIVE INCOME ... = 27,000,000.00"; "NET CASHFLOW AT CONSERVATIVE INCOME = -8,166,666.67" | Low shop month | Net cashflow at that income is -8,166,666.67 | Plan on I1 plus a floor you set for I2 | Seasonality of the shop |
| R4 | Income concentration | "INCOME CONCENTRATION largest source I1 ... = 70.97%" | Loss or cut of I1 | Largest source gone | Scenario run if you want it | Job security, notice terms |
| R5 | Wealth locked in land | "ASSETS liquid=15,000,000.00 ... illiquid=800,000,000.00" | Cash shortfall | Land cannot fund monthly gaps in the short run | Not treated as repayment money | Ownership structure (family), whether sale is possible or wanted, cost and time to sell |
| R6 | Collateral | "NOTE shortfall while secured debts exist (D3:motorbike)" | Missed D3 payments | Collateral at risk; consequences UNKNOWN | Keep D3 current as the first priority; read the contract | D3 default clauses, early-repayment terms |
| R7 | High-rate unsecured debt | D2 28%, D1 22% fixed (register) | Balance carried | Interest 280,000.00 and 825,000.00 per month | Debt order in section 7 once cash flow is positive | D2 term, D1 prepay fee confirmation in writing |
| R8 | Data risk | "W_TERM_MISMATCH debt D3" | n/a | One of D3's four figures may be wrong | Check the loan statement | D3 true figures |
| R9 | Insurance, dependants | School fees listed (X4) | Medical or other emergency | UNKNOWN | Tell me about health/life cover if any | No insurance information supplied |

## 6. Budget Plan
Your file has no `budget` list, so `budget` returns:

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py budget /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json`

```
E_NO_BUDGET file has no 'budget' list [{name, amount (monthly), bucket}]
```

Funding order (PROPOSAL, owner to confirm): essentials (X1-X5) first, then required debt payments (D1-D3, with D3 kept current), then the sinking fund for X8 and X9, then a reserve contribution, then extra debt payments, then discretionary. Using the listed figures, essentials plus debt payments are 30,200,000.00 against income of 31,000,000.00, and the sinking fund (2,066,666.67) and discretionary spending (2,900,000.00) come on top of that. So at present the budget question is the monthly shortfall itself, before goals or extra repayments. Envelope amounts are yours to set; send me the amounts you pick and I will run `budget`.

## 7. Debt Repayment Scenarios
`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py debt /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json` (no extra payment; validate lines [...] omitted, shown in section 2)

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

Test of an extra payment (the amount 3,000,000 per month is a test figure I chose, not yours): `python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py debt /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json --extra 3000000` returned:

```
W_EXTRA_UNAFFORDABLE extra 3,000,000.00/month exceeds current positive net cashflow 0.00 (net cashflow = -4,166,666.67): the extra payment must come from cutting expenses or raising income, or it is not feasible as modelled
```

Reading it:
- Both methods give the same totals here, so the choice between them does not change cost on these figures. The debt order in the output is D2, then D3, then D1 (D3 follows its own schedule because its early-repayment terms are UNKNOWN).
- These payoff figures assume the stated payments are made in full every month. The cash scenario (section 7b) shows cash below zero from month 4 on current spending, so the schedule holds only if the monthly gap is closed first.
- D1's 2% prepay fee is part of the printed prepay-fees. It is stated by you; confirm it in writing.
- No refinance or restructure is modelled: no offer or terms were supplied. If the lender offers different terms, send them and I will run `refi`; any such figure would be conditional on approval.

### 7b. What-if runs (cash month by month)
`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py scenario /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json` (validate lines [...] omitted)

```
CONVENTIONS horizon=24 months; month-by-month cash = previous + income - expenses - debt service - one-off; income returns to normal after any job-loss months (re-employment at same income assumed); debts amortise at stated payments; floating debts re-priced from month 1 only when --rate-shock-pp given (annuity over remaining term if known)
STARTING available cash (liquid only) = 15,000,000.00
BASELINE (no shock): first month cash < 0 = month 4; lowest cash = -46,198,102.31; cash at month 24 = -40,132,510.64; peak shortfall = 46,198,102.31
SCENARIO: first month cash < 0 = month 4; lowest cash = -46,198,102.31; cash at month 24 = -40,132,510.64; peak shortfall = 46,198,102.31
NOTE shortfall while secured debts exist (D3:motorbike): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py scenario /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json --essential-only` (validate lines [...] omitted)

```
CONVENTIONS horizon=24 months; [...same as above...]
STARTING available cash (liquid only) = 15,000,000.00
ASSUMPTION discretionary and irregular spending suspended (essential-only); irregular items still fall due in reality: check
BASELINE (no shock): first month cash < 0 = month 4; lowest cash = -46,198,102.31; cash at month 24 = -40,132,510.64; peak shortfall = 46,198,102.31
SCENARIO: first month cash < 0 = none within horizon; lowest cash = 15,000,000.00; cash at month 24 = 79,067,489.36; peak shortfall = 0.00
```

Reading it: if all of X6, X7, X8 and X9 were paused for 24 months, cash would not go below zero in the model. This is an upper bound on what pausing can do, not a recommendation. X8 and X9 costs still fall due in reality (the script's own ASSUMPTION line says so), and you decide which lines can move. Not run because you did not name them: income-loss, rate-rise and one-off shocks (D1-D3 are fixed-rate, so a rate-rise run would change nothing).

## 8. Emergency Reserve Plan
You have not given a target number of months, so the target is yours to set (question: how many months could your income be interrupted?). For stage 1 I used one month of must-pay outflow, the first stage the skill uses, labelled as a staging step and not a recommendation.

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py reserve /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b01_family.json --target-months 1` (validate lines [...] omitted)

```
RESERVE basis=essential+debt monthly burn=30,200,000.00; owner target=1 months (owner-set, not a recommendation) -> target amount=30,200,000.00
RESERVE available cash=15,000,000.00 coverage=0.50 months; gap=15,200,000.00
UNKNOWN time to target: no --contribution given
```

Time to reach stage 1 is UNKNOWN: it depends on a monthly contribution, and under current figures net cashflow is negative, so a contribution has to come from named cuts or extra income. The cost of carrying D2 and D1 (monthly interest 280,000.00 and 825,000.00, section 3) sits next to this gap for you to weigh.

## 9. 30/90/365-Day Action Plan
Dates assume today is 2026-12-08.

| Step | Owner | Dependency | Figure it moves | Check | Date |
|---|---|---|---|---|---|
| Check the listed income and expenses against bank/card statements; correct the file | You | Statements | Net cashflow -4,166,666.67 (may change) | Re-run `cashflow`; compare | by 2027-01-07 |
| Read the D3 loan statement: balance, rate, payment, months left, early-repayment clause | You | Loan documents or lender | W_TERM_MISMATCH on D3 | `validate` shows no D3 warning | by 2027-01-07 |
| Ask D1 and D2 lenders to confirm in writing prepay fee and card minimum/term | You | Lender reply | D1 prepay fee 2%, D2 term UNKNOWN | UNKNOWN lines cleared | by 2027-01-07 |
| Choose which of X6-X9 can pause and by how much; send the numbers | You | Your decision | Net cashflow | Re-run `cashflow` and `scenario` on the edited file | by 2027-01-07 |
| Set your reserve target (months) | You | Your decision | Reserve target amount | Re-run `reserve` | by 2027-01-07 |
| Keep D3 and essentials paid; confirm dates when school fees (X4), X8 and X9 fall due | You | Dates from school/insurer | Cash month of first shortfall | Re-run `scenario` with real dates | by 2027-01-07 |
| 90 days: if the gap remains after your cuts, ask the lenders for their hardship or restructure options; send offers to run `refi` (conditional on approval) | You | Lender approval | Debt service 5,500,000.00 | `refi` output vs current | by 2027-03-08 |
| 90 days: reserve stage 1 (30,200,000.00 target at 1 month) progress | You | Positive net cashflow | Coverage 0.50 months | `reserve` with your contribution | 2027-03-08 |
| 365 days: reserve at your target; D2 cleared per schedule if payments held; annual review with real data | You | Positive cashflow | Coverage, debt principal | Re-run `cashflow`, `debt`, `reserve` | 2027-12-08 |

## Assumptions and UNKNOWNs
Assumptions (printed by the script): nominal annual rates, monthly compounding, constant stated payments, no inflation or taxes, income unchanged, irregular costs spread evenly across months.

UNKNOWN, each with the question that clears it:
- D3 true payment/term/balance/rate: what does the loan statement say?
- D3 early-repayment terms and default consequences: which clause covers this?
- D2 remaining term and minimum payment: statement?
- D1 prepay fee 2%: confirmed in writing?
- Due months for X4, X8, X9: when?
- Which of X6-X9 can pause, by how much?
- Reserve target in months?
- Completeness of income and expense figures: do statements match?
- Land plot (A2): who owns it, can it be sold, at what cost and delay? (Not used as cash here.)
- Insurance and any guarantees or informal family obligations not listed?

This is not financial, tax or legal advice; contract terms are to be confirmed with the lender.
