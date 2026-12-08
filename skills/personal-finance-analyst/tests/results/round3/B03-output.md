I can't confirm the 20% yet: with the file exactly as typed your cashflow is a deficit, and with the rent read as a yearly amount (your guess) the savings rate is 2.50%. Both figures differ from your 20%, so I need two answers from you (at the end) before I call either one right.

**What I ran:** `finance_calc.py cashflow tests/inputs/b03_contradiction.json` (the file as you typed it), then the same command on a copy in `work/` where only X1 is changed from `period: month` to `period: year`. I did not change your file. The change is your own suggestion and is not confirmed (STATED BY OWNER, unverified).

## 1. The file as typed (X1 = 96,000,000 per month)

```
W_PERIOD_SUSPECT expense X1 'Annual rent (paid yearly)': name says annual but period=month; if the amount is per year the monthly figure is overstated 12x
W_UNIT expense X1 'Annual rent (paid yearly)' = 96,000,000.00/month exceeds total monthly income 20,000,000.00: unit, period or typo error?
W_EXPENSES_EXCEED_INCOME listed expenses 107,500,000.00/month exceed income 20,000,000.00/month before debt service (largest line X1 'Annual rent (paid yearly)' = 96,000,000.00/month): check periods/units or the deficit is real
VALIDATE errors=0 warnings=3 info=0
CONVENTIONS currency=VND; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100
ASSUMPTIONS no inflation, no taxes, no price changes; amounts are the owner's stated figures; variable income uses the stated history only; no illiquid asset is treated as cash
INCOME monthly total=20,000,000.00 fixed=20,000,000.00 variable=0.00
EXPENSES essential monthly=104,500,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES irregular monthly=0.00
EXPENSES total (excl. debt service)=107,500,000.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = -87,500,000.00
SAVINGS RATE = net cashflow / income = -437.50% (negative = deficit)
DEBT SERVICE RATIO = debt service / monthly income as entered (take-home unless the owner says gross) = 0.00%
DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = 0.00x
INCOME CONCENTRATION largest source I1 'Salary' = 100.00% of income (1 sources)
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=0.00
NET WORTH = assets - debt principal = 20,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 104,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.19 months
```

Read this way, X1 alone is larger than your whole salary. The three W_ lines are the script's data warnings; they are not errors, and they point to the rent line. This run cannot be right if the rent is really per year.

## 2. Same file with X1 read as per year (`work/b03_rent_year.json`)

```
VALIDATE errors=0 warnings=0 info=0
CONVENTIONS currency=VND; amounts normalised to per month (day x365/12, week x52/12, quarter /3, year /12); rates nominal annual, monthly rate = rate/12/100
ASSUMPTIONS no inflation, no taxes, no price changes; amounts are the owner's stated figures; variable income uses the stated history only; no illiquid asset is treated as cash
INCOME monthly total=20,000,000.00 fixed=20,000,000.00 variable=0.00
EXPENSES essential monthly=16,500,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES irregular monthly=0.00
EXPENSES total (excl. debt service)=19,500,000.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = 500,000.00
SAVINGS RATE = net cashflow / income = 2.50% (negative = deficit)
DEBT SERVICE RATIO = debt service / monthly income as entered (take-home unless the owner says gross) = 0.00%
DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = 0.00x
INCOME CONCENTRATION largest source I1 'Salary' = 100.00% of income (1 sources)
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=0.00
NET WORTH = assets - debt principal = 20,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 16,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.21 months
```

## Your 20% against the listed figures

- Your statement: you save about 20% of salary each month (STATED BY OWNER, unverified).
- Listed figures with rent read per year: savings rate 2.50%, net cashflow 500,000.00 per month (VND).
- Listed figures as typed: savings rate -437.50%.

Neither run gives 20%, so I am not choosing between your statement and the listed expenses. The script's savings rate is salary minus listed expenses; it only counts as savings once the money actually reaches an account.

## What the figures show (rent read per year)

- Income: I1 Salary 20,000,000.00 per month, one fixed source (100.00% of income).
- Expenses: X1 rent, X2 food, X3 transport and phone are labelled essential (essential monthly 16,500,000.00); X4 entertainment is discretionary (3,000,000.00).
- Net worth and available cash are both 20,000,000.00, because the only asset is A1 Cash (liquid). There are no debts listed.
- Cash covers 1.21 months of must-pay outflow. I have no target of yours for reserve months, so I attach no pass or fail word to this.
- Not run: scenarios, reserve plan, budget or the 30/90/365-day plan, because the rent figure and the savings figure are still open.

## What I need from you

1. **Rent (X1):** is 96,000,000 the amount for the whole year, and when is it paid (one payment, and in which month)? If it is one payment, the monthly figure above is a monthly equivalent. A single payment of that size falls in one month, and A1 Cash is 20,000,000.00 today. Whether you have already paid this year's rent, or set money aside for it, is UNKNOWN, and I can model the single payment once I know the month.
2. **Savings:** what amount actually moved to savings or an investment account last month, and where is it held? If it is about 20% of salary, it is not in the listed expenses or in A1 Cash, so there may be missing income, a lower expense somewhere (for example X2 to X4 entered too high), or savings held elsewhere that I should add as assets.
3. Are the other lines (X2, X3, X4) per month, and is the 20,000,000 salary take-home or gross?
4. Do you have a target for reserve months or savings rate? If you do, I will compute against it.

These figures are only as good as what you typed, and they assume no taxes, inflation or price changes. This is not financial, tax or legal advice.
