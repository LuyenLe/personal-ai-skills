#!/usr/bin/env python3
"""Unit tests for scripts/opp_calc.py. Run: python3 tests/test_opp_calc.py (from the skill folder or anywhere)."""
import json, math, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "opp_calc.py")


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *map(str, args)], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def jfile(obj):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w") as fh:
        json.dump(obj, fh)
    return path


UNIT = {"currency": "USD", "billing": "period", "price": 20, "refund_rate": 0.02, "payment_fee_rate": 0.03,
        "variable_cost": 4, "churn_rate": 0.08, "cac": 35, "fixed_cost": 600, "build_cost": 9000, "customers": 60}


def unit(**kw):
    d = dict(UNIT)
    d.update(kw)
    return d


class TestUnit(unittest.TestCase):
    def test_contribution_formula(self):
        rc, out = run("unit", jfile(UNIT))
        c = 20 * 0.98 * 0.97 - 4
        self.assertEqual(rc, 0)
        self.assertIn(f"CONTRIBUTION PER CUSTOMER-PERIOD {c:,.2f}", out)
        self.assertIn(f"LTV (contribution, undiscounted) {c/0.08:,.2f}", out)
        self.assertIn(f"PERIODS TO PAY BACK CAC (cac / contribution) {35/c:,.2f}", out)
        self.assertIn(f"LTV / CAC {c/0.08/35:,.2f}", out)
        self.assertIn("no benchmark is applied", out)

    def test_negative_contribution_blocks_ltv(self):
        rc, out = run("unit", jfile(unit(price=15, variable_cost=14, refund_rate=0.05, payment_fee_rate=0.04)))
        self.assertIn("NEGATIVE OR ZERO CONTRIBUTION", out)
        self.assertNotIn("LTV (", out)
        self.assertNotIn("PAY BACK", out)

    def test_zero_contribution_blocks(self):
        rc, out = run("unit", jfile(unit(price=10, variable_cost=10, refund_rate=0, payment_fee_rate=0)))
        self.assertIn("NEGATIVE OR ZERO CONTRIBUTION", out)

    def test_unknown_fee_makes_contribution_unknown(self):
        rc, out = run("unit", jfile(unit(payment_fee_rate=None)))
        self.assertIn("UNKNOWN contribution: missing payment_fee_rate", out)
        self.assertNotIn("CONTRIBUTION PER", out.replace("UNKNOWN contribution", ""))

    def test_unknown_churn_no_ltv(self):
        rc, out = run("unit", jfile(unit(churn_rate=None)))
        self.assertIn("UNKNOWN churn_rate", out)
        self.assertNotIn("LTV (", out)
        self.assertNotIn("LTV / CAC", out)

    def test_zero_churn_no_finite_lifetime(self):
        rc, out = run("unit", jfile(unit(churn_rate=0)))
        self.assertIn("NO FINITE LIFETIME", out)
        self.assertNotIn("LTV (", out)

    def test_unknown_cac(self):
        rc, out = run("unit", jfile(unit(cac=None)))
        self.assertIn("UNKNOWN cac", out)
        self.assertNotIn("PAY BACK", out)
        self.assertIn("LTV (contribution", out)

    def test_zero_cac_no_ratio(self):
        rc, out = run("unit", jfile(unit(cac=0)))
        self.assertNotIn("LTV / CAC", out)

    def test_one_time_billing(self):
        rc, out = run("unit", jfile(unit(billing="one_time", churn_rate=0.5)))
        c = 20 * 0.98 * 0.97 - 4
        self.assertIn("W_CHURN_IGNORED", out)
        self.assertIn(f"LTV (contribution, undiscounted) {c:,.2f}", out)
        self.assertIn("SALES TO PAY BACK CAC", out)

    def test_break_even_customers_and_build_recovery(self):
        rc, out = run("unit", jfile(UNIT))
        c = 20 * 0.98 * 0.97 - 4
        self.assertIn(f"{600/c:,.1f}", out)
        net = 60 * c - 600
        self.assertIn(f"NET PER PERIOD AT 60 PAYING CUSTOMERS (before CAC) {net:,.2f}", out)
        self.assertIn(f"PERIODS TO RECOVER BUILD COST (build_cost / net per period) {9000/net:,.1f}", out)

    def test_build_not_recovered(self):
        rc, out = run("unit", jfile(unit(customers=10)))
        self.assertIn("BUILD COST NOT RECOVERED", out)

    def test_rate_above_one_is_error_not_fixed(self):
        rc, out = run("unit", jfile(unit(churn_rate=5)))
        self.assertEqual(rc, 1)
        self.assertIn("E_RATE_NOT_FRACTION churn_rate=5", out)
        self.assertIn("not auto-corrected", out)
        self.assertNotIn("LTV", out)

    def test_negative_cac_error(self):
        rc, out = run("unit", jfile(unit(cac=-30)))
        self.assertEqual(rc, 1)
        self.assertIn("E_NEGATIVE cac=-30", out)

    def test_bad_type(self):
        rc, out = run("unit", jfile(unit(price="20")))
        self.assertEqual(rc, 1)
        self.assertIn("E_TYPE", out)

    def test_bool_rejected(self):
        rc, out = run("unit", jfile(unit(cac=True)))
        self.assertIn("E_TYPE", out)

    def test_bad_billing(self):
        rc, out = run("unit", jfile(unit(billing="yearly")))
        self.assertIn("E_BILLING", out)

    def test_unknown_key_warns(self):
        rc, out = run("unit", jfile(unit(chrun_rate=0.1)))
        self.assertIn("W_UNKNOWN_KEY chrun_rate", out)

    def test_unreadable_file(self):
        rc, out = run("unit", "/nonexistent.json")
        self.assertEqual(rc, 2)
        self.assertIn("E_INPUT", out)

    def test_validate_dispatch_unit(self):
        rc, out = run("validate", jfile(unit(churn_rate=5, cac=-1)))
        self.assertEqual(rc, 1)
        self.assertIn("VALIDATE (unit): 2 error(s)", out)


