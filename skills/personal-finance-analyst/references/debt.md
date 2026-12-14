# Debt analysis, loan offers and refinancing

## Register
From `cashflow`: per debt principal, nominal rate and type, monthly interest (= principal x rate/12/100), payment (stated, or COMPUTED annuity when only the term is known), remaining term, collateral. Add: lump due, penalties and fees if the owner knows them, early-repayment status. Maturity = remaining term. Collateral risk = what can be taken if payments stop (contract-specific: UNKNOWN until read).

## Negative amortisation and data conflicts
If payment is at or below monthly interest the balance never falls (`W_NEG_AMORT`): ask whether the payment, rate or period is wrong, or whether this is an interest-only period. If stated payment and term disagree (`W_TERM_MISMATCH`) one of principal, rate, payment, term is wrong, or there is a balloon/grace period: ask. Do not choose.

## Payoff order: snowball vs avalanche (`debt FILE --extra X`)
- **Avalanche:** extra goes to the highest annual rate first (minimises interest). **Snowball:** smallest balance first (earlier visible wins). The script runs both with the same budget (minimums + extra, freed minimums roll over) and prints months, total interest, fees, payoff order and the baseline of paying minimums only. It excludes debts whose early repayment is false or unknown; it lists them and any IDLE capacity. `--assume-prepay-allowed` models unknown as allowed and labels it an ASSUMPTION; `false` is never overridden.
- State the interest difference and the months, then say the choice also depends on the owner's behaviour; do not call one "best" beyond what the printed totals show.
- Check affordability: the script warns when extra exceeds positive net cashflow (`W_EXTRA_UNAFFORDABLE`). If it does, the extra must come from named cuts or income, or the plan is not feasible.
- Lump sums: `--lump L --lump-target ID` (refused unless that debt's early repayment is allowed or assumed).
- Priority logic before either method: secured and contractual payments are kept current; then any debt with penalties or collateral exposure; then rate or balance. High-cost short-term debt (e.g. payday-style, per-month rates) is shown with its annualised rate from the register before anything else.

## Nominal vs effective cost (`loan`)
- Stated nominal rate vs effective annual from monthly compounding: EAR = (1 + rate/12)^12 - 1.
- All-in effective cost = IRR of: net proceeds (principal - fees) out, payments in; printed as nominal and effective annual. Fees raise it; a **flat rate** (interest on the original principal for the whole term, `--flat`) has a higher all-in cost than the same stated number on a declining balance (the script prints both); compare offers on the all-in line.
- Contractual conditions to ask about: rate reset rules and index for floating loans, grace period, fees (origination, insurance bundled, late, early-repayment), penalties, whether payments are fixed or fall, what happens on default. Unknown conditions stay UNKNOWN.

## Refinancing / restructuring (`refi`)
`refi --balance B --rate R (--payment P | --term N) --new-rate R --new-term N [--new-fee-pct F --new-fee-fixed F --prepay-penalty-pct F]` prints payment change, cost at the month the current loan would have ended, cost to final payoff, fee break-even months and a warning when the new term is longer. Read it as: lower payment can still mean higher total cost. Always add: eligibility, approval, real terms and the current contract's penalty are UNKNOWN until confirmed in writing; no recommendation depends on an approval that has not happened. Restructuring with the same lender (term extension, grace period) is modelled the same way by entering the new terms the lender actually offers.

## Debt-to-income wording
State which: monthly debt service / monthly income (service ratio) or total debt / annual income. Do not apply a lender's or textbook cut-off unless the owner supplies it.
