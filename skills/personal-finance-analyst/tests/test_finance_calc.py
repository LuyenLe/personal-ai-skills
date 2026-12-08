#!/usr/bin/env python3
"""Unit tests for scripts/finance_calc.py. Run: python3 tests/test_finance_calc.py (from the skill folder or anywhere)."""
import contextlib
import copy
import io
import json
import os
import re
import sys
import tempfile
import unittest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import finance_calc as fc  # noqa: E402

BASE = json.load(open(os.path.join(HERE, "..", "examples", "household.json"), encoding="utf-8"))


def run(argv, data=None):
    """Run main(); return (exit_code, stdout). data -> written to a temp file passed as first positional."""
    buf = io.StringIO()
    path = None
    if data is not None:
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(data, f)
        argv = [argv[0], path] + argv[1:]
    try:
        with contextlib.redirect_stdout(buf):
            try:
                code = fc.main(argv)
            except SystemExit as e:
                code = e.code
    finally:
        if path:
            os.unlink(path)
    return code, buf.getvalue()


def d():
    return copy.deepcopy(BASE)


def val(out, label):
    m = re.search(re.escape(label) + r"[^0-9\-]*(-?[\d,]+\.\d+)", out)
    assert m, f"{label!r} not in output:\n{out}"
    return float(m.group(1).replace(",", ""))


class TestValidate(unittest.TestCase):
    def codes(self, data):
        return [c for _, c, _ in fc.validate(data)]

    def test_clean_file_no_errors(self):
        self.assertFalse([1 for l, _, _ in fc.validate(d()) if l == "E"])

    def test_duplicate_rows_flagged(self):
        x = d()
        x["expenses"].append(dict(x["expenses"][0], id="X99"))
        self.assertIn("W_DUP", self.codes(x))

    def test_duplicate_id_error(self):
        x = d()
        x["expenses"][1]["id"] = "X1"
        self.assertIn("E_DUP_ID", self.codes(x))

    def test_rate_fraction_warning(self):
        x = d()
        x["debts"][0]["annual_rate_pct"] = 0.3
        self.assertIn("W_RATE_FRACTION", self.codes(x))

    def test_monthly_rate_period_not_flagged_as_fraction(self):
        x = d()
        x["debts"][0].update(annual_rate_pct=0.5, rate_period="month")
        self.assertNotIn("W_RATE_FRACTION", self.codes(x))

    def test_negative_balance_error(self):
        x = d()
        x["debts"][0]["principal"] = -5
        self.assertIn("E_NEG_BALANCE", self.codes(x))

    def test_payment_below_interest_flagged(self):
        x = d()
        x["debts"][0]["monthly_payment"] = 100000
        self.assertIn("W_NEG_AMORT", self.codes(x))

    def test_annual_name_with_month_period(self):
        x = d()
        x["expenses"][0].update(name="Annual rent", period="month")
        self.assertIn("W_PERIOD_SUSPECT", self.codes(x))

    def test_unit_error_expense_exceeds_income(self):
        x = d()
        x["expenses"][0]["amount"] = 900000000
        self.assertIn("W_UNIT", self.codes(x))

    def test_currency_mix_error(self):
        x = d()
        x["assets"][0]["currency"] = "USD"
        self.assertIn("E_CURRENCY_MIX", self.codes(x))

    def test_bad_period_and_missing_income(self):
        x = d()
        x["expenses"][0]["period"] = "fortnight"
        del x["income"]
        c = self.codes(x)
        self.assertIn("E_PERIOD", c)
        self.assertIn("E_NO_INCOME", c)

    def test_term_mismatch(self):
        self.assertIn("W_TERM_MISMATCH", self.codes(d()))

    def test_variable_income_without_history(self):
        x = d()
        del x["income"][1]["history"]
        self.assertIn("W_NO_HISTORY", self.codes(x))

    def test_validate_exit_code(self):
        x = d()
        del x["income"]
        self.assertEqual(run(["validate"], x)[0], 1)
        self.assertEqual(run(["validate"], d())[0], 0)


