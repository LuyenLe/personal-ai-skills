import json, os, subprocess, sys, tempfile, unittest, math
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "affiliate_calc.py")


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout + p.stderr


def jf(obj):
    fd, path = tempfile.mkstemp(suffix=".json")
    with os.fdopen(fd, "w") as fh:
        json.dump(obj, fh)
    return path


BASE = {"currency": "VND", "impressions": 50000, "ctr": 0.02, "click_to_order": 0.03,
        "cancel_refund_rate": 0.15, "avg_order_value": 250000, "commission_rate": 0.06,
        "content_cost": 400000, "other_cost": 100000}


class TestValidate(unittest.TestCase):
    def test_rate_percent_not_fraction(self):
        d = dict(BASE, ctr=2)
        rc, out = run("validate", jf(d))
        self.assertEqual(rc, 1); self.assertIn("E_RATE_NOT_FRACTION ctr=2", out)

    def test_negative(self):
        rc, out = run("validate", jf(dict(BASE, content_cost=-5)))
        self.assertIn("E_NEGATIVE content_cost", out)

    def test_clicks_gt_impressions(self):
        rc, out = run("validate", jf({"impressions": 10, "clicks": 20}))
        self.assertIn("E_CLICKS_GT_IMPRESSIONS", out)

    def test_orders_gt_clicks_warns_not_errors(self):
        rc, out = run("validate", jf({"clicks": 10, "orders": 12}))
        self.assertEqual(rc, 0); self.assertIn("W_ORDERS_GT_CLICKS", out)

    def test_bool_rejected(self):
        rc, out = run("validate", jf({"ctr": True}))
        self.assertIn("E_TYPE", out)

    def test_bad_file(self):
        rc, out = run("validate", "/nonexistent.json")
        self.assertEqual(rc, 2); self.assertIn("E_INPUT", out)

    def test_incomplete_commission(self):
        rc, out = run("validate", jf({"avg_order_value": 100}))
        self.assertIn("W_COMMISSION_INCOMPLETE", out)


class TestFunnel(unittest.TestCase):
    def test_numbers(self):
        rc, out = run("funnel", jf(BASE))
        self.assertEqual(rc, 0)
        self.assertIn("CLICKS 1,000.0", out)
        self.assertIn("ORDERS (placed) 30.00", out)
        self.assertIn("APPROVED ORDERS 25.50", out)
        self.assertIn("COMMISSION PER ORDER 15,000.00", out)
        self.assertIn("COMMISSION AFTER CANCELLATION (projected) 382,500.00", out)
        self.assertIn("NET CONTRIBUTION (projected, after cancellation) -117,500.00", out)

    def test_received_unknown_is_flagged(self):
        rc, out = run("funnel", jf(BASE))
        self.assertIn("COMMISSION RECEIVED (owner-reported) UNKNOWN", out)
        self.assertIn("projected commission is NOT income", out)

    def test_received_difference(self):
        rc, out = run("funnel", jf(dict(BASE, commission_received=300000)))
        self.assertIn("RECEIVED minus PROJECTED-AFTER-CANCELLATION -82,500.00", out)

    def test_unknown_cost_no_net(self):
        rc, out = run("funnel", jf(dict(BASE, content_cost=None)))
        self.assertIn("NET CONTRIBUTION (projected, after cancellation) UNKNOWN", out)
        self.assertIn("PARTIAL NET", out)

    def test_missing_cancel_rate_gives_unknown_approved(self):
        d = dict(BASE); d.pop("cancel_refund_rate")
        rc, out = run("funnel", jf(d))
        self.assertIn("APPROVED ORDERS UNKNOWN", out)
        self.assertIn("COMMISSION AFTER CANCELLATION (projected) UNKNOWN", out)

    def test_error_stops(self):
        rc, out = run("funnel", jf(dict(BASE, click_to_order=3)))
        self.assertEqual(rc, 1); self.assertIn("STOP", out); self.assertNotIn("CLICKS 1", out)

    def test_commission_per_order_wins_with_warning(self):
        rc, out = run("funnel", jf(dict(BASE, commission_per_order=10000)))
        self.assertIn("W_COMMISSION_TWO_WAYS", out); self.assertIn("COMMISSION PER ORDER 10,000.00", out)

    def test_zero_clicks_no_division_error(self):
        rc, out = run("funnel", jf({"clicks": 0, "orders": 0, "cancel_refund_rate": 0.1, "commission_per_order": 5, "content_cost": 1, "other_cost": 0}))
        self.assertEqual(rc, 0); self.assertNotIn("Traceback", out)


class TestBreakeven(unittest.TestCase):
    def test_numbers(self):
        rc, out = run("breakeven", jf(BASE))
        self.assertIn("BREAK-EVEN APPROVED ORDERS 39.22", out)
        self.assertIn("BREAK-EVEN PLACED ORDERS 46.14", out)
        self.assertIn("BREAK-EVEN CLICKS 1,537.9", out)

    def test_unknown_inputs(self):
        rc, out = run("breakeven", jf({"commission_per_order": 100}))
        self.assertIn("UNKNOWN break-even needs", out)

    def test_zero_commission(self):
        rc, out = run("breakeven", jf({"commission_per_order": 0, "cancel_refund_rate": 0.1, "content_cost": 10, "other_cost": 0}))
        self.assertIn("NO BREAK-EVEN", out)

    def test_full_cancellation(self):
        rc, out = run("breakeven", jf({"commission_per_order": 100, "cancel_refund_rate": 1, "content_cost": 10, "other_cost": 0}))
        self.assertIn("NO BREAK-EVEN", out)


