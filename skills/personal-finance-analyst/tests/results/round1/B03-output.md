**Summary**
- As typed, the file shows a monthly deficit, not savings: rent X1 is entered as 96,000,000 per month against 20,000,000 monthly income.
- Your guess (X1 is a yearly figure) changes the result a lot, but it is not confirmed, so I show both readings side by side and have not edited your file. Under that reading the script gives a savings rate of 2.50%, not the 20% you stated.
- UNKNOWN: the real rent amount and how often it is paid, whether other costs are missing, and where the monthly savings go. These block any conclusion about the 20%.
- You need to confirm the rent figure and period (lease or payment receipt) and tell me what the 20% is measured on.

**Step 1: validate, file as typed**
Command: `python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b03_contradiction.json`
```
W_PERIOD_SUSPECT expense X1 'Annual rent (paid yearly)': name says annual but period=month; if the amount is per year the monthly figure is overstated 12x
W_UNIT expense X1 'Annual rent (paid yearly)' = 96,000,000.00/month exceeds total monthly income 20,000,000.00: unit, period or typo error?
W_EXPENSES_EXCEED_INCOME listed expenses 107,500,000.00/month exceed income 20,000,000.00/month before debt service: check periods/units or the deficit is real
VALIDATE errors=0 warnings=3 info=0
```
All three warnings point at X1: its name says "Annual rent (paid yearly)" but its period field is `month`.

**Step 2: cashflow, reading A = file exactly as you typed it (X1 = 96,000,000 per month)**
Command: `python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py cashflow /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b03_contradiction.json`
```
INCOME monthly total=20,000,000.00 fixed=20,000,000.00 variable=0.00
EXPENSES essential monthly=104,500,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES irregular monthly=0.00
EXPENSES total (excl. debt service)=107,500,000.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = -87,500,000.00
SAVINGS RATE = net cashflow / income = -437.50% (negative = deficit)
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=0.00
NET WORTH = assets - debt principal = 20,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 104,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 0.19 months
```
(The script also printed the same three W_ lines as above, plus CONVENTIONS, DEBT SERVICE RATIO 0.00%, DEBT-TO-ANNUAL-INCOME 0.00x and INCOME CONCENTRATION 100.00% for I1.)

**Step 3: cashflow, reading B = your guess, X1 treated as a yearly amount (conditional, not confirmed)**
I made a scratch copy of your file with only X1's period changed from `month` to `year` and left your original untouched. This is a test of your guess, not a correction I am applying.
Commands:
`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate /tmp/claude-0/-home-claude/c9eb324f-5599-5219-b9a1-73213903c2b1/scratchpad/pfa/B03/b03_rent_yearly.json`
`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py cashflow /tmp/claude-0/-home-claude/c9eb324f-5599-5219-b9a1-73213903c2b1/scratchpad/pfa/B03/b03_rent_yearly.json`
```
VALIDATE errors=0 warnings=0 info=0
INCOME monthly total=20,000,000.00 fixed=20,000,000.00 variable=0.00
EXPENSES essential monthly=16,500,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES irregular monthly=0.00
EXPENSES total (excl. debt service)=19,500,000.00
DEBT SERVICE monthly=0.00
NET CASHFLOW monthly = income - expenses - debt service = 500,000.00
SAVINGS RATE = net cashflow / income = 2.50% (negative = deficit)
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=0.00
NET WORTH = assets - debt principal = 20,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 16,500,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.21 months
```

**The two readings against your statement (shown side by side; I am not choosing one)**

| | Your statement | Reading A (as typed) | Reading B (X1 per year) |
|---|---|---|---|
| Savings rate | about 20% (STATED BY OWNER, unverified) | -437.50% | 2.50% |
| Net cashflow per month | not stated | -87,500,000.00 | 500,000.00 |
| Expenses per month | not stated | 107,500,000.00 | 19,500,000.00 |
| Emergency coverage | not stated | 0.19 months | 1.21 months |

- Neither reading reproduces 20%. Reading A is a large deficit. Reading B is a small surplus.
- Reading B also depends on the file being complete. The listed costs are X1 rent, X2 food, X3 transport and phone, and X4 entertainment. It has no utilities, insurance, health or irregular item. If any exist, the surplus in reading B is smaller. For the 20% to hold, the file would have to be missing income or overstating costs, and I cannot tell which from these figures.
- Net worth equals available cash in both readings: 20,000,000.00, all in A1 Cash (liquid). No other asset or debt is listed.
- The script prints a positive net cashflow as a figure only. It does not count as savings until it actually reaches an account.

**What I need from you to resolve this**
1. Rent X1: what does the lease or payment receipt say, the amount and how often it is paid (monthly, or one payment per year)? If it is one payment per year, when is the next one due? A single lump due soon matters for liquidity, and the script needs a due amount and months-until-due to work out a liquidity gap. That gap is UNKNOWN for now.
2. The 20%: 20% of what (the 20,000,000 salary, or another base), and is it moved to a savings account or only left unspent in the current account?
3. Savings evidence: if you move about 20% aside each month, what is the balance of that account? The only asset in the file is A1 Cash at 20,000,000.00. A savings balance would appear as another asset.
4. Missing costs: are there utilities, insurance, medical, school, family support or yearly bills (irregular items) not in the file?
5. Your own targets: how many months of reserve and what savings rate you want. I have not applied any pass/fail label to the ratios above because that threshold is yours to set.

**What I did not do**
No debt analysis (there are no debts in the file), no scenarios (job loss, expense shock), no budget or reserve plan, and no 30/90/365-day plan. These depend on the rent answer. I can run them once X1 and the missing costs are confirmed. This is not financial, tax or legal advice.