class TestCashflow(unittest.TestCase):
    def test_numbers(self):
        code, out = run(["cashflow"], d())
        self.assertEqual(code, 0)
        self.assertAlmostEqual(val(out, "INCOME monthly total="), 35_000_000)
        # irregular: 12,000,000/12 + 3,000,000/12 = 1,250,000
        self.assertAlmostEqual(val(out, "EXPENSES irregular monthly="), 1_250_000)
        self.assertAlmostEqual(val(out, "DEBT SERVICE monthly="), 13_700_000)
        self.assertAlmostEqual(val(out, "NET CASHFLOW monthly = income - expenses - debt service ="), -2_350_000)
        self.assertIn("-6.71%", out)
        self.assertIn("39.14%", out)

    def test_net_worth_vs_available_cash(self):
        _, out = run(["cashflow"], d())
        self.assertAlmostEqual(val(out, "NET WORTH = assets - debt principal ="), 574_000_000)
        self.assertAlmostEqual(val(out, "AVAILABLE CASH (liquid assets only; semi-liquid and illiquid are NOT counted) ="), 18_000_000)

    def test_emergency_coverage_ignores_illiquid(self):
        _, out = run(["cashflow"], d())
        self.assertIn("EMERGENCY COVERAGE = available cash / must-pay outflow = 0.56 months", out)

    def test_conservative_income_uses_lowest_month(self):
        _, out = run(["cashflow"], d())
        self.assertAlmostEqual(val(out, "CONSERVATIVE INCOME = fixed + lowest observed month of each variable source ="), 31_000_000)

    def test_volatility_uses_sample_stdev(self):
        import statistics
        h = BASE["income"][1]["history"]
        _, out = run(["cashflow"], d())
        self.assertIn(f"sample-stdev={statistics.stdev(h):,.2f}", out)

    def test_period_normalisation(self):
        x = d()
        x["income"] = [{"id": "I1", "name": "Weekly job", "amount": 1000, "period": "week", "type": "fixed"}]
        x["debts"], x["expenses"] = [], []
        _, out = run(["cashflow"], x)
        self.assertAlmostEqual(val(out, "INCOME monthly total="), 1000 * 52 / 12, places=2)

    def test_debt_category_expense_not_double_counted(self):
        x = d()
        x["expenses"].append({"id": "X50", "name": "Loan repayments", "amount": 5000000, "period": "month", "category": "debt"})
        _, out = run(["cashflow"], x)
        self.assertIn("W_DEBT_DOUBLE", out)
        self.assertAlmostEqual(val(out, "DEBT SERVICE monthly="), 13_700_000)

    def test_concentration_lines(self):
        _, out = run(["cashflow"], d())
        self.assertIn("80.00% of income", out)
        self.assertIn("floating-rate 91.46%", out)
        self.assertIn("secured by collateral 91.46%", out)

    def test_liquidity_gap_does_not_count_illiquid(self):
        x = d()
        x["debts"][0].update(due_amount=100_000_000, due_in_months=6)
        _, out = run(["cashflow", "--horizon", "12"], x)
        # net cashflow negative -> only liquid 18,000,000 funds it
        self.assertIn("funding from available cash + positive net cashflow x months = 18,000,000.00; gap = 82,000,000.00", out)
        self.assertIn("converting them takes time", out)

    def test_refuses_on_errors(self):
        x = d()
        del x["income"]
        code, out = run(["cashflow"], x)
        self.assertEqual(code, 1)
        self.assertNotIn("NET CASHFLOW", out)

    def test_unknown_conservative_income_without_history(self):
        x = d()
        del x["income"][1]["history"]
        _, out = run(["cashflow"], x)
        self.assertIn("UNKNOWN conservative income", out)


class TestBudgetReserve(unittest.TestCase):
    def budget(self, items):
        x = d()
        x["budget"] = items
        return run(["budget"], x)

    def test_zero_based_balanced(self):
        code, out = self.budget([{"name": "needs", "amount": 18_300_000, "bucket": "essential"},
                                 {"name": "debts", "amount": 13_700_000, "bucket": "debt"},
                                 {"name": "sinking", "amount": 1_250_000, "bucket": "irregular"},
                                 {"name": "fun", "amount": 1_750_000, "bucket": "discretionary"}])
        self.assertEqual(code, 0)
        self.assertIn("every unit has a job", out)
        self.assertNotIn("E_ESSENTIAL", out)

    def test_essential_underfunded_flagged(self):
        _, out = self.budget([{"name": "needs", "amount": 10_000_000, "bucket": "essential"}])
        self.assertIn("E_ESSENTIAL_UNDERFUNDED", out)
        self.assertIn("E_DEBT_UNDERFUNDED", out)
        self.assertIn("UNALLOCATED surplus", out)

    def test_over_allocated(self):
        _, out = self.budget([{"name": "x", "amount": 99_000_000, "bucket": "essential"}])
        self.assertIn("OVER-ALLOCATED", out)

    def test_no_budget_error(self):
        self.assertEqual(run(["budget"], d())[0], 1)

    def test_reserve_math(self):
        code, out = run(["reserve", "--target-months", "6", "--contribution", "2000000"], d())
        self.assertEqual(code, 0)
        self.assertAlmostEqual(val(out, "target amount="), 192_000_000)
        self.assertAlmostEqual(val(out, "gap="), 174_000_000)
        self.assertIn("= 87", out)

    def test_reserve_without_contribution_is_unknown(self):
        _, out = run(["reserve", "--target-months", "3", "--basis", "essential"], d())
        self.assertIn("UNKNOWN time to target", out)
        self.assertAlmostEqual(val(out, "target amount="), 3 * 18_300_000)


