I can't give you the cashflow or the payoff order yet. Your file has one data error and several warnings, and the calculator stops until they are sorted out. If I guessed the corrections, the numbers could look precise and still be wrong.

**What the check found** (`finance_calc.py validate tests/inputs/b04_invalid.json`, full output):

```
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

I also tried the `cashflow` and `debt` commands on the same file. Both printed this same check block and returned no cashflow or debt figures.

**Questions for you, in order of importance** (amounts in VND)

1. **D2, Store credit.** The balance is entered as -3,000,000. Is that a credit balance, meaning the store owes you? If so I would record it as an asset, not a debt. Or is it a sign slip, so you owe 3,000,000? This one blocks the analysis.
2. **D1, Bank loan.** The rate is entered as 0.12. Do you mean 12% a year, or really 0.12%? Also, the stated payment of 900,000 per month does not match the 36 months remaining. For a 120,000,000 balance the calculator gives 3,339,503.60 per month, and that figure assumes a rate of 0.12% a year as typed. So one of balance, rate, payment or term is wrong. Alternatively the loan has a balloon payment or a grace period. Which is it? Your loan statement would settle it.
3. **D3, Online lender.** At 24% a year, the monthly interest is 200,000 and your payment is 150,000, so the balance does not fall. Is the rate, the balance or the payment mistyped? Or is this an interest-only period?
4. **X1 and X1b, Rent.** Both lines are 6,000,000 per month with the same name. Is that one rent entered twice, or two separate rents (for example, a second place)?
5. **Early repayment and collateral.** For D1 and D2, does the contract allow early repayment? Is any debt secured on an asset? I will not assume either. D3 is marked as allowing early repayment.
6. **Date.** What date are these balances from?

**What this means for your question**
- **Cashflow:** it depends on the answers to questions 2 to 4 and on D2's treatment. I won't give a figure until the file is corrected.
- **Which debt first:** I can compare avalanche (highest rate first) and snowball (smallest balance first) once the rates and balances are confirmed. Any extra monthly amount you want to put toward debt is also needed. Debts whose early repayment is unconfirmed are left out of the extra-payment modelling. The order is not decided yet, and none of the three debts should be treated as first on the current data.

Send me the corrections, or the rounded real figures from your statements, and I will run the full cashflow and the debt comparison. This is an analysis of your numbers, not licensed financial advice. The contract questions above are for your lender to answer in writing.