class TestSeries(unittest.TestCase):
    ROWS = {"rows": [
        {"period": "W1", "clicks": 100, "orders": 4, "approved_orders": 3, "commission_projected": 60, "commission_received": 45, "cost": 50},
        {"period": "W2", "clicks": 200, "orders": 10, "approved_orders": None, "commission_projected": 150, "commission_received": None, "cost": 50}]}

    def test_totals_and_pending(self):
        rc, out = run("series", jf(self.ROWS))
        self.assertIn("TOTAL clicks 300.00", out)
        self.assertIn("APPROVAL RATE (rows with both orders and approved_orders) 75.00%", out)
        self.assertIn("W_PENDING approved_orders is null for: W2", out)
        self.assertIn("RECEIVED / PROJECTED (rows with both) 75.00%", out)

    def test_net_uses_received(self):
        rc, out = run("series", jf(self.ROWS))
        self.assertIn("NET (received commission - cost, only the 1 row(s) with both fields) -5.00", out)
        self.assertIn("W_NET_PARTIAL net covers 1 of 2 rows", out)

    def test_negative_rejected(self):
        rc, out = run("series", jf({"rows": [{"clicks": -1}]}))
        self.assertEqual(rc, 2); self.assertIn("E_NEGATIVE", out)

    def test_empty_rows(self):
        rc, out = run("series", jf({"rows": []}))
        self.assertEqual(rc, 2)


class TestAbtest(unittest.TestCase):
    def test_known_case(self):
        rc, out = run("abtest", "--a-clicks", "400", "--a-orders", "8", "--b-clicks", "380", "--b-orders", "14")
        self.assertIn("FISHER EXACT TWO-SIDED P 0.19", out)
        self.assertIn("INTERVALS OVERLAP", out)

    def test_clear_difference(self):
        rc, out = run("abtest", "--a-clicks", "1000", "--a-orders", "10", "--b-clicks", "1000", "--b-orders", "60")
        self.assertIn("INTERVALS DO NOT OVERLAP", out)
        p = float(out.split("TWO-SIDED P ")[1].split()[0]); self.assertLess(p, 0.001)

    def test_identical_arms_p_one(self):
        rc, out = run("abtest", "--a-clicks", "100", "--a-orders", "5", "--b-clicks", "100", "--b-orders", "5")
        self.assertIn("P 1.0000", out)

    def test_orders_gt_clicks_rejected(self):
        rc, out = run("abtest", "--a-clicks", "10", "--a-orders", "11", "--b-clicks", "10", "--b-orders", "1")
        self.assertEqual(rc, 2)

    def test_zero_clicks_rejected(self):
        rc, out = run("abtest", "--a-clicks", "0", "--a-orders", "0", "--b-clicks", "10", "--b-orders", "1")
        self.assertEqual(rc, 2)

    def test_zero_orders_interval_lower_bound_zero(self):
        rc, out = run("abtest", "--a-clicks", "50", "--a-orders", "0", "--b-clicks", "50", "--b-orders", "0")
        self.assertIn("ARM A 95% WILSON INTERVAL 0.00%", out)

    def test_note_warns_multiple_comparisons(self):
        rc, out = run("abtest", "--a-clicks", "50", "--a-orders", "1", "--b-clicks", "50", "--b-orders", "2")
        self.assertIn("repeated peeking", out)


class TestSamplesize(unittest.TestCase):
    def test_known(self):
        rc, out = run("samplesize", "--p1", "0.02", "--p2", "0.03")
        self.assertIn("CLICKS NEEDED PER ARM 3826", out)

    def test_bad_inputs(self):
        for args in (["--p1", "2", "--p2", "0.03"], ["--p1", "0.03", "--p2", "0.03"], ["--p1", "0.1", "--p2", "0.2", "--alpha", "0"]):
            rc, out = run("samplesize", *args); self.assertEqual(rc, 2, out)

    def test_ratio_input_exact(self):
        rc, out = run("samplesize", "--p1", "8/400", "--p2", "14/380")
        self.assertEqual(rc, 0); self.assertIn("CLICKS NEEDED PER ARM 1527", out)

    def test_bad_ratio(self):
        rc, out = run("samplesize", "--p1", "a/b", "--p2", "0.3")
        self.assertEqual(rc, 2); rc, out = run("samplesize", "--p1", "1/0", "--p2", "0.3"); self.assertEqual(rc, 2)

    def test_assumption_disclosed(self):
        rc, out = run("samplesize", "--p1", "0.02", "--p2", "0.03")
        self.assertIn("alpha=0.05, power=0.8", out)

    def test_smaller_effect_needs_more(self):
        def n(p2):
            return int(run("samplesize", "--p1", "0.02", "--p2", p2)[1].split("PER ARM ")[1].split()[0])
        self.assertGreater(n("0.025"), n("0.03"))


if __name__ == "__main__":
    unittest.main()