class TestDebt(unittest.TestCase):
    def two(self, allowed_big=True):
        return {"currency": "X", "as_of": "2026-12-01",
                "income": [{"id": "I", "name": "Pay", "amount": 10000, "period": "month", "type": "fixed"}],
                "expenses": [{"id": "E", "name": "Living", "amount": 3000, "period": "month", "category": "essential"}],
                "debts": [{"id": "BIG", "name": "Big low-rate", "principal": 10000, "annual_rate_pct": 6, "rate_type": "fixed", "monthly_payment": 300, "early_repayment_allowed": allowed_big},
                          {"id": "SMALL", "name": "Small high-rate", "principal": 3000, "annual_rate_pct": 20, "rate_type": "fixed", "monthly_payment": 100, "early_repayment_allowed": True}],
                "assets": [{"id": "A", "name": "Cash", "value": 1000, "liquidity": "liquid"}]}

    def test_avalanche_never_costs_more_than_snowball_on_this_case(self):
        # Here the small debt also has the higher rate, so both strategies tie.
        code, out = run(["debt", "--extra", "200"], self.two())
        self.assertEqual(code, 0)
        self.assertIn("cost the same", out)

    def test_avalanche_beats_snowball_when_big_debt_has_higher_rate(self):
        x = self.two()
        x["debts"][0]["annual_rate_pct"] = 24
        x["debts"][1]["annual_rate_pct"] = 6
        _, out = run(["debt", "--extra", "400"], x)
        self.assertRegex(out, r"COMPARE avalanche costs [\d,\.]+ less")

    def test_unknown_prepay_excluded_and_noted(self):
        x = self.two(allowed_big=None)
        _, out = run(["debt", "--extra", "200"], x)
        self.assertIn("debt BIG excluded from extra payments: early_repayment_allowed is unknown", out)

    def test_assume_flag_labels_assumption(self):
        x = self.two(allowed_big=None)
        _, out = run(["debt", "--extra", "200", "--assume-prepay-allowed"], x)
        self.assertIn("ASSUMPTION debt BIG: early repayment treated as allowed", out)

    def test_false_never_overridden(self):
        x = self.two(allowed_big=False)
        _, out = run(["debt", "--extra", "200", "--assume-prepay-allowed"], x)
        self.assertIn("early_repayment_allowed is false", out)

    def test_lump_to_disallowed_debt_refused(self):
        x = self.two(allowed_big=None)
        code, out = run(["debt", "--lump", "1000", "--lump-target", "BIG"], x)
        self.assertEqual(code, 1)
        self.assertIn("E_PREPAY_NOT_ALLOWED", out)

    def test_lump_reduces_interest(self):
        _, a = run(["debt", "--extra", "0"], self.two())
        _, b = run(["debt", "--extra", "0", "--lump", "2000", "--lump-target", "SMALL"], self.two())
        ia = float(re.search(r"AVALANCHE extra=[\d,\.]+/month lump=[\d,\.]+: months=\d+ total-interest=([\d,\.]+)", a).group(1).replace(",", ""))
        ib = float(re.search(r"AVALANCHE extra=[\d,\.]+/month lump=[\d,\.]+: months=\d+ total-interest=([\d,\.]+)", b).group(1).replace(",", ""))
        self.assertLess(ib, ia)

    def test_known_single_debt_schedule(self):
        # 1200 at 12%/yr, payment 106.62 (12-month annuity): total interest ~ 79.4
        pay = round(fc.annuity(1200, 0.01, 12), 2)
        x = {"currency": "X", "as_of": "d", "income": [{"id": "I", "name": "P", "amount": 1000, "period": "month", "type": "fixed"}],
             "expenses": [], "assets": [{"id": "A", "name": "c", "value": 1, "liquidity": "liquid"}],
             "debts": [{"id": "D", "name": "d", "principal": 1200, "annual_rate_pct": 12, "monthly_payment": pay, "rate_type": "fixed", "early_repayment_allowed": True}]}
        _, out = run(["debt"], x)
        m = re.search(r"BASELINE.*months=(\d+).*total-interest=([\d,\.]+)", out)
        self.assertEqual(int(m.group(1)), 12)
        self.assertAlmostEqual(float(m.group(2).replace(",", "")), pay * 12 - 1200, delta=1.0)

    def test_negative_amortisation_never_paid_off(self):
        x = self.two()
        x["debts"][0]["monthly_payment"] = 10  # below interest 50
        _, out = run(["debt", "--max-months", "60"], x)
        self.assertIn("W_NEG_AMORT", out)
        self.assertIn("NOT paid off", out)

    def test_extra_unaffordable_warning(self):
        x = self.two()
        x["expenses"][0]["amount"] = 9900
        _, out = run(["debt", "--extra", "500"], x)
        self.assertIn("W_EXTRA_UNAFFORDABLE", out)

    def test_idle_capacity_reported(self):
        x = self.two()
        x["debts"][0]["early_repayment_allowed"] = False
        _, out = run(["debt", "--extra", "500"], x)
        self.assertIn("had no debt eligible for extra payments", out)

    def test_prepay_fee_counted(self):
        x = self.two()
        x["debts"][1]["prepay_fee_pct"] = 2
        _, out = run(["debt", "--extra", "400"], x)
        self.assertRegex(out, r"prepay-fees=[1-9]")


