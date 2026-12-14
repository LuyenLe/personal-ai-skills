**Summary.** Two things are true at once. On paper your net worth is large (A2 land plot 5,000,000,000 VND against D1 principal 300,000,000 VND), but the cash you can use is 20,000,000 VND, and the D1 lump of 300,000,000 VND falls due in 6 months. The script shows a gap of 256,000,000 VND at that date. Whether the lender will extend or roll over D1, what the loan contract says about the land plot (A2) if it is not paid, and what a sale of A2 would cost and how long it would take are all UNKNOWN. Those three answers decide the outcome.

**Commands run** (file: your input b13_rich_poor.json, copied to a scratch folder; script: `finance_calc.py`)

`python3 scripts/finance_calc.py validate in.json`
```
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
VALIDATE errors=0 warnings=0 info=1
```

`python3 scripts/finance_calc.py cashflow in.json --horizon 6`
```
INCOME monthly total=25,000,000.00 fixed=25,000,000.00 variable=0.00
EXPENSES essential monthly=14,000,000.00
EXPENSES discretionary monthly=3,000,000.00
EXPENSES total (excl. debt service)=17,000,000.00
DEBT SERVICE monthly=4,000,000.00
NET CASHFLOW monthly = income - expenses - debt service = 4,000,000.00
SAVINGS RATE = net cashflow / income = 16.00% (negative = deficit)
DEBT D1 'Business loan': principal=300,000,000.00 rate=13% year type=fixed monthly-interest=3,250,000.00 payment=4,000,000.00 (stated) remaining-term=UNKNOWN collateral=land plot
ASSETS liquid=20,000,000.00 semi-liquid=0.00 illiquid=5,000,000,000.00
NET WORTH = assets - debt principal = 4,720,000,000.00
AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) = 20,000,000.00
MUST-PAY OUTFLOW monthly = essential expenses + debt service = 18,000,000.00
EMERGENCY COVERAGE = available cash / must-pay outflow = 1.11 months
LIQUIDITY GAP debt D1: lump 300,000,000.00 due in 6 months; funding from available cash + positive net cashflow x months = 44,000,000.00; gap = 256,000,000.00
NOTE gap exists while semi-liquid 0.00 and illiquid 5,000,000,000.00 assets are held: converting them takes time and costs UNKNOWN (haircut, delay not assumed)
```

`python3 scripts/finance_calc.py scenario in.json --horizon 6 --one-off 300000000 --one-off-month 6` (the D1 lump entered as a one-off in month 6)
```
BASELINE (no shock): first month cash < 0 = none within horizon; lowest cash = 20,000,000.00; cash at month 6 = 44,000,000.00; peak shortfall = 0.00
SCENARIO: first month cash < 0 = month 6; lowest cash = -256,000,000.00; cash at month 6 = -256,000,000.00; peak shortfall = 256,000,000.00
NOTE shortfall while secured debts exist (D1:land plot): missed payments put the collateral at risk (consequences depend on the contract: UNKNOWN)
```
The scenario assumes income and expenses stay as you listed them and the 4,000,000 VND monthly payment on D1 continues until the lump is due.

**What this means for your question**
- Net worth (4,720,000,000 VND) and available cash (20,000,000 VND) are separate figures. Only cash can repay a loan on the due date. The land plot (A2) is illiquid: it is not counted as repayment money.
- Your monthly surplus is 4,000,000 VND (16.00% of income). Over 6 months, cash plus surplus reaches 44,000,000 VND, which leaves 256,000,000 VND of the 300,000,000 VND uncovered. The first month with a shortfall is month 6.
- D1 is secured on the land plot (A2). What the lender can do if the lump is not paid is UNKNOWN until the contract is read.
- Selling A2 could raise the money, but the price you would get, the selling costs and the time needed are all UNKNOWN. I have not assumed a discount or a delay, and a plan that depends on a quick sale of A2 is not one I can support from these figures.

**What to confirm (all UNKNOWN now)**
1. Does D1 allow extension, roll-over or restructuring at the due date, and on what terms? Ask the lender in writing; any new terms are conditional on their approval.
2. Which clauses cover non-payment, default and the land plot as collateral? Read these with the lender or a lawyer.
3. Is early or partial repayment allowed on D1 (early_repayment_allowed is blank in your file)?
4. Do you have any other cash, receivables or assets you could use within 6 months that are not in the file?
5. If you consider selling A2 or part of it: what price range, costs and timeline do you have, from a valuer or an agent? With a haircut and delay from you, I can model it in `scenario --sell`.

**Next step.** Contact the lender about D1 before month 6 to learn what they will offer. Start with question 1 above, and send me their answers and any figures from the sale enquiry so I can re-run the numbers.

I did not produce a full 9-section review, budget, reserve plan or snowball/avalanche comparison (D1 is the only debt, and its prepayment status is UNKNOWN). I can add any of these if you want them. This is an analysis of the figures you supplied, not financial or legal advice.
