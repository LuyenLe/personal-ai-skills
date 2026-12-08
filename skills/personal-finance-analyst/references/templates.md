# Output templates

## 1. Full review (9 sections, in order)
Start: **Summary** (3-5 lines: what the figures show; UNKNOWNs that block conclusions; what the owner must decide or confirm).
1. **Personal Financial Snapshot** - income, expenses, debt service, net cashflow, net worth vs available cash, emergency coverage; one line on data quality (validate result).
2. **Monthly Cashflow** - quoted script block (`cashflow FILE`), then a small table: line, monthly amount, source id; conservative-income case if variable income exists.
3. **Debt Register** - table D-id, name, principal, rate and type, monthly interest, payment, term, collateral, early-repayment status (true/false/UNKNOWN), notes.
4. **Expense Analysis** - ranked lines, essential vs discretionary vs irregular, sinking fund, changes the owner proposed with the re-run figure.
5. **Financial Risk Register** - table R-id, exposure, evidence line, trigger, effect, owner options, UNKNOWN.
6. **Budget Plan** - envelopes from `budget` (or the funding order if no budget file), what is owner-set vs proposed (`PROPOSAL (owner to confirm)`).
7. **Debt Repayment Scenarios** - quoted `debt` output (strategy, months, interest, excluded debts), refinance/loan output if relevant, what must be confirmed before acting.
8. **Emergency Reserve Plan** - quoted `reserve` output with the owner's target months, stages, contribution needed.
9. **30/90/365-Day Action Plan** - table step, owner, dependency, figure moved, check, date.
End with: assumptions list, UNKNOWN list with the question for each, and "not financial/tax/legal advice; contract terms to be confirmed with the lender".

## 2. Short answers
Affordability question with data: the 3-5 line summary, the relevant script block, the one or two UNKNOWNs that could flip the answer, and what was left out. With no data: brevity rule.

## 3. Quote format
Before each script block write: `finance_calc.py <subcommand> <file> <flags>`; paste whole lines; mark omissions with [...]; put commentary outside the block. Do not merge lines from different runs in one block without naming each.