class TestLoanRefi(unittest.TestCase):
    def test_annuity_payment_known_value(self):
        # 100,000 at 12% for 12 months -> 8,884.88
        self.assertAlmostEqual(fc.annuity(100000, 0.01, 12), 8884.88, places=2)

    def test_loan_no_fee_effective_equals_ear(self):
        _, out = run(["loan", "--principal", "100000", "--rate", "12", "--term", "12"])
        self.assertIn("effective annual from monthly compounding of the stated rate = 12.68%", out)
        self.assertIn("effective annual = 12.68%", out)

    def test_fee_raises_effective_cost(self):
        _, a = run(["loan", "--principal", "100000", "--rate", "12", "--term", "12"])
        _, b = run(["loan", "--principal", "100000", "--rate", "12", "--term", "12", "--fee-pct", "2"])
        ea = float(re.search(r"all-in.*effective annual = ([\d\.]+)%", a).group(1))
        eb = float(re.search(r"all-in.*effective annual = ([\d\.]+)%", b).group(1))
        self.assertGreater(eb, ea + 1.0)

    def test_flat_rate_much_costlier_than_stated(self):
        _, out = run(["loan", "--principal", "100000", "--rate", "12", "--term", "12", "--flat"])
        self.assertIn("payment = P/n + P x rate/12 = 9,333.33", out)
        eff = float(re.search(r"all-in.*effective annual = ([\d\.]+)%", out).group(1))
        self.assertGreater(eff, 20.0)

    def test_loan_bad_args(self):
        self.assertEqual(run(["loan", "--principal", "0", "--rate", "5", "--term", "12"])[0], 1)

    def test_refi_longer_term_costs_more_overall(self):
        _, out = run(["refi", "--balance", "100000000", "--rate", "12", "--term", "60", "--new-rate", "9", "--new-term", "84", "--new-fee-pct", "1.5"])
        self.assertIn("PAYMENT CHANGE monthly = -615,536.94 (lower)", out)
        m = re.search(r"COST TO FINAL PAYOFF:.*difference = (-?[\d,\.]+)", out)
        self.assertGreater(float(m.group(1).replace(",", "")), 0)
        self.assertIn("UNKNOWN eligibility", out)
        self.assertIn("is longer than the current remaining 60", out)

    def test_refi_same_term_lower_rate_saves(self):
        _, out = run(["refi", "--balance", "100000000", "--rate", "12", "--term", "60", "--new-rate", "9", "--new-term", "60", "--new-fee-pct", "1"])
        m = re.search(r"COST TO FINAL PAYOFF:.*difference = (-?[\d,\.]+)", out)
        self.assertLess(float(m.group(1).replace(",", "")), 0)
        self.assertIn("BREAK-EVEN on fees", out)

    def test_refi_penalty_counted(self):
        _, out = run(["refi", "--balance", "100000", "--rate", "12", "--term", "12", "--new-rate", "11", "--new-term", "12", "--prepay-penalty-pct", "3"])
        self.assertIn("prepayment penalty=3,000.00", out)

    def test_refi_negative_amortisation_error(self):
        code, out = run(["refi", "--balance", "100000", "--rate", "12", "--payment", "500", "--new-rate", "9", "--new-term", "12"])
        self.assertEqual(code, 1)
        self.assertIn("E_NEG_AMORT", out)


