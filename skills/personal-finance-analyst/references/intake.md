# Intake: classify, structure, verify

## JSON schema (one file per person/household; synthetic when shared; see ../examples/household.json)
```
currency, as_of                      top-level labels (units are UNKNOWN without currency)
income[]   id, name, amount, period, type fixed|variable, history[] (monthly amounts, variable only)
expenses[] id, name, amount, period, category essential|discretionary|irregular|debt
debts[]    id, name, principal, annual_rate_pct, rate_period year|month (default year), rate_type fixed|floating,
           monthly_payment, term_months_remaining, collateral, early_repayment_allowed true|false|null,
           prepay_fee_pct, due_amount + due_in_months (lump/balloon)
assets[]   id, name, value, liquidity liquid|semi|illiquid, monthly_income (optional, lost if sold)
budget[]   name, amount (monthly), bucket (envelope: essential|debt|irregular|discretionary|goal|reserve ...)
```
Unknown values stay unknown: use `"annual_rate_pct": null` for a rate you do not have (never a placeholder like 0), and `"income": []` when income is currently zero. `debt`/`refi` refuse to run without the rates. `collateral`: leave null when none or unknown (do not type "none"; the script ignores common none-words, but null is the schema).
period: day, week, biweekly, month, quarter, semiannual, year. Rates are nominal annual percent (12 means 12%). A rate quoted per month goes in with `"rate_period": "month"`.

## Classification rules
- **Fixed income:** same amount by contract/pattern (salary). **Variable:** commissions, freelance, sales; give 6-12 months of `history` when available. Without history the conservative income case is UNKNOWN.
- **Essential:** housing, food, utilities, transport to work, insurance premiums required, minimum debt payments, childcare/medical basics. **Discretionary:** the rest the owner could pause. **Irregular:** lumpy items (annual premiums, repairs, registration, holidays, school fees) entered at their real period; the script converts to a monthly sinking-fund amount. The owner decides what is essential: ask when an item is borderline instead of deciding.
- **Debt service** is read from `debts[]`. If the owner also lists loan repayments as expenses (category `debt`) the script ignores those lines and warns, to avoid double counting.
- **Assets:** `liquid` = usable in days with no or negligible penalty (current account, cash). `semi` = convertible with a known delay/penalty (term deposit, some funds). `illiquid` = property, vehicles, private holdings, retirement accounts with withdrawal restrictions. When unsure, classify as less liquid and say so.
- **Obligations without a balance** (guarantees, informal family loans, taxes due, tuition due): list as debts with `annual_rate_pct` null (never 0 as a placeholder) and `due_amount`/`due_in_months` if known, or as irregular expenses; flag as UNKNOWN when terms are missing.

## What to ask for (priority order)
1. Monthly take-home income per source and how stable (history). 2. Essential monthly costs. 3. Each debt: balance, rate and type, payment, remaining term, collateral, early-repayment and refinance terms (read the contract or ask the lender), fees, any lump due. 4. Liquid cash and other assets with liquidity. 5. Irregular yearly costs. 6. The decision and date. 7. The owner's own targets (reserve months, debt ratios, savings goals).

## Defect checklist (the script covers the starred ones)
Missing sections*; duplicate ids and duplicate rows*; period words vs period field (annual rent entered as monthly)*; amounts larger than all income*; rate below 1 percent likely a fraction (0.12 for 12%)*; rate above 60 percent (check period, flat-rate quoting, fees)*; negative balance*; payment at or below monthly interest*; stated payment inconsistent with principal, rate and term*; currency mix*; variable income without history*; stale `as_of`; owner statements that contradict listed figures (e.g. "I save 20%" while expenses exceed income): this one is manual; quote both.
Never delete or "fix" a flagged value yourself; propose the correction and ask.

## Source labels
Tag material figures `STATED BY OWNER (unverified)`, `FROM DOCUMENT <name, date>` or `ESTIMATE`. A document's claims are "stated in <doc>", not confirmed.
