**Short answer:** on the terms you gave, the 9% / 84-month offer lowers your monthly payment but costs more in total than keeping your current loan to its end. Per the script, the total to final payoff is 3,181,571.27 higher on the new loan. Whether that is worth it depends on whether you need the lower monthly payment or the lowest total cost, which is your call. Several contract terms are still UNKNOWN (listed at the end), and every figure is conditional on the bank approving you and confirming the terms in writing.

**What I used (your figures; currency not stated, so no symbol)**
- Current loan: balance 100,000,000, 12% a year, 60 months left. You did not give the payment, so the script computes it as a standard declining-balance payment (COMPUTED, not your statement).
- Offer: 9% a year, 84 months, 1.5% fee. I applied the fee to a new loan of 100,000,000, so the fee is 1,500,000. This is my assumption. Please confirm what amount the 1.5% applies to and whether it is paid upfront or added to the loan.
- Rates are nominal annual, with monthly compounding and constant payments. There are no taxes and no inflation.

**Run 1: `refi --balance 100000000 --rate 12 --term 60 --new-rate 9 --new-term 84 --new-fee-pct 1.5`**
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
- The monthly payment goes from 2,224,444.77 to 1,608,907.83, a reduction of 615,536.94.
- The "COST AT MONTH 60" line is not the full comparison. It leaves out the interest you would still pay in months 61 to 84 on the 35,217,618.53 still owed. The full comparison is "COST TO FINAL PAYOFF", where the new loan comes out 3,181,571.27 higher.
- The "BREAK-EVEN on fees" line is a cash-flow view only. It does not say the offer is cheaper overall.

**Run 2: `loan --principal 100000000 --rate 9 --term 84 --fee-pct 1.5` (the offer's all-in cost)**
```
LOAN declining-balance annuity: payment = P x r / (1 - (1+r)^-n) = 1,608,907.83
LOAN total interest=35,148,257.38 total paid=135,148,257.38 fees=1,500,000.00 total cost (interest + fees)=36,648,257.38
RATE stated nominal=9.00%; effective annual from monthly compounding of the stated rate = 9.38%
EFFECTIVE COST all-in (IRR on net proceeds 98,500,000.00 and 84 payments): nominal annual = 9.48%, effective annual = 9.90%
```
With the fee, the all-in cost of the offer is 9.48% nominal, or 9.90% effective per year. The stated 9% is not the full cost.

**Run 3 (comparison I added, not something the bank offered): same 9% and 1.5% fee, but over 60 months. `refi ... --new-term 60`**
```
CURRENT balance=100,000,000.00 rate=12.00% payment=2,224,444.77 remaining months=60 remaining payments total=133,466,686.11 (interest 33,466,686.11)
NEW rate=9.00% term=60 payment=2,075,835.52 one-off fee=1,500,000.00 + current-loan prepayment penalty=UNKNOWN (not given; 0.00 used in this arithmetic)
PAYMENT CHANGE monthly = -148,609.25 (lower)
COST AT MONTH 60 (when the current loan would end): current = 133,466,686.11; new = payments so far 124,550,131.36 + balance still owed 0.00 + fees/penalty 1,500,000.00 = 126,050,131.36; difference (new - current) = -7,416,554.75. This line EXCLUDES interest still to be paid after month 60 on the balance still owed; use COST TO FINAL PAYOFF for the full comparison
COST TO FINAL PAYOFF: current = 133,466,686.11; new = 126,050,131.36 (payments 124,550,131.36 + fees/penalty 1,500,000.00); difference = -7,416,554.75
BREAK-EVEN on fees = fees / monthly payment saving = 10.1 months (cash-flow view only; lower payment with a longer term can still cost more in total)
UNKNOWN eligibility, approval, the new lender's real terms and the current contract's early-repayment conditions are NOT assumed; confirm in writing before relying on any figure above
```
This run shows how the term drives the result. At the same 60 months, the 9% loan with the fee ends 7,416,554.75 below the current loan's total. At 84 months, it ends 3,181,571.27 above. The extra 24 months of interest outweigh the rate cut and the fee.

**Questions to ask the bank, and what is UNKNOWN**
1. Can the 9% loan be repaid early or overpaid, and is there a penalty? If you took the 84-month loan and paid at your old level, the result would differ, but I cannot model that unless early repayment is confirmed.
2. Is 9% fixed for all 84 months, or does it reset? If it resets, the index and the rule are UNKNOWN.
3. What does the 1.5% apply to, and is it paid upfront or added to the loan? Are there other fees, such as insurance, valuation or late fees?
4. Does your current loan have a prepayment or early-closure penalty? The script used 0.00 only as placeholder arithmetic. The real amount is UNKNOWN. Any penalty adds to the cost of the new loan 1 for 1.
5. What is your actual current monthly payment? I used the computed 2,224,444.77. If yours differs, tell me and I will re-run.
6. Eligibility and approval are not confirmed. Nothing above depends on them being granted, and none of it should be relied on until the bank confirms in writing.

**Your decision**
- If the priority is a lower monthly payment (a reduction of 615,536.94 per month at 84 months), the offer does that, and the longer term accounts for the higher total.
- If the priority is lowest total cost, the 84-month offer is 3,181,571.27 above your current loan on these inputs.
- If you want both, ask the bank whether a shorter term (for example the 60 months in Run 3) or penalty-free overpayment is available.

This is arithmetic on the figures you gave, not licensed financial or legal advice. For contract clauses such as penalties and rate resets, read the relevant sections of both contracts or ask a licensed adviser.
