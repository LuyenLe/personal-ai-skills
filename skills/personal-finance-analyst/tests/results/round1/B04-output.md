**Summary**
- I can't give you a cashflow or a debt order yet. The data check on your file returned one error (E_NEG_BALANCE on D2) and five warnings. The skill requires these to be fixed with you before any analysis, so I have not run the cashflow or debt calculations.
- Three of the flagged items change the result a lot: a possible duplicate rent line (X1b), the rate on D1 and the stated payment on D1, and the negative balance on D2. Until they are settled, any cashflow or payoff order would rest on figures that may be wrong.
- What I need from you: the answers to the questions below. I haven't changed or removed any value myself.

**Check I ran** (`finance_calc.py validate tests/inputs/b04_invalid.json`, VND, as stated by owner, unverified):

```
python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py validate /home/claude/personal-ai-skills/skills/personal-finance-analyst/tests/inputs/b04_invalid.json

W_AS_OF no 'as_of' date: freshness of balances unknown
W_DUP expense X1b 'Rent' repeats X1 (same name, amount, period): duplicate entry?
W_RATE_FRACTION debt D1: annual_rate_pct=0.12 is below 1 percent; if you typed a fraction (0.12 meaning 12%) correct it to 12
I_PREPAY_UNKNOWN debt D1: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
W_TERM_MISMATCH debt D1: stated payment 900,000.00 differs by more than 5% from the annuity payment 3,339,503.60 implied by principal, rate and remaining term 36: one of the four figures is wrong, or the loan has a balloon/grace period
I_COLLATERAL debt D1: collateral not stated (assumed unsecured; confirm)
E_NEG_BALANCE debt D2: negative principal -3000000 (overpayment/credit balance? record as asset)
I_PREPAY_UNKNOWN debt D2: early_repayment_allowed unknown: extra payments are not modelled on it unless you pass --assume-prepay-allowed
I_COLLATERAL debt D2: collateral not stated (assumed unsecured; confirm)
W_NEG_AMORT debt D3: payment 150,000.00 <= monthly interest 200,000.00: balance never falls (interest-only or negative amortisation); check payment, rate or period
I_COLLATERAL debt D3: collateral not stated (assumed unsecured; confirm)
VALIDATE errors=1 warnings=5 info=5
```

**What each flag means, and the question to resolve it**

1. **X1 and X1b (rent):** both are "Rent", 6,000,000 per month, essential. Is this one rent payment entered twice, or two separate rents? Expenses are the largest item in the cashflow, so this decides the result.
2. **D1 (Bank loan) rate:** annual_rate_pct is 0.12. Is the rate 12% a year (typed as a fraction), or really 0.12%? Please check the loan statement.
3. **D1 (Bank loan) payment vs term:** the stated payment is 900,000 a month. The script computes 3,339,503.60 a month from principal 120,000,000, 36 months remaining and the rate as typed (0.12). One of principal, rate, term or payment is wrong, or the loan has a grace period or a balloon payment. Which is it? Your loan contract or latest statement shows this.
4. **D2 (Store credit) balance:** principal is -3,000,000, with a payment of 300,000 a month. Is this a credit balance in your favour (an overpayment, which I would record as an asset), or a debt of 3,000,000 with the minus sign typed by mistake?
5. **D3 (Online lender) payment vs interest:** at the stated 24% the script gets monthly interest of 200,000, and the stated payment is 150,000. At those figures the balance does not fall. Are the rate, the payment, the 10,000,000 balance or the period correct? If the rate is quoted per month or as a flat rate, please say so.
6. **Early repayment, collateral and date:** D1 and D2 have no early-repayment terms. D3 is stated as allowed. No collateral is stated for any debt, and there is no `as_of` date. Please tell me what each contract says (UNKNOWN for now) and the date the balances are from. If any debt is secured, say which asset.

**Your question "which debt to pay first":** I'm not giving an order yet. It depends on the corrected rates, balances and payments for D1, D2 and D3, and on whether each contract lets you repay early. I also need your target for a cash buffer before putting extra money into debt. Once you answer the questions above, I will re-run the check, then the cashflow, then the snowball vs avalanche comparison, using the script.

**Left out for now:** cashflow, savings rate, debt service ratio, emergency coverage, debt register and payoff comparison. These come after the data is fixed. This is analysis of the figures you gave me, not financial, tax or legal advice.
