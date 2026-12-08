# Cashflow, ratios and risk (formulas as printed by `cashflow`)

All amounts per month after normalisation (day x365/12, week x52/12, biweekly x26/12, quarter /3, semiannual /6, year /12).
- **Net cashflow** = income - expenses (essential + discretionary + irregular monthly equivalent) - debt service.
- **Savings rate** = net cashflow / income. Negative means a deficit; a positive figure is not "savings" until it actually reaches an account.
- **Debt service ratio** = monthly debt payments / monthly income as entered (take-home unless the owner says gross; say which). **Debt-to-annual-income** = total principal / (monthly income x 12). Name which one you quote; the owner's lender may define it differently.
- **Must-pay outflow** = essential expenses + debt service. **Emergency coverage** (months) = liquid assets / must-pay outflow. It uses liquid assets only. A different basis (essential only) is available in `reserve --basis essential`.
- **Volatility** (variable income with history): sample standard deviation, coefficient of variation = stdev / mean, lowest observed month. **Conservative income** = fixed income + lowest observed month of each variable source; it is one conservative lens, not a forecast.
- **Net worth** = all assets - debt principal. **Available cash** = liquid assets. Say both, then say why they differ. A person can have positive net worth and a liquidity gap.
- **Liquidity gap** (when a debt has `due_amount` and `due_in_months`) = lump - (liquid assets + positive net cashflow x months). Semi-liquid and illiquid assets are mentioned but excluded.
- **Concentration:** share of income from the largest source; share of principal in the largest debt; share floating, unknown-type and collateral-secured.

## Reading results without invented thresholds
Do not label a ratio good or bad on a remembered benchmark. Say what it is, what it implies in plain terms (e.g. "debt payments take X of each unit of income, leaving Y after essentials"), what it would take to change it, and ask for the owner's own target. Sensitivity beats verdicts: show net cashflow at conservative income, with a rate rise, after losing the largest income source.

## Expense analysis
Rank expense lines by monthly amount and share of income; separate fixed commitments (rent, premiums) from adjustable ones; mark what the owner called essential; quantify only changes the owner proposes (e.g. "if X3 fell by the amount you named, net cashflow becomes ..." computed by re-running the script on an edited file). Do not set category budgets from remembered percentage rules.

## Risk register (one row per exposure; rank by what the figures show)
Columns: ID, exposure, evidence (script line), trigger, effect, what the owner can do, what is UNKNOWN.
Exposures to consider: liquidity (coverage months, gap); interest-rate (floating share, effect of `scenario --rate-shock-pp`); income concentration and volatility; debt concentration; emergency exposure (single large irregular cost, dependants, no insurance information = UNKNOWN); asset illiquidity (wealth locked in one asset); collateral risk (secured debt plus a shortfall scenario); contract risk (unknown early-repayment, floating reset rules, penalties); data risk (unverified figures). Financial fragility summary = which shocks produce a first shortfall month and how soon, from `scenario` runs, not an adjective.