class TestScenario(unittest.TestCase):
    def test_baseline_vs_job_loss(self):
        x = d()
        x["debts"] = []
        x["assets"][0]["value"] = 30_000_000
        _, out = run(["scenario", "--job-loss-months", "3", "--residual-income", "0", "--essential-only", "--horizon", "6"], x)
        self.assertIn("SCENARIO: first month cash < 0 = month 2", out)
        self.assertIn("BASELINE (no shock): first month cash < 0 = none within horizon", out)

    def test_rate_shock_only_hits_floating(self):
        x = d()
        _, a = run(["scenario", "--rate-shock-pp", "0", "--horizon", "12"], x)
        _, b = run(["scenario", "--rate-shock-pp", "3", "--horizon", "12"], x)
        ea = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", a).group(1).replace(",", ""))
        eb = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", b).group(1).replace(",", ""))
        self.assertLess(eb, ea)
        y = d()
        y["debts"][2]["rate_type"] = "fixed"
        _, c = run(["scenario", "--rate-shock-pp", "3", "--horizon", "12"], y)
        ec = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", c).group(1).replace(",", ""))
        _, c0 = run(["scenario", "--rate-shock-pp", "0", "--horizon", "12"], y)
        ec0 = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", c0).group(1).replace(",", ""))
        self.assertAlmostEqual(ec, ec0, places=2)

    def test_shock_applies_to_floating_rate_only(self):
        fixed = {"annual_rate_pct": 12, "rate_type": "fixed"}
        floating = {"annual_rate_pct": 12, "rate_type": "floating"}
        unknown = {"annual_rate_pct": 12}
        self.assertAlmostEqual(fc.debt_rate_month(fixed, 3), 0.01)
        self.assertAlmostEqual(fc.debt_rate_month(unknown, 3), 0.01)
        self.assertAlmostEqual(fc.debt_rate_month(floating, 3), 0.0125)

    def test_one_off_expense_month(self):
        x = d()
        x["debts"], x["expenses"] = [], []
        _, out = run(["scenario", "--one-off", "50000000", "--one-off-month", "3", "--horizon", "4"], x)
        # income 35m/month, cash 18m -> month 3: 18 + 105 - 50 = 73 -> no shortfall
        self.assertIn("SCENARIO: first month cash < 0 = none within horizon", out)
        _, out2 = run(["scenario", "--one-off", "500000000", "--one-off-month", "3", "--horizon", "4"], x)
        self.assertIn("first month cash < 0 = month 3", out2.split("SCENARIO:")[1])

    def test_income_drop_percentage(self):
        x = d()
        x["debts"], x["expenses"] = [], []
        _, out = run(["scenario", "--income-drop-pct", "50", "--horizon", "2"], x)
        # cash 18m + 17.5m + 17.5m = 53m
        self.assertAlmostEqual(val(out.split("SCENARIO:")[1], "cash at month 2 ="), 53_000_000)

    def test_sale_requires_haircut(self):
        code, out = run(["scenario", "--sell", "A3"], d())
        self.assertEqual(code, 1)
        self.assertIn("UNKNOWN asset sale needs --haircut-pct", out)

    def test_sale_with_haircut_compares_keep_vs_sell(self):
        _, out = run(["scenario", "--sell", "A2", "--haircut-pct", "5", "--sell-delay-months", "1", "--horizon", "6"], d())
        self.assertIn("SCENARIO keep asset", out)
        self.assertIn("SCENARIO sell asset", out)
        self.assertIn("proceeds 38,000,000.00", out)

    def test_secured_debt_shortfall_note(self):
        _, out = run(["scenario", "--job-loss-months", "6", "--residual-income", "0", "--horizon", "6"], d())
        self.assertIn("collateral at risk", out)

    def test_file_error(self):
        code, out = run(["cashflow", "/nonexistent.json"])
        self.assertEqual(code, 1)
        self.assertIn("E_FILE", out)


