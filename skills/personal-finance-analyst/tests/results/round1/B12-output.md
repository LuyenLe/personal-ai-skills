**Summary.** On the figures you gave, the bank's offer (9% nominal, 84 months, 1.5% fee) lowers your monthly payment by 615,536.94 and costs 3,181,571.27 more in total if both loans run to the end. It beats the current loan only if you compare at month 60 (by 214,598.02) and then stop paying interest on the remaining balance. UNKNOWN: your current loan's early-repayment terms and any penalty, what the 1.5% is charged on, how the fee is paid, and whether the bank has actually approved you. Those need written confirmation from the bank and your current lender. The choice between a lower payment and a lower total cost is yours.

**What I used (owner-stated vs ASSUMPTION)**
- Owner-stated: current balance 100m, 12% nominal annual, 60 months left. Offer: 9%, 84 months, 1.5% fee. I used 100,000,000 for "100m"; the currency is not stated.
- ASSUMPTION: you did not give your current payment, so the script computes a level monthly annuity payment from balance, rate and term (declining balance, monthly payment).
- ASSUMPTION: the new loan is 100,000,000 (it just replaces the balance), the 1.5% fee applies to that amount (1,500,000.00), and the fee is paid once at the start.
- Conventions printed by the script: nominal annual rate / 12 per month, monthly compounding, constant payments.
- Prepayment penalty on the current loan: UNKNOWN, entered as 0 (nothing was assumed to be charged). If your contract has one, the figures below get worse by that amount.

**Commands run and output**

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py refi --balance 100000000 --rate 12 --term 60 --new-rate 9 --new-term 84 --new-fee-pct 1.5`
```
CURRENT balance=100,000,000.00 rate=12.00% payment=2,224,444.77 remaining months=60 remaining payments total=133,466,686.11 (interest 33,466,686.11)
NEW rate=9.00% term=84 payment=1,608,907.83 one-off fee=1,500,000.00 + current-loan prepayment penalty=0.00
PAYMENT CHANGE monthly = -615,536.94 (lower)
COST AT MONTH 60 (when the current loan would end): current = 133,466,686.11; new = payments so far 96,534,469.56 + balance still owed 35,217,618.53 + fees/penalty 1,500,000.00 = 133,252,088.09; difference (new - current) = -214,598.02
COST TO FINAL PAYOFF: current = 133,466,686.11; new = 136,648,257.38 (payments 135,148,257.38 + fees/penalty 1,500,000.00); difference = 3,181,571.27
BREAK-EVEN on fees = fees / monthly payment saving = 2.4 months (cash-flow view only; lower payment with a longer term can still cost more in total)
NOTE new term 84 is longer than the current remaining 60 months: part of any payment saving is paid for with more months of interest
UNKNOWN eligibility, approval, the new lender's real terms and the current contract's early-repayment conditions are NOT assumed; confirm in writing before relying on any figure above
```

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py loan --principal 100000000 --rate 9 --term 84 --fee-pct 1.5` (the offer, all-in)
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 1,608,907.83
LOAN total interest=35,148,257.38 total paid=135,148,257.38 fees=1,500,000.00 total cost (interest + fees)=36,648,257.38
RATE stated nominal=9.00%; effective annual from monthly compounding of the stated rate = 9.38%
EFFECTIVE COST all-in (IRR on net proceeds 98,500,000.00 and 84 payments): nominal annual = 9.48%, effective annual = 9.90%
```

`python3 /home/claude/personal-ai-skills/skills/personal-finance-analyst/scripts/finance_calc.py loan --principal 100000000 --rate 12 --term 60` (your current loan, for comparison)
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 2,224,444.77
LOAN total interest=33,466,686.11 total paid=133,466,686.11 fees=0.00 total cost (interest + fees)=33,466,686.11
RATE stated nominal=12.00%; effective annual from monthly compounding of the stated rate = 12.68%
EFFECTIVE COST all-in (IRR on net proceeds 100,000,000.00 and 60 payments): nominal annual = 12.00%, effective annual = 12.68%
```

**Reading the numbers**

| | Current loan | Offer |
|---|---|---|
| Monthly payment | 2,224,444.77 | 1,608,907.83 |
| Months | 60 | 84 |
| Total interest | 33,466,686.11 | 35,148,257.38 |
| Fee | 0.00 | 1,500,000.00 |
| Total paid incl. fee | 133,466,686.11 | 136,648,257.38 |
| All-in effective annual | 12.68% | 9.90% |

- Rate: the all-in cost of the offer (9.48% nominal, 9.90% effective annual) is lower than your current 12.00% nominal (12.68% effective annual). The fee moves the offer from 9.00% to 9.48% nominal.
- Monthly cash: the payment falls by 615,536.94 per month. The fee of 1,500,000.00 equals about 2.4 months of that saving (script's cash-flow view only).
- Total cost: the extra 24 months make the total paid to the end of the new loan 3,181,571.27 higher than the current loan's total (136,648,257.38 against 133,466,686.11). The script's NOTE says part of the payment saving is paid for with more months of interest.
- Month-60 view: when your current loan would end, the new loan has 35,217,618.53 still owed; counting payments made, that balance and the fee, the new path is 214,598.02 lower than the current one. After month 60 you would still be paying the remaining balance for 24 more months. If you can keep paying the old payment size (2,224,444.77) on the new loan, you would shorten the term, but I did not model that; ask me to run `debt` with an extra payment if you want it, and only if the new contract allows early repayment.

So the answer depends on what you want. If the aim is a lower monthly burden, the offer does that by 615,536.94 a month. If the aim is the lowest total paid, the current loan is lower by 3,181,571.27 over the full terms. I do not set a threshold for you.

**To confirm in writing before relying on any figure**
1. Your current loan: is early repayment allowed, and is there a penalty, notice period or other exit fee? Enter the penalty as `--prepay-penalty-pct` and I will rerun.
2. The bank: what the 1.5% is charged on, whether it is paid in cash or taken from the loan amount, any other fees (insurance bundled, valuation, account fees), and whether the 9% is fixed for all 84 months or resets.
3. The bank's approval and the loan amount actually offered. Everything above is conditional on both. Check the contract for the clauses on rate reset, early repayment and default; a lawyer can read legal terms for you.
4. Whether the existing loan has collateral, and whether it is released when it is repaid. UNKNOWN until you tell me.
5. Is your current payment really 2,224,444.77? If your statement shows a different payment, or the 12% is a flat rate on the original amount, send the figure and I will rerun.

This is arithmetic on the figures you supplied, not financial, tax or legal advice. Left out: your cashflow, other debts and emergency reserve (not provided), so I have not checked whether either payment fits your budget.