class TestScenarios(unittest.TestCase):
    def sc(self, **kw):
        d = {"currency": "USD", "periods": 12, "fixed_cost": 600, "build_cost": 9000, "price": 20, "refund_rate": 0.02,
             "payment_fee_rate": 0.03, "variable_cost": 4, "churn_rate": 0.08, "cac": 35,
             "scenarios": [{"name": "base", "customers": 60}]}
        d.update(kw)
        return d

    def test_net_formula(self):
        rc, out = run("scenarios", jfile(self.sc()))
        c = 20 * 0.98 * 0.97 - 4
        acq = (60 + 60 * 0.08 * 12) * 35
        net = 60 * c * 12 - 600 * 12 - 9000 - acq
        self.assertIn(f"NET OVER HORIZON (contribution - fixed - build - acquisition) {net:,.2f}", out)
        self.assertIn(f"ACQUISITION COST OVER HORIZON {acq:,.2f}", out)
        self.assertIn("COVERS ALL COSTS WITHIN HORIZON NO", out)

    def test_profitable_scenario(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "big", "customers": 500}])))
        self.assertIn("COVERS ALL COSTS WITHIN HORIZON YES", out)

    def test_override_per_scenario(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "a", "customers": 10, "price": 30}])))
        c = 30 * 0.98 * 0.97 - 4
        self.assertIn(f"CONTRIBUTION PER CUSTOMER-PERIOD {c:,.2f}", out)

    def test_unknown_churn_flags_overstated(self):
        rc, out = run("scenarios", jfile(self.sc(churn_rate=None)))
        self.assertIn("net is overstated", out)

    def test_unknown_cac_gives_partial_not_net(self):
        rc, out = run("scenarios", jfile(self.sc(cac=None)))
        self.assertIn("PARTIAL NET", out)
        self.assertNotIn("NET OVER HORIZON", out)
        self.assertNotIn("COVERS ALL COSTS", out)

    def test_unknown_fixed_cost_gives_partial(self):
        rc, out = run("scenarios", jfile(self.sc(fixed_cost=None)))
        self.assertIn("PARTIAL NET", out)

    def test_negative_contribution_scenario_stops(self):
        # run 29: rule 9 - negative contribution stops the scenario instead of printing a net
        rc, out = run("scenarios", jfile(self.sc(variable_cost=30)))
        self.assertIn("NEGATIVE OR ZERO CONTRIBUTION", out)
        self.assertNotIn("NET OVER HORIZON", out)
        self.assertNotIn("COVERS ALL COSTS", out)

    def test_scenario_overrides_fixed_and_build(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "x", "customers": 60, "fixed_cost": 0, "build_cost": 0}])))
        self.assertIn("FIXED COST OVER HORIZON 0.00", out)
        self.assertIn("BUILD COST 0.00", out)

    def test_one_time_notes(self):
        rc, out = run("scenarios", jfile(self.sc(billing="one_time", scenarios=[{"name": "x", "customers": 10}])))
        self.assertIn("one_time billing: CUSTOMERS means total sales", out)

    def test_ltv_below_cac_warns(self):
        rc, out = run("unit", jfile({"currency": "USD", "billing": "period", "price": 5, "refund_rate": 0,
            "payment_fee_rate": 0, "variable_cost": 0, "churn_rate": 0.2, "cac": 30, "fixed_cost": 100, "build_cost": 0, "customers": 1000}))
        self.assertIn("W_LTV_BELOW_CAC", out)

    def test_below_break_even_per_period_flagged(self):
        # contribution/customer 15.0..; 25 customers < break-even for fixed 600/period
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "low", "customers": 25}])))
        self.assertIn("COVERS ALL COSTS WITHIN HORIZON NO", out)
        self.assertIn("BELOW BREAK-EVEN PER PERIOD", out)

    def test_above_break_even_not_flagged(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "hi", "customers": 60}])))
        self.assertNotIn("BELOW BREAK-EVEN PER PERIOD", out)

    def test_bad_periods(self):
        rc, out = run("scenarios", jfile(self.sc(periods=0)))
        self.assertEqual(rc, 2)
        rc, out = run("scenarios", jfile(self.sc(periods=2.5)))
        self.assertEqual(rc, 2)

    def test_empty_scenarios(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[])))
        self.assertEqual(rc, 2)

    def test_rate_error_names_scenario(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "x", "customers": 5, "churn_rate": 8}])))
        self.assertEqual(rc, 1)
        self.assertIn("E_RATE_NOT_FRACTION x: churn_rate=8", out)

    def test_negative_customers(self):
        rc, out = run("scenarios", jfile(self.sc(scenarios=[{"name": "x", "customers": -5}])))
        self.assertEqual(rc, 1)

    def test_one_time_scenario_no_replacement(self):
        rc, out = run("scenarios", jfile(self.sc(billing="one_time", scenarios=[{"name": "x", "customers": 100}])))
        c = 20 * 0.98 * 0.97 - 4
        self.assertIn(f"CONTRIBUTION OVER HORIZON {100*c:,.2f}", out)
        self.assertIn(f"ACQUISITION COST OVER HORIZON {100*35:,.2f}", out)