class TestRound1Fixes(unittest.TestCase):
    def test_long_term_loan_no_crash(self):
        code, out = run(["loan", "--principal", "600000000", "--rate", "11", "--term", "240"])
        self.assertEqual(code, 0)
        self.assertIn("EFFECTIVE COST all-in", out)

    def test_rate_shock_never_lowers_payment(self):
        x = d()
        x["debts"][2]["monthly_payment"] = 8_500_000  # below annuity: W_TERM_MISMATCH case
        _, a = run(["scenario", "--rate-shock-pp", "0", "--horizon", "12"], x)
        _, b = run(["scenario", "--rate-shock-pp", "2", "--horizon", "12"], x)
        ea = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", a).group(1).replace(",", ""))
        eb = float(re.search(r"SCENARIO: .*cash at month 12 = (-?[\d,\.]+)", b).group(1).replace(",", ""))
        self.assertLess(eb, ea)

    def test_lump_larger_than_balance_noted(self):
        x = TestDebt().two()
        _, out = run(["debt", "--lump", "5000", "--lump-target", "SMALL"], x)
        self.assertIn("is larger than the balance of SMALL", out)
        self.assertIn("2,000.00 of it is not applied", out)

    def test_empty_income_is_warning_not_error(self):
        x = d()
        x["income"] = []
        codes = [c for _, c, _ in fc.validate(x)]
        self.assertIn("W_ZERO_INCOME", codes)
        self.assertNotIn("E_NO_INCOME", codes)
        code, out = run(["cashflow"], x)
        self.assertEqual(code, 0)
        x2 = d()
        del x2["income"]
        self.assertIn("E_NO_INCOME", [c for _, c, _ in fc.validate(x2)])

    def test_unknown_rate_is_unknown_not_zero(self):
        x = d()
        x["debts"][0]["annual_rate_pct"] = None
        codes = [c for _, c, _ in fc.validate(x)]
        self.assertIn("W_RATE_UNKNOWN", codes)
        _, out = run(["cashflow"], x)
        self.assertIn("rate=UNKNOWN", out)
        code, out2 = run(["debt"], x)
        self.assertEqual(code, 1)
        self.assertIn("E_RATE_UNKNOWN", out2)

    def test_monthly_rate_shows_annualised(self):
        x = d()
        x["debts"][0].update(annual_rate_pct=4, rate_period="month")
        _, out = run(["cashflow"], x)
        self.assertIn("(= 48% nominal annual)", out)


class TestRun20Patches(unittest.TestCase):
    def test_collateral_none_text_not_counted_as_secured(self):
        x = copy.deepcopy(BASE)
        x["debts"][2]["collateral"] = "none stated"
        _, out = run(["cashflow"], x)
        self.assertNotIn("secured by collateral 91.46%", out)
        self.assertIn("I_COLLATERAL", out)

    def test_total_principal_and_assumptions_lines(self):
        _, out = run(["cashflow"], copy.deepcopy(BASE))
        self.assertIn("TOTAL DEBT PRINCIPAL =", out)
        self.assertIn("ASSUMPTIONS no inflation", out)

    def test_expenses_exceed_income_names_largest_line(self):
        x = copy.deepcopy(BASE)
        x["expenses"].append({"id": "X99", "name": "Big", "amount": 900_000_000, "period": "month", "category": "essential"})
        _, out = run(["cashflow"], x)
        self.assertIn("largest line X99", out)

    def test_refi_penalty_unknown_when_not_given(self):
        _, out = run(["refi", "--balance", "100000", "--rate", "12", "--term", "12", "--new-rate", "11", "--new-term", "12"])
        self.assertIn("penalty=UNKNOWN", out)
        self.assertIn("EXCLUDES interest still to be paid", out)

    def test_reserve_does_not_claim_owner_set(self):
        _, out = run(["reserve", "--target-months", "3"], copy.deepcopy(BASE))
        self.assertNotIn("owner-set", out)


