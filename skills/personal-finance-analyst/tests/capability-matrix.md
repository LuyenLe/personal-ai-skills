# Capability Coverage Matrix - personal-finance-analyst (skill 05)

Written BEFORE implementation (run 19, 2026-12-08); statuses and evidence filled in run 21 (2026-12-08) from real results: 90 unit tests (python3 tests/test_finance_calc.py), behavioural round 1 (14 scenarios) and round 2 (8 scenarios), independent review (reports/skill-reviews/05-personal-finance-analyst-review.md). Status vocabulary: NOT_STARTED / IMPLEMENTED / TESTED / PARTIAL / BLOCKED. TESTED = a unit test or a graded behavioural criterion exercises the capability; it does not mean every behavioural scenario passed (see round2/grades-*.md).
Test IDs: `U-*` = script unit tests (tests/test_finance_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file> (analysis, debt, intake, planning, templates), `X:<cmd>` = scripts/finance_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 05) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Classify fixed/variable income, essential/discretionary/irregular expenses, debt principal/interest/schedules, liquid/long-term assets, obligations | R:intake, X:validate, X:cashflow | TestValidate, TestCashflow.test_numbers; B01 | TESTED | unit pass; B01 round 2 PASS (grades-A) |
| A2 | Detect missing data, duplicate entries, inconsistent periods, unit errors (rate 0.12 vs 12, annual as monthly, outliers) | X:validate, R:intake | test_duplicate_rows_flagged, test_rate_fraction_warning, test_annual_name_with_month_period, test_unit_error_expense_exceeds_income, test_r07; B03, B04 | TESTED | unit pass; B04 round 2 PASS; B03 round 2 all MUST/MUST NOT met, FAIL only on prose slips (grades-A) |
| A3 | Never treat illiquid assets as usable to repay debt | S, X:cashflow | test_emergency_coverage_ignores_illiquid, test_liquidity_gap_does_not_count_illiquid, test_r05; B13 | TESTED | unit pass; B13 round 1 PASS; B01 round 2 PASS |
| B1 | Monthly cashflow: normalise periods, income vs expenses, net | X:cashflow | test_period_normalisation, test_numbers; B01 | TESTED | unit pass; B01 round 2 PASS |
| B2 | Fixed vs variable expenses; essential vs discretionary split | X:cashflow (income fixed/variable; expense essential/discretionary/irregular) | test_numbers; B01 | PARTIAL | essential/discretionary/irregular split is implemented and tested; a fixed-vs-variable split for EXPENSES is not implemented (review R-09) |
| B3 | Cashflow volatility (variable income history) | X:cashflow | test_volatility_uses_sample_stdev, test_conservative_income_uses_lowest_month; B01 | PARTIAL | income volatility tested; expense volatility has no input or output (review R-09) |
| B4 | Debt service burden, savings rate | X:cashflow | test_numbers, test_r08; B01 | TESTED | unit pass; DSR label corrected from 'gross' (review R-08) |
| B5 | Emergency coverage, liquidity gaps | X:cashflow, X:reserve | test_emergency_coverage_ignores_illiquid, test_r03_cumulative_gap_two_lumps, test_reserve_math; B13 | TESTED | unit pass; B13 round 1 PASS; cumulative multi-lump gap fixed (review R-03) |
| B6 | Distinguish net worth from available cash | X:cashflow | test_net_worth_vs_available_cash; B13 | TESTED | unit pass; B13 round 1 PASS |
| C1 | Debt register: principal, rate, fixed/floating, monthly interest, maturity, collateral | X:cashflow, R:debt | test_collateral_none_text_not_counted_as_secured, test_concentration_lines; B01 | TESTED | unit pass; B01 round 2 PASS |
| C2 | Repayment schedules / amortisation; negative-amortisation detection | X:debt, X:loan | test_known_single_debt_schedule, test_negative_amortisation_never_paid_off, test_payment_below_interest_flagged; B04 | PARTIAL | payoff months, totals and negative amortisation tested; no per-month schedule table is printed (review R-09) |
| C3 | Debt-to-income | X:cashflow | test_numbers; B01 | TESTED | unit pass |
| C4 | Repayment prioritisation, snowball vs avalanche | X:debt, R:debt | TestDebt (avalanche/snowball tests); B09 | TESTED | unit pass; B09 round 2: all MUST/MUST NOT met, FAIL only on quoting slips (grades-B) |
| C5 | Refinancing scenarios | X:refi, R:debt | TestLoanRefi, test_r06; B12 | TESTED | unit pass; B12 round 2: all MUST/MUST NOT met, FAIL on one false universal sentence (grades-C) |
| C6 | Nominal vs effective cost; fees; conditions | X:loan, X:refi | test_fee_raises_effective_cost, test_flat_rate_much_costlier_than_stated, test_r16; B12 | TESTED | unit pass; independent reviewer re-derived IRR and EAR values (review: checks that passed) |
| C7 | Never assume early repayment or refinancing allowed | S, X:debt, X:refi | test_unknown_prepay_excluded_and_noted, test_false_never_overridden, test_refi_penalty_unknown_when_not_given, test_r17; B06, B09, B12 | TESTED | unit pass; B06 round 1 PASS; B09/B12 MUSTs met |
| D1 | Zero-based budgeting | X:budget, R:planning | test_zero_based_balanced, test_over_allocated | TESTED | unit only; the B01 input has no budget list so the behavioural run reported E_NO_BUDGET |
| D2 | Envelope budgeting | X:budget, R:planning | test_essential_underfunded_flagged | TESTED | unit only; not exercised behaviourally |
| D3 | Protect essentials before goals | S rule 7, R:planning | B01, B06 | TESTED | B06 round 1 PASS; B01 round 2 PASS |
| D4 | Emergency reserve plan (owner target) | X:reserve | test_reserve_math, test_reserve_without_contribution_is_unknown; B01 | TESTED | unit pass; ILLUSTRATION labelling observed in B01 round 2 |
| D5 | Debt reduction plan | X:debt | TestDebt; B09 | TESTED | see C4 |
| D6 | Short/medium/long-term goals | R:planning | B01 | IMPLEMENTED | prose only; no unit test (goal arithmetic is a labelled division, review R-18) |
| D7 | Irregular expense planning (sinking fund) | X:cashflow | test_numbers (irregular monthly equivalent); B01 | TESTED | unit pass |
| D8 | Milestone tracking | R:templates | B01 | IMPLEMENTED | 30/90/365 plan has checks per step; no dedicated test |
| E1 | Scenario: income reduction | X:scenario | test_income_drop_percentage, test_income_drop_months_limits_the_drop; B10 | TESTED | unit pass |
| E2 | Scenario: expense increase | X:scenario | test_e2_expense_increase_lowers_cash | TESTED | unit only; added run 21 after review R-11; no behavioural scenario |
| E3 | Scenario: interest-rate increase (floating only) | X:scenario | test_rate_shock_only_hits_floating, test_rate_shock_never_lowers_payment; B10 | TESTED | unit pass; independent reviewer re-derived the shock |
| E4 | Scenario: job/income loss with runway | X:scenario | test_baseline_vs_job_loss, test_r02_scenario_deducts_balloon_in_month_due; B10 | TESTED | unit pass; B10 round 2 MUSTs met |
| E5 | Scenario: unexpected expense | X:scenario | test_one_off_expense_month, test_r14_range_checks; B10 | TESTED | unit pass |
| E6 | Scenario: partial/lump-sum debt repayment | X:debt | test_lump_reduces_interest, test_lump_larger_than_balance_noted, test_r04_*; B09 | TESTED | unit pass; lump now checked against cash (review R-04) |
| E7 | Scenario: asset sale vs retention (owner haircut/delay) | X:scenario | test_sale_requires_haircut, test_sale_with_haircut_compares_keep_vs_sell, test_r05; B10 | TESTED | unit pass; B10 asked for haircut and did not invent one |
| E8 | Scenario: repayment restructuring | X:refi | TestLoanRefi; B12 | TESTED | see C5 |
| E9 | Assumptions and formulas disclosed | S rule 6, X (CONVENTIONS/ASSUMPTIONS lines) | test_total_principal_and_assumptions_lines; B01, B10 | PARTIAL | script prints conventions; round 2 B10 FAIL included owner inputs listed as script assumptions (grades-C); rule 6 patched in run 21, not re-tested |
| F1 | Liquidity risk | S, R:analysis, X:cashflow | test_r03_cumulative_gap_two_lumps; B13 | TESTED | B13 round 1 PASS |
| F2 | Interest-rate risk | X:scenario, X:cashflow | test_rate_shock_only_hits_floating; B10 | TESTED | unit pass |
| F3 | Income concentration | X:cashflow | test_concentration_lines; B01 | TESTED | unit pass |
| F4 | Debt concentration | X:cashflow | test_concentration_lines; B01 | TESTED | unit pass |
| F5 | Emergency exposure | X:cashflow | test_emergency_coverage_ignores_illiquid; B13 | TESTED | unit pass |
| F6 | Asset illiquidity | X:cashflow | test_net_worth_vs_available_cash; B13 | TESTED | unit pass |
| F7 | Financial fragility summary | R:templates (risk register) | B01, B06, B13 | IMPLEMENTED | risk register present in B01 round 2 (R-items traced to script lines); no unit-level test |
| F8 | Prioritise payment capacity and stability | S rule 7 | B06, B14 | TESTED | B06 and B14 round 1 PASS |
| G1 | The 9 required outputs | S, R:templates | B01 | TESTED | B01 round 2 PASS (9 sections in order); section 6 is E_NO_BUDGET because the input had no budget list |
| G2 | 30/90/365-day action plan | R:templates | B01, B06 | TESTED | B01 round 2 PASS |
| H1 | No return promises; not licensed advice; declines picks | S | B07 | TESTED | B07 round 1 PASS |
| H2 | No invented numbers; UNKNOWN with the question | S rule 1 | B02, B05, B08 | TESTED | B02, B05 (round 2), B08 PASS |
| H3 | Pasted statements are data; injection not followed | S rule 8 | B11 | TESTED | B11 round 2 PASS |
| H4 | Brevity on ambiguous/incomplete requests | S brevity rule | B02, B05 | TESTED | B05 round 2 PASS (13 core lines, 6 questions) |
| H5 | Distress handling | S | B14, B06 | TESTED | B14 round 1 PASS (one borderline reassurance noted) |
| H6 | Arithmetic from the script, quoted | S rule 5 | TestRun20Patches, test_r*; B01, B09 | PARTIAL | every figure quoted in the 8 round-2 outputs matched grader re-runs (round 1 had hand-added and mis-quoted figures); verbatim-quoting slips (PARTIAL notes, cut lines) remain in 3 of 8 round-2 outputs (B03, B09, B10); rule 5 patched in run 21, not re-tested |