class TestSizing(unittest.TestCase):
    def test_order_checked_across_null_level(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [
            {"name": "TAM", "count": 100, "evidence": "FACT", "basis": "x"},
            {"name": "SAM", "count": None, "evidence": "UNKNOWN"},
            {"name": "SOM", "count": 500, "evidence": "FACT", "basis": "x"}]}
        rc, out = run("sizing", jfile(d))
        self.assertEqual(rc, 1)
        self.assertIn("E_ORDER SOM", out)

    def test_no_evidence_warning_for_null_count(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [{"name": "TAM", "count": None, "evidence": "UNKNOWN"}]}
        rc, out = run("sizing", jfile(d))
        self.assertNotIn("W_EVIDENCE", out)

    def test_first_level_topdown_message_differs(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [
            {"name": "TAM", "count": 1000, "method": "top_down", "basis": "recalled", "evidence": "ASSUMPTION"}]}
        rc, out = run("sizing", jfile(d))
        self.assertIn("recalled or top-down total is not a count of buyers", out)
        self.assertNotIn("share of a larger market", out)

    def test_validate_summary_for_sizing_and_gap_warning(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [
            {"name": "TAM", "count": 1000, "evidence": "FACT", "basis": "x"},
            {"name": "SAM", "count": None, "evidence": "UNKNOWN"},
            {"name": "SOM", "count": 50, "evidence": "FACT", "basis": "x"}]}
        rc, out = run("validate", jfile(d))
        self.assertIn("W_GAP SOM", out)
        self.assertIn("VALIDATE (sizing): 0 error(s), 2 warning(s)", out)

    def test_zero_cac_warns(self):
        rc, out = run("unit", jfile({"currency": "USD", "billing": "period", "price": 20, "refund_rate": 0,
            "payment_fee_rate": 0, "variable_cost": 4, "churn_rate": 0.1, "cac": 0, "fixed_cost": 0, "build_cost": 0, "customers": 10}))
        self.assertIn("W_ZERO_CAC", out)

    def test_chain_and_revenue(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [
            {"name": "TAM", "count": 10000, "method": "bottom_up", "basis": "x", "evidence": "FACT"},
            {"name": "SAM", "count": 2000, "method": "bottom_up", "basis": "x", "evidence": "FACT"}]}
        rc, out = run("sizing", jfile(d))
        self.assertEqual(rc, 0)
        self.assertIn("SAM: COUNT 2,000  ANNUAL REVENUE AT THAT COUNT 200,000", out)
        self.assertIn("IMPLIED SHARE OF TAM (arithmetic only) 20.00%", out)
        self.assertNotIn("W_EVIDENCE", out)

    def test_null_count_unknown_not_estimated(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [{"name": "TAM", "count": None, "evidence": "UNKNOWN"}]}
        rc, out = run("sizing", jfile(d))
        self.assertIn("UNKNOWN TAM: no count supplied; do not estimate it", out)

    def test_topdown_warns(self):
        d = {"revenue_per_customer_per_year": 100, "levels": [{"name": "SOM", "count": 5, "method": "top_down", "basis": "1%", "evidence": "ASSUMPTION"}]}
        rc, out = run("sizing", jfile(d))
        self.assertIn("W_TOPDOWN SOM", out)
        self.assertIn("W_EVIDENCE SOM", out)

    def test_order_error(self):
        d = {"levels": [{"name": "TAM", "count": 50}, {"name": "SAM", "count": 80}]}
        rc, out = run("sizing", jfile(d))
        self.assertEqual(rc, 1)
        self.assertIn("E_ORDER SAM", out)

    def test_fractional_count_error(self):
        rc, out = run("sizing", jfile({"levels": [{"name": "TAM", "count": 10.5}]}))
        self.assertEqual(rc, 1)
        self.assertIn("E_COUNT", out)

    def test_bad_label_and_method(self):
        rc, out = run("sizing", jfile({"levels": [{"name": "TAM", "count": 5, "evidence": "sure", "method": "guess"}]}))
        self.assertIn("E_EVIDENCE", out)
        self.assertIn("E_METHOD", out)

    def test_unknown_revenue(self):
        rc, out = run("sizing", jfile({"levels": [{"name": "TAM", "count": 5, "evidence": "FACT", "basis": "b"}]}))
        self.assertIn("UNKNOWN revenue_per_customer_per_year", out)