def mini(**kw):
    x = {"currency": "VND", "as_of": "2026-12-01",
         "income": [{"id": "I1", "name": "Salary", "amount": 1000, "period": "month", "type": "fixed"}],
         "expenses": [{"id": "X1", "name": "Food", "amount": 1000, "period": "month", "category": "essential"}],
         "debts": [], "assets": [{"id": "A1", "name": "Cash", "value": 1000, "liquidity": "liquid"}]}
    x.update(kw)
    return x


def lump_debt(i, amt, m, bal=1000):
    return {"id": i, "name": "Loan " + i, "principal": bal, "annual_rate_pct": 12, "rate_type": "fixed", "monthly_payment": 0.0 + 1,
            "due_amount": amt, "due_in_months": m, "early_repayment_allowed": None, "collateral": "none"}


class TestReview05(unittest.TestCase):
    """Regression tests for independent review findings R-02..R-17 (run 21)."""

    def test_r02_scenario_deducts_balloon_in_month_due(self):
        x = mini(debts=[lump_debt("D1", 1200, 3)])
        code, out = run(["scenario", "--horizon", "6"], x)
        self.assertEqual(code, 0)
        self.assertIn("lump 1,200.00 is paid in month 3", out)
        self.assertIn("first month cash < 0 = month 3", out)

    def test_r02_lump_after_horizon_is_noted(self):
        _, out = run(["scenario", "--horizon", "2"], mini(debts=[lump_debt("D1", 600, 5)]))
        self.assertIn("after the horizon of 2 months", out)

    def test_r02_debt_notes_balloon_not_in_schedule(self):
        x = mini(debts=[lump_debt("D1", 600, 3)])
        x["debts"][0]["monthly_payment"] = 100
        _, out = run(["debt"], x)
        self.assertIn("NOT in these schedules", out)

    def test_r03_cumulative_gap_two_lumps(self):
        x = mini(debts=[lump_debt("D1", 600, 1), lump_debt("D2", 600, 1)])
        _, out = run(["cashflow", "--horizon", "6"], x)
        self.assertIn("gap = 0.00", out)
        self.assertIn("after 600.00 already due on earlier lumps", out)
        self.assertIn("gap = 200.00", out)

    def test_r04_lump_exceeds_cash_warning_and_coverage(self):
        x = mini(debts=[dict(lump_debt("D1", 1, 1), due_amount=None, due_in_months=None, monthly_payment=100, early_repayment_allowed=True)])
        _, out = run(["debt", "--lump", "2500", "--lump-target", "D1"], x)
        self.assertIn("W_LUMP_EXCEEDS_CASH", out)
        _, out = run(["debt", "--lump", "300", "--lump-target", "D1"], x)
        self.assertIn("available cash after paying the lump from cash = 700.00", out)

    def test_r04_negative_lump_and_extra_rejected(self):
        x = mini(debts=[dict(lump_debt("D1", 1, 1), due_amount=None, due_in_months=None, monthly_payment=100, early_repayment_allowed=True)])
        self.assertEqual(run(["debt", "--lump", "-5", "--lump-target", "D1"], x)[0], 1)
        self.assertEqual(run(["debt", "--extra", "-5"], x)[0], 1)

    def test_r05_sell_liquid_asset_refused(self):
        code, out = run(["scenario", "--sell", "A1", "--haircut-pct", "0"], mini())
        self.assertEqual(code, 1)
        self.assertIn("already in AVAILABLE CASH", out)

    def test_r06_refi_current_cost_uses_partial_last_payment(self):
        _, out = run(["refi", "--balance", "100000", "--rate", "10", "--payment", "1650", "--new-rate", "9.53", "--new-term", "89"])
        cur = float(re.search(r"COST TO FINAL PAYOFF: current = ([\d,\.]+)", out).group(1).replace(",", ""))
        self.assertAlmostEqual(cur, 139834.02, delta=1.0)
        self.assertLess(cur, 140250.0)

    def test_r07_duplicate_debt_and_asset_and_currency_mix(self):
        x = mini(debts=[dict(lump_debt("D1", None, None), due_amount=None, due_in_months=None), dict(lump_debt("D2", None, None), due_amount=None, due_in_months=None, name="Loan D1")])
        x["assets"].append(dict(x["assets"][0], id="A2"))
        codes = [c for _, c, _ in fc.validate(x)]
        self.assertEqual(codes.count("W_DUP"), 2)
        y = mini()
        del y["currency"]
        y["income"][0]["currency"] = "USD"
        y["expenses"][0]["currency"] = "EUR"
        self.assertIn("E_CURRENCY_MIX", [c for _, c, _ in fc.validate(y)])

    def test_r08_dsr_label_not_gross(self):
        x = mini(debts=[dict(lump_debt("D1", None, None), due_amount=None, due_in_months=None)])
        _, out = run(["cashflow"], x)
        self.assertNotIn("gross monthly income", out)
        self.assertIn("take-home unless the owner says gross", out)

    def test_r12_one_off_with_irregular_items_warns(self):
        x = mini()
        x["expenses"].append({"id": "X2", "name": "Insurance", "amount": 120, "period": "year", "category": "irregular"})
        _, out = run(["scenario", "--horizon", "3", "--one-off", "120", "--one-off-month", "2"], x)
        self.assertIn("counted twice", out)

    def test_r13_malformed_input_no_traceback(self):
        x = mini()
        x["income"] = [5]
        code, out = run(["validate"], x)
        self.assertEqual(code, 1)
        self.assertIn("E_FORMAT", out)
        fd, path = tempfile.mkstemp(suffix=".json")
        with os.fdopen(fd, "wb") as f:
            f.write(b'{"income": "\xe9"}')
        try:
            buf = io.StringIO()
            with contextlib.redirect_stdout(buf):
                try:
                    c = fc.main(["validate", path])
                except SystemExit as e:
                    c = e.code
            self.assertEqual(c, 1)
            self.assertIn("E_FILE", buf.getvalue())
        finally:
            os.unlink(path)
        self.assertEqual(run(["scenario", "--horizon", "0"], mini())[0], 1)

    def test_r14_range_checks(self):
        self.assertEqual(run(["scenario", "--income-drop-pct", "250"], mini())[0], 1)
        self.assertEqual(run(["refi", "--balance", "1000", "--rate", "10", "--term", "-5", "--new-rate", "9", "--new-term", "12"])[0], 1)
        x = mini()
        x["debts"] = [lump_debt("D1", -5000, -2)]
        self.assertIn("E_FIELD", [c for _, c, _ in fc.validate(x)])
        _, out = run(["scenario", "--horizon", "3", "--one-off", "50", "--one-off-month", "9"], mini())
        self.assertIn("NOT in the SCENARIO run", out)
        _, out = run(["scenario", "--income-drop-months", "2"], mini())
        self.assertIn("has no effect without --income-drop-pct", out)

    def test_r15_rate_fraction_in_loan_and_refi(self):
        _, out = run(["loan", "--principal", "100000", "--rate", "0.12", "--term", "60"])
        self.assertIn("W_RATE_FRACTION", out)

    def test_r16_flat_loan_rate_line(self):
        _, out = run(["loan", "--principal", "100000", "--rate", "12", "--term", "60", "--flat"])
        self.assertIn("not comparable with declining-balance", out)
        self.assertNotIn("effective annual from monthly compounding", out)

    def test_r17_non_boolean_early_repayment_is_error(self):
        x = mini(debts=[dict(lump_debt("D1", None, None), due_amount=None, due_in_months=None, early_repayment_allowed="yes")])
        self.assertIn("E_FIELD", [c for _, c, _ in fc.validate(x)])

    def test_e2_expense_increase_lowers_cash(self):
        _, base = run(["scenario", "--horizon", "3"], mini())
        _, up = run(["scenario", "--horizon", "3", "--expense-increase-pct", "10"], mini())
        b = float(re.search(r"BASELINE[^\n]*cash at month 3 = (-?[\d,]+\.\d+)", up).group(1).replace(",", ""))
        sc = float(re.search(r"SCENARIO:[^\n]*cash at month 3 = (-?[\d,]+\.\d+)", up).group(1).replace(",", ""))
        self.assertAlmostEqual(b, 1000.0)
        self.assertAlmostEqual(sc, 1000.0 - 3 * 100.0)

    def test_income_drop_months_limits_the_drop(self):
        _, out = run(["scenario", "--horizon", "4", "--income-drop-pct", "100", "--income-drop-months", "1"], mini())
        sc = float(re.search(r"SCENARIO:[^\n]*cash at month 4 = (-?[\d,]+\.\d+)", out).group(1).replace(",", ""))
        self.assertAlmostEqual(sc, 1000.0 - 1000.0)


if __name__ == "__main__":
    unittest.main(verbosity=1)
