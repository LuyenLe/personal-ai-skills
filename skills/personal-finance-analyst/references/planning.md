# Budget, reserve, scenarios and plans

## Budgeting
- **Zero-based:** every unit of monthly income is assigned (essential, debt, irregular sinking fund, goals, reserve, discretionary) until remainder = 0. `budget FILE` prints each envelope, the remainder and errors when the essential or debt envelope is below listed essential costs / required debt service, and warns when the sinking fund is short.
- **Envelope:** one envelope per bucket with a monthly cap; the owner decides the caps. Do not propose percentage splits from remembered rules; propose the order of funding and let the owner set amounts.
- **Order of funding:** essentials, required debt payments, sinking fund for irregular costs (monthly equivalent printed by `cashflow`), reserve contribution, expensive-debt extra, goals, discretionary. If income does not cover the first two, the analysis is about the shortfall (cut, earn, restructure with lender), not about goals.
- **Goals:** short (under 12 months), medium, long; for each: target amount (owner), date (owner), monthly need = amount / months (simple division of the owner's two figures, shown as a labelled working line; no returns assumed), and which buffer or debt step must come first. No assumed investment returns.
- **Milestones:** reserve months reached, a debt cleared, ratio crossing an owner-set line; track with figures the user can re-run.

## Emergency reserve (`reserve FILE --target-months M [--contribution C] [--basis essential|essential+debt]`)
The target months M is the owner's (ask: how long could income be interrupted?). The script prints target amount = burn x M, current coverage, gap and months to target at a contribution (interest on savings ignored). Offer staging as an option the owner confirms (for example first one month of must-pay outflow, then their target), unless debt costs argue otherwise (show the debt cost per month from the register next to the reserve gap and let the owner choose).

## Scenarios (`scenario FILE [options]`)
Month-by-month cash: previous + income - expenses - debt service - one-off. Options: `--income-drop-pct X [--income-drop-months N]`, `--expense-increase-pct X`, `--rate-shock-pp X` (floating debts only: stated payment plus the annuity increase over the remaining term, or plus balance x shock/12 when the term is unknown), `--one-off A --one-off-month M`, `--job-loss-months N --residual-income A` (income returns after N months: re-employment at the same income is an assumption), `--essential-only` (discretionary and irregular paused; irregular costs still fall due in life), `--sell ID --haircut-pct X [--sell-delay-months D]` (haircut and delay are owner-supplied; the script refuses without a haircut; the sale does not repay debts secured on the asset unless the owner says so, so model that by editing the file). Report: first month cash < 0, lowest cash, cash at horizon, baseline for comparison, collateral note. Combine shocks only when the owner asks, and say they are combined.
- Asset sale vs retention: compare cash at the horizon (sell minus keep) and name what is excluded (taxes, fees, price change, lost income unless `monthly_income` given).
- Never present a scenario as a forecast.

## Plans
30/90/365-day plan: each step has what, owner, dependency, the figure it should move (from the script), how to check, and the date. 30 days: confirm UNKNOWN contract terms, fix data defects, protect essentials, stop leaks the owner named. 90 days: first buffer step, first debt step, one restructuring conversation if the figures call for it, re-run the script with real data. 365 days: reserve target, debt milestones, goal funding, annual review. Steps depending on unconfirmed approvals are labelled conditional.
