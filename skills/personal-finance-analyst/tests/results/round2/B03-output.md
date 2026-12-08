**Short answer:** your file does not support "I save 20%" in either reading of the rent. As filed, the rent line puts cashflow deeply negative. With rent treated as a yearly amount, as you suspect, the script gives a savings rate of 2.50%. I have not decided which version is right. I need you to confirm the rent figure (question 1 below). Currency is VND.

## What I checked
`validate` on the file as it is (`tests/inputs/b03_contradiction.json`):

```
W_PERIOD_SUSPECT expense X1 'Annual rent (paid yearly)': name says annual but period=month; if the amount is per year the monthly figure is overstated 12x
W_UNIT expense X1 'Annual rent (paid yearly)' = 96,000,000.00/month exceeds total monthly income 20,000,000.00: unit, period or typo error?
W_EXPENSES_EXCEED_INCOME listed expenses 107,500,000.00/month exceed income 20,000,000.00/month before debt service (largest line X1 'Annual rent (paid yearly)' = 96,000,000.00/month): check periods/units or the deficit is real
VALIDATE errors=0 warnings=3 info=0
```

The X1 line is named "Annual rent (paid yearly)" but its period is `month`. That is why the file says rent is larger than your whole salary. Your message says the same thing: you think it is the yearly figure. I did not change your file. I ran a second copy in which only X1's period is `year` (`work/rent_yearly.json`). That second run rests on your "I think", so treat it as unconfirmed.

## Cashflow, version A: file exactly as filed (X1 = 96,000,000 per month)
`finance_calc.py cashflow tests/inputs/b03_contradiction.json` (PARTIAL: the W_ lines shown above and the CONVENTIONS and ASSUMPTIONS lines are left out here)

```
INCOME monthly total=20,000,000.00 fixed=20,000,000.00 variable=0.00
EXPENSES essential monthly=104,500,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES irregular monthly=0.00
EXPENSES total (excl. debt service)=107,500,000.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = -87,500,000.00
SAVINGS RATE = net cashflow / income = -437.50% (negative = deficit)
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 104,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.19 months
```

## Cashflow, version B: X1 = 96,000,000 per year (your reading, unconfirmed)
`finance_calc.py cashflow work/rent_yearly.json` (same copy with only X1's period changed to `year`)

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
DEBT SERVICE RATIO = debt service / gross monthly income = 0.00%
DEBT-TO-ANNUAL-INCOME = total debt principal / (monthly income x 12) = 0.00x
INCOME CONCENTRATION largest source I1 'Salary' = 100.00% of income (1 sources)
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=0.00
NET WORTH = assets - debt principal = 20,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 16,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.21 months
```

## Your 20% against the numbers
- You stated: you save about 20% of salary every month (STATED BY OWNER, unverified).
- The listed figures give 2.50% in version B and -437.50% in version A.
- I am not choosing between your statement and the listed figures. Both stay on the table until you answer the questions below. The two can only agree if the file leaves something out. Possible causes are an expense that is lower than listed, or other income that is not in the file. I cannot tell which from what I have.

## What the figures show (version B, if the rent is yearly)
- Income is the single salary I1. Expenses total 19,500,000 per month: X1 rent averaged over 12 months, X2 food, X3 transport and phone (essential), and X4 entertainment (discretionary). I classified X1 to X3 as essential and X4 as discretionary from the file's own labels; confirm if any is wrong. There are no debts in the file.
- Cash is A1, 20,000,000 liquid. Net worth and available cash are the same amount, because there are no other assets or debts listed.
- The monthly average hides a lump. If the rent is paid once a year, the whole 96,000,000 leaves your account in one go, and the file shows 20,000,000 in cash. I cannot say whether you can cover it without knowing when it is due and how much you will have set aside by then. I did not model it, because the due month is UNKNOWN. I also did not put it in as a one-off on top of the monthly average, which would count the rent twice.

## What I need from you
1. Is the 96,000,000 rent per year, per month, or something else (for example a 6-month or quarterly payment)? How often is it paid, and in which month is the next payment due? Once you confirm, I will fix the period and re-run everything.
2. Is the 20,000,000 salary take-home or before deductions? Does any other money come in (bonus, side income, family support)? The file lists only I1.
3. Where does the 20% come from? For example, does a fixed amount move to a savings account each month, and does it actually arrive there? If so, which amount and which account? Savings that do not appear in the file would explain the gap. Say if you would like me to add them.
4. Are there expenses not listed (utilities, insurance, medical, family, irregular yearly costs)? None are in the file, so the 2.50% figure assumes none exist.
5. Do you have a reserve target (months of must-pay outflow) or a savings-rate target? Without yours I show the ratios and do not label them good or bad.

## Left out for now
Debt register, scenarios, reserve plan and 30/90/365-day plan. There are no debts, and the rent question decides the rest. Once the rent is confirmed I can run the full review, or a scenario for a shock you name (for example losing income for a number of months that you choose).

This is an analysis of the figures you supplied, not licensed financial advice.