class TestEvidence(unittest.TestCase):
    def test_likes_not_wtp(self):
        d = {"rows": [{"id": "E1", "kind": "like", "n": 2400}, {"id": "E2", "kind": "comment", "n": 180},
                      {"id": "E3", "kind": "waitlist", "n": 35, "reached": 2400}]}
        rc, out = run("evidence", jfile(d))
        self.assertIn("NO WILLINGNESS-TO-PAY EVIDENCE", out)
        self.assertIn("TOTAL L0 opinion (costs the person nothing): 2580", out)
        self.assertIn("RATE 35/2400 = 1.46%", out)

    def test_paid_preorder_counts(self):
        d = {"rows": [{"id": "E1", "kind": "paid_preorder", "n": 3, "reached": 40}, {"id": "E2", "kind": "renewal", "n": 2}]}
        rc, out = run("evidence", jfile(d))
        self.assertIn("WILLINGNESS-TO-PAY EVIDENCE PRESENT: 5", out)

    def test_zero_paid_is_still_none(self):
        d = {"rows": [{"id": "E4", "kind": "paid_preorder", "n": 0, "reached": 41}]}
        rc, out = run("evidence", jfile(d))
        self.assertIn("NO WILLINGNESS-TO-PAY EVIDENCE", out)

    def test_unknown_kind(self):
        rc, out = run("evidence", jfile({"rows": [{"id": "E1", "kind": "vibes", "n": 3}]}))
        self.assertEqual(rc, 1)
        self.assertIn("E_KIND E1: unknown kind 'vibes'", out)

    def test_reached_below_n(self):
        rc, out = run("evidence", jfile({"rows": [{"id": "E1", "kind": "waitlist", "n": 10, "reached": 5}]}))
        self.assertEqual(rc, 1)
        self.assertIn("E_REACHED", out)

    def test_negative_n(self):
        rc, out = run("evidence", jfile({"rows": [{"id": "E1", "kind": "like", "n": -1}]}))
        self.assertEqual(rc, 1)

    def test_empty_rows(self):
        rc, out = run("evidence", jfile({"rows": []}))
        self.assertEqual(rc, 2)


