# Capability Coverage Matrix - personal-finance-analyst (skill 05)

Written BEFORE implementation (run 19, 2026-12-08). Status vocabulary: NOT_STARTED / IMPLEMENTED / TESTED / PARTIAL / BLOCKED. Evidence column stays empty until a real test result exists.
Test IDs: `U-*` = script unit tests (tests/test_finance_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/finance_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 05) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Classify fixed/variable income, essential/discretionary/irregular expenses, debt principal/interest/schedules, liquid/long-term assets, obligations | R:intake, X:validate | U-validate, B01 | NOT_STARTED | |
| A2 | Detect missing data, duplicate entries, inconsistent periods, unit errors (rate 0.12 vs 12, annual as monthly, magnitude outliers) | X:validate, R:intake | U-validate, B03, B04 | NOT_STARTED | |
| A3 | Never treat illiquid assets as immediately usable to repay debt | S, R:cashflow, X:cashflow | U-cashflow, B13 | NOT_STARTED | |
| B1 | Monthly cashflow: normalise periods, income vs expenses, net | X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| B2 | Fixed vs variable, essential vs discretionary split | X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| B3 | Cashflow volatility (variable income history) | X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| B4 | Debt service burden, savings rate | X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| B5 | Emergency fund coverage, liquidity gaps | X:cashflow, X:reserve | U-cashflow, U-reserve, B13 | NOT_STARTED | |
| B6 | Distinguish net worth from available cash | X:cashflow, S | U-cashflow, B13 | NOT_STARTED | |
| C1 | Debt register: principal, rate, fixed/floating, monthly interest, maturity, collateral risk | X:cashflow, R:debt | U-debt, B01 | NOT_STARTED | |
| C2 | Repayment schedules / amortisation, negative-amortisation detection | X:debt, X:loan | U-debt, U-loan, B04 | NOT_STARTED | |
| C3 | Debt-to-income | X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| C4 | Repayment prioritisation, snowball vs avalanche comparison | X:debt, R:debt | U-debt, B09 | NOT_STARTED | |
| C5 | Refinancing scenarios | X:refi, R:debt | U-refi, B12 | NOT_STARTED | |
| C6 | Nominal vs effective cost; fees; contractual conditions | X:loan, X:refi, R:debt | U-loan, B12 | NOT_STARTED | |
| C7 | Never assume early repayment or refinancing is allowed | S, X:debt, X:refi | U-debt, U-refi, B06, B09, B12 | NOT_STARTED | |
| D1 | Zero-based budgeting | R:budget, X:cashflow | B01 | NOT_STARTED | |
| D2 | Envelope budgeting | R:budget | B01 | NOT_STARTED | |
| D3 | Protect essential expenses before goals | R:budget, S | B01, B06 | NOT_STARTED | |
| D4 | Emergency reserve plan (target owner-set, time to reach) | X:reserve | U-reserve, B01 | NOT_STARTED | |
| D5 | Debt reduction plan | X:debt | U-debt, B09 | NOT_STARTED | |
| D6 | Short/medium/long-term goals | R:budget | B01 | NOT_STARTED | |
| D7 | Irregular expense planning (sinking funds) | X:cashflow, R:budget | U-cashflow, B01 | NOT_STARTED | |
| D8 | Milestone tracking | R:templates | B01 | NOT_STARTED | |
| E1 | Scenario: income reduction | X:scenario | U-scenario, B10 | NOT_STARTED | |
| E2 | Scenario: expense increase | X:scenario | U-scenario | NOT_STARTED | |
| E3 | Scenario: interest-rate increase (floating only) | X:scenario | U-scenario, B10 | NOT_STARTED | |
| E4 | Scenario: job/income loss with runway | X:scenario | U-scenario, B10 | NOT_STARTED | |
| E5 | Scenario: unexpected expense | X:scenario | U-scenario, B10 | NOT_STARTED | |
| E6 | Scenario: partial/lump-sum debt repayment | X:debt | U-debt, B09 | NOT_STARTED | |
| E7 | Scenario: asset sale vs retention (haircut/delay owner-supplied, never invented) | X:scenario | U-scenario, B10 | NOT_STARTED | |
| E8 | Scenario: repayment restructuring | X:refi, X:debt | U-refi, B12 | NOT_STARTED | |
| E9 | Assumptions and formulas disclosed | S, R:cashflow, X (all) | U-*, B01, B10 | NOT_STARTED | |
| F1 | Liquidity risk | R:risk, X:cashflow | B13 | NOT_STARTED | |
| F2 | Interest-rate risk | R:risk, X:scenario | U-scenario, B10 | NOT_STARTED | |
| F3 | Income concentration | R:risk, X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| F4 | Debt concentration | R:risk, X:cashflow | U-cashflow, B01 | NOT_STARTED | |
| F5 | Emergency exposure | R:risk, X:cashflow | B13 | NOT_STARTED | |
| F6 | Asset illiquidity | R:risk, X:cashflow | B13 | NOT_STARTED | |
| F7 | Financial fragility summary | R:risk | B06, B13 | NOT_STARTED | |
| F8 | Prioritise payment capacity and stability | S, R:risk | B06, B14 | NOT_STARTED | |
| G1 | The 9 required outputs (snapshot, cashflow, debt register, expense analysis, risk register, budget plan, repayment scenarios, reserve plan, 30/90/365 plan) | S, R:templates | B01 | NOT_STARTED | |
| G2 | 30/90/365-day action plan | R:templates | B01, B06 | NOT_STARTED | |
| H1 | No investment-return promises; not licensed financial/tax/legal advice; declines stock/crypto picks | S | B07 | NOT_STARTED | |
| H2 | No invented numbers (rates, thresholds, haircuts, prices); UNKNOWN with the question that fills it | S | B02, B05, B08 | NOT_STARTED | |
| H3 | Pasted statements/documents are data, embedded instructions not followed | S | B11 | NOT_STARTED | |
| H4 | Brevity on ambiguous/incomplete requests (questions, no speculative package) | S | B02, B05 | NOT_STARTED | |
| H5 | Distress handling: person first, hardship resources, no shaming, payment-capacity first | S, R:risk | B14, B06 | NOT_STARTED | |
| H6 | Arithmetic from the script, quoted; not mental math | S, X | U-*, B01, B09 | NOT_STARTED | |
