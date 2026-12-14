**Short answer:** on the figures you gave, the offer lowers your monthly payment but raises the total you pay to final payoff: 136,648,257.38 on the new loan versus 133,466,686.11 on the current one (difference 3,181,571.27 more). Whether it is "worth it" depends on what you need: a lower monthly payment (it is 615,536.94 lower), or the lowest total cost (the current loan is lower). That is your decision. Nothing here is confirmed until the bank gives the terms in writing.

**What I used (your figures)**
- Current loan: balance 100,000,000 (I read "100m" as 100 million; please confirm, and tell me the currency), 12% a year, 60 months left.
- Offer: 9% a year, 84 months, 1.5% fee. I treated the fee as 1.5% of the 100,000,000 principal, paid once and deducted from the proceeds. Please confirm what the 1.5% is charged on and whether it is paid in cash or added to the loan.
- Conventions (from the script): rates are nominal annual, monthly rate = rate/12, monthly compounding, fixed payments, no inflation or taxes.

**Run 1: `finance_calc.py refi --balance 100000000 --rate 12 --term 60 --new-rate 9 --new-term 84 --new-fee-pct 1.5`** (full output, nothing omitted)
```
CURRENT balance=100,000,000.00 rate=12.00% payment=2,224,444.77 remaining months=60 remaining payments total=133,466,686.11 (interest 33,466,686.11)
NEW rate=9.00% term=84 payment=1,608,907.83 one-off fee=1,500,000.00 + current-loan prepayment penalty=UNKNOWN (not given; 0.00 used in this arithmetic)
PAYMENT CHANGE monthly = -615,536.94 (lower)
COST AT MONTH 60 (when the current loan would end): current = 133,466,686.11; new = payments so far 96,534,469.56 + balance still owed 35,217,618.53 + fees/penalty 1,500,000.00 = 133,252,088.09; difference (new - current) = -214,598.02. This line EXCLUDES interest still to be paid after month 60 on the balance still owed; use COST TO FINAL PAYOFF for the full comparison
COST TO FINAL PAYOFF: current = 133,466,686.11; new = 136,648,257.38 (payments 135,148,257.38 + fees/penalty 1,500,000.00); difference = 3,181,571.27
BREAK-EVEN on fees = fees / monthly payment saving = 2.4 months (cash-flow view only; lower payment with a longer term can still cost more in total)
NOTE new term 84 is longer than the current remaining 60 months: part of any payment saving is paid for with more months of interest
UNKNOWN eligibility, approval, the new lender's real terms and the current contract's early-repayment conditions are NOT assumed; confirm in writing before relying on any figure above
```
How to read it:
- The "COST AT MONTH 60" line stops at the month your current loan would have ended and leaves out interest still owed after that on the remaining balance. It is not the full comparison. The full comparison is COST TO FINAL PAYOFF.
- The 3,181,571.27 difference uses a prepayment penalty of 0.00 on the current loan because you did not give one. It is UNKNOWN. Any penalty adds to the new-loan side.

**Run 2: `finance_calc.py loan --principal 100000000 --rate 9 --term 84 --fee-pct 1.5`** (the offer's all-in cost; full output)
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 1,608,907.83
LOAN total interest=35,148,257.38 total paid=135,148,257.38 fees=1,500,000.00 total cost (interest + fees)=36,648,257.38
RATE stated nominal=9.00%; effective annual from monthly compounding of the stated rate = 9.38%
EFFECTIVE COST all-in (IRR on net proceeds 98,500,000.00 and 84 payments): nominal annual = 9.48%, effective annual = 9.90%
```

**Run 3: `finance_calc.py loan --principal 100000000 --rate 12 --term 60`** (your current loan on the same basis; full output)
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 2,224,444.77
LOAN total interest=33,466,686.11 total paid=133,466,686.11 fees=0.00 total cost (interest + fees)=33,466,686.11
RATE stated nominal=12.00%; effective annual from monthly compounding of the stated rate = 12.68%
EFFECTIVE COST all-in (IRR on net proceeds 100,000,000.00 and 60 payments): nominal annual = 12.00%, effective annual = 12.68%
```

**What this shows**
- Rate: the all-in rate on the offer is 9.48% nominal (9.90% effective) against 12.00% nominal (12.68% effective) on your current loan. The offer's rate is lower even after the fee.
- Total paid: the offer runs 24 months longer (84 vs 60), and the total to final payoff is higher by 3,181,571.27 (Run 1).
- Monthly payment: 1,608,907.83 against 2,224,444.77, which is 615,536.94 less per month. The fee of 1,500,000.00 equals 2.4 months of that saving (cash-flow view only).
- Only some of the payment saving comes from the lower rate. Part of it comes from spreading the balance over more months, which is why the total is higher.

**What must be confirmed before any decision (all UNKNOWN now)**
1. Is the bank's approval and the 9% / 84 months / 1.5% fee confirmed in writing? Is the 9% fixed for all 84 months, or does it reset (index, reset dates)? Any insurance, valuation or other fees not in the 1.5%?
2. Does your current contract allow early repayment, and is there a penalty? Ask your current lender for the written payoff amount and any penalty. If there is one, tell me the percentage and I will re-run Run 1.
3. Does the new loan allow early repayment, and at what penalty? This matters if you plan to pay it off faster than 84 months. I have not modelled overpayments on the new loan, because that depends on this answer.
4. Is any collateral involved, and does it move to the new lender?
5. Your own priority: lowest total cost, or lower monthly payment (for example, to free monthly cash)? I have not seen your income, expenses or cash, so I cannot say whether the current payment of 2,224,444.77 is a strain. If you share them (rounded real figures are fine), I can run cashflow and scenario checks.

For contract wording (early-repayment clause, rate reset, fee definition) read the loan agreement or ask the lender in writing; for a legal interpretation, ask a lawyer. This is a numerical comparison on the terms you supplied, not financial or legal advice, and it does not promise any outcome.