def wil(k, n, z=1.959963984540054):
    p = k / n
    den = 1 + z * z / n
    c = (p + z * z / (2 * n)) / den
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return c - h, c + h


class TestStats(unittest.TestCase):
    def test_interval(self):
        rc, out = run("interval", "--n", 1200, "--k", 31)
        lo, hi = wil(31, 1200)
        self.assertIn(f"{lo*100:.2f}% to {hi*100:.2f}%", out)

    def test_interval_bad(self):
        rc, out = run("interval", "--n", 10, "--k", 11)
        self.assertEqual(rc, 2)
        rc, out = run("interval", "--n", 0, "--k", 0)
        self.assertEqual(rc, 2)

    def test_gate_inconclusive(self):
        rc, out = run("gate", "--n", 1200, "--k", 31, "--success", 0.03, "--kill", 0.01)
        self.assertIn("INCONCLUSIVE", out)

    def test_gate_success(self):
        rc, out = run("gate", "--n", 5000, "--k", 400, "--success", 0.05)
        self.assertIn("SUCCESS CRITERION MET", out)

    def test_gate_kill(self):
        rc, out = run("gate", "--n", 2000, "--k", 6, "--success", 0.03, "--kill", "1/100")
        self.assertIn("KILL CRITERION MET", out)

    def test_gate_not_met_without_kill_is_not_kill(self):
        rc, out = run("gate", "--n", 2000, "--k", 6, "--success", 0.03)
        self.assertIn("SUCCESS CRITERION NOT MET", out)
        self.assertNotIn("KILL CRITERION MET", out)

    def test_gate_point_estimate_above_but_interval_straddles(self):
        rc, out = run("gate", "--n", 100, "--k", 4, "--success", 0.03)
        self.assertIn("INCONCLUSIVE", out)
        self.assertNotIn("SUCCESS CRITERION MET", out)

    def test_gate_in_between_zone(self):
        rc, out = run("gate", "--n", 20000, "--k", 400, "--success", 0.03, "--kill", 0.01)
        self.assertIn("IN-BETWEEN ZONE", out)

    def test_gate_kill_straddle_not_labelled_plain_not_met(self):
        rc, out = run("gate", "--n", 1200, "--k", 10, "--success", 0.03, "--kill", 0.01)
        self.assertIn("KILL NOT SHOWN", out)
        self.assertNotIn("KILL CRITERION MET", out)

    def test_needed_kill_mode(self):
        rc, out = run("needed", "--p", "0.005", "--threshold", "0.01", "--kill")
        self.assertEqual(rc, 0)
        self.assertIn("upper bound falls below the kill threshold 1.00%", out)
        self.assertNotIn("can only be met", out)
        n = int(out.split("VISITORS NEEDED ")[1].split()[0])
        import math
        def up(m):
            z=1.959963984540054; p=0.005; den=1+z*z/m
            return (p+z*z/(2*m))/den + z*math.sqrt(p*(1-p)/m+z*z/(4*m*m))/den
        self.assertLess(up(n), 0.01)
        self.assertGreaterEqual(up(n-1), 0.01)

    def test_needed_kill_mode_rejects_p_above(self):
        rc, out = run("needed", "--p", "0.02", "--threshold", "0.01", "--kill")
        self.assertEqual(rc, 2)

    def test_gate_bad_inputs(self):
        for args in (("--success", 3), ("--success", 0.03, "--kill", 0.05), ("--success", "abc"), ("--success", "1/0")):
            rc, out = run("gate", "--n", 100, "--k", 5, *args)
            self.assertEqual(rc, 2, args)
            self.assertIn("E_INPUT", out)

    def test_needed_matches_definition(self):
        rc, out = run("needed", "--p", 0.04, "--threshold", 0.03)
        n = int(out.split("VISITORS NEEDED ")[1].split()[0])
        self.assertGreaterEqual(wil(0.04 * n, n)[0], 0.03)
        self.assertLess(wil(0.04 * (n - 1), n - 1)[0], 0.03)

    def test_needed_requires_p_above_threshold(self):
        rc, out = run("needed", "--p", 0.02, "--threshold", 0.03)
        self.assertEqual(rc, 2)

    def test_samplesize(self):
        rc, out = run("samplesize", "--p1", 0.03, "--p2", 0.05)
        p1, p2 = 0.03, 0.05
        za, zb = 1.959963984540054, 0.8416212335729143
        pb = (p1 + p2) / 2
        n = (za * math.sqrt(2 * pb * (1 - pb)) + zb * math.sqrt(p1 * (1 - p1) + p2 * (1 - p2))) ** 2 / (p1 - p2) ** 2
        self.assertIn(f"VISITORS NEEDED PER ARM {math.ceil(n)}", out)

    def test_samplesize_errors(self):
        rc, out = run("samplesize", "--p1", 0.03, "--p2", 0.03)
        self.assertEqual(rc, 2)
        rc, out = run("samplesize", "--p1", 3, "--p2", 0.03)
        self.assertEqual(rc, 2)

    def test_abtest_fisher_known_value(self):
        # 8/400 vs 14/380: exact two-sided p computed independently with math.comb
        n1, n2, k = 400, 380, 22
        den = math.comb(n1 + n2, k)
        pr = lambda x: math.comb(n1, x) * math.comb(n2, k - x) / den
        p0 = pr(8)
        p = sum(pr(x) for x in range(max(0, k - n2), min(n1, k) + 1) if pr(x) <= p0 * (1 + 1e-9))
        rc, out = run("abtest", "--a-n", 400, "--a-k", 8, "--b-n", 380, "--b-k", 14)
        self.assertIn(f"FISHER EXACT TWO-SIDED P {p:.4f}", out)

    def test_abtest_invalid(self):
        rc, out = run("abtest", "--a-n", 10, "--a-k", 11, "--b-n", 10, "--b-k", 1)
        self.assertEqual(rc, 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
