#!/usr/bin/env python3
"""Executable tests for scripts/. Run: python3 tests/test_scripts.py  (stdlib only, synthetic data)."""
import csv, math, os, random, sys, tempfile, unittest
from datetime import datetime, timedelta
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import audit_data as A
import trade_stats as T

def write_csv(rows, header):
    f = tempfile.NamedTemporaryFile("w", suffix=".csv", delete=False, newline="")
    w = csv.writer(f); w.writerow(header); w.writerows(rows); f.close(); return f.name

def make_bars(n=600, start=datetime(2024, 1, 1, 0, 0), step=60, seed=1):
    rng = random.Random(seed); p = 100.0; rows = []; t = start
    for _ in range(n):
        o = p; c = o + rng.gauss(0, 0.05); h = max(o, c) + abs(rng.gauss(0, 0.02)); l = min(o, c) - abs(rng.gauss(0, 0.02))
        rows.append([t.strftime("%Y-%m-%d %H:%M:%S"), round(o, 4), round(h, 4), round(l, 4), round(c, 4), 100, 0.02])
        p = c; t += timedelta(seconds=step)
    return rows

HDR = ["timestamp", "open", "high", "low", "close", "volume", "spread"]
codes = lambda res: {f["code"] for f in res["findings"]}

class DataAudit(unittest.TestCase):
    def test_clean_data_has_no_high_severity(self):  # S01 negative control
        r = A.audit(write_csv(make_bars(), HDR))
        self.assertEqual([f for f in r["findings"] if f["severity"] in ("high", "critical")], [], r["findings"])
        self.assertEqual(r["stats"]["inferred_bar_seconds"], 60)
    def test_injected_defects_detected(self):  # S02
        rows = make_bars()
        rows[10][2] = 50.0                      # high below open/close -> OHLC bad (row 12)
        rows[20][0] = rows[19][0]               # duplicate timestamp
        rows[30][4] = ""                        # missing close
        rows[40][1] = -1                        # nonpositive price
        t = datetime(2024, 1, 1) + timedelta(minutes=300); rows[300][0] = (t + timedelta(hours=5)).strftime("%Y-%m-%d %H:%M:%S")  # backwards + gap
        r = A.audit(write_csv(rows, HDR)); c = codes(r)
        for want in ("OHLC_INCONSISTENT", "DUPLICATE_TIMESTAMPS", "MISSING_OR_NONNUMERIC_PRICE", "NONPOSITIVE_PRICE", "NOT_CHRONOLOGICAL"):
            self.assertIn(want, c)
        ohlc = [f for f in r["findings"] if f["code"] == "OHLC_INCONSISTENT"][0]
        self.assertIn(12, ohlc["row_numbers"])   # row index 10 -> file row 12
    def test_gap_detected_and_not_deleted(self):  # S03
        rows = make_bars(); del rows[200:260]
        r = A.audit(write_csv(rows, HDR)); self.assertIn("GAPS_PRESENT", codes(r))
        self.assertEqual(r["stats"]["rows"], 540)
    def test_outlier_is_review_not_error(self):  # S04
        rows = make_bars(); rows[100][3] = float(rows[100][3]); 
        for k in range(100, 600):  # level shift (real-looking gap) of +10 from bar 100
            for j in (1, 2, 3, 4): rows[k][j] = round(rows[k][j] + 10, 4)
        r = A.audit(write_csv(rows, HDR)); f = [x for x in r["findings"] if x["code"] == "RETURN_OUTLIERS_REVIEW"]
        self.assertTrue(f); self.assertEqual(f[0]["severity"], "medium"); self.assertIn("REVIEW", f[0]["message"])
    def test_missing_columns(self):  # S05
        r = A.audit(write_csv([[1, 2]], ["a", "b"])); self.assertEqual(r["findings"][0]["code"], "SCHEMA_MISSING_COLUMNS")
    def test_naive_timezone_flagged_unknown(self):  # S06
        self.assertIn("TIMEZONE_UNKNOWN", codes(A.audit(write_csv(make_bars(), HDR))))
    def test_hash_reproducible(self):  # S07
        p = write_csv(make_bars(), HDR); self.assertEqual(A.audit(p)["sha256"], A.audit(p)["sha256"])
    def test_no_spread_column_is_lack_of_evidence(self):  # S08
        rows = [r[:6] for r in make_bars()]; r = A.audit(write_csv(rows, HDR[:6]))
        self.assertIn("NO_SPREAD_DATA", codes(r))

    def test_spread_spike_with_constant_spread(self):  # S18 (regression: MAD=0 used to hide spikes)
        rows = make_bars(); rows[250][6] = 9.5
        r = A.audit(write_csv(rows, HDR)); f = [x for x in r["findings"] if x["code"] == "SPREAD_SPIKES_REVIEW"]
        self.assertTrue(f); self.assertIn(252, f[0]["row_numbers"])
    def test_weekday_gap_not_called_weekend(self):  # S19 (regression: Monday intraday gap was labelled Fri->Mon)
        rows = make_bars(start=datetime(2024, 1, 1)); del rows[100:160]
        r = A.audit(write_csv(rows, HDR)); g = [x for x in r["findings"] if x["code"] == "GAPS_PRESENT"][0]
        self.assertIn("0 look like weekend", g["message"])
    def test_weekend_gap_recognised(self):  # S20 Fri 21:00 -> Sun 22:00
        rows = []; t = datetime(2024, 1, 5, 18, 0)
        for k in range(300):
            if t.weekday() == 5 or (t.weekday() == 4 and t.hour >= 21) or (t.weekday() == 6 and t.hour < 22): t += timedelta(minutes=30); continue
            rows.append([t.strftime("%Y-%m-%d %H:%M:%S"), 1, 1.1, 0.9, 1.0, 1, 0.01]); t += timedelta(minutes=30)
        r = A.audit(write_csv(rows, HDR)); g = [x for x in r["findings"] if x["code"] == "GAPS_PRESENT"]
        self.assertTrue(g); self.assertNotIn(" 0 look like weekend", g[0]["message"])

class TradeStats(unittest.TestCase):
    P = [100, -50, 100, -50, 100, -50, -50, 100]   # hand-computed below
    def test_known_values(self):  # S09
        s = T.stats(self.P, boot=200)
        self.assertEqual(s["n_trades"], 8); self.assertEqual(s["net_profit"], 200)
        self.assertAlmostEqual(s["win_rate"], 0.5); self.assertAlmostEqual(s["profit_factor"], 400 / 200)
        self.assertAlmostEqual(s["payoff_ratio"], 2.0); self.assertAlmostEqual(s["expectancy_per_trade"], 25.0)
    def test_max_drawdown_known(self):  # S10  equity: 100,50,150,100,200,150,100,200 -> peak200 then 100 => dd 100
        mdd, ln, eq = T.drawdown(self.P); self.assertEqual(mdd, 100); self.assertEqual(eq, 200); self.assertEqual(ln, 2)
    def test_outlier_dependence(self):  # S11: profit made by one trade
        p = [-10] * 40 + [-10] * 9 + [1000]
        s = T.stats(p, boot=200); self.assertGreater(s["net_profit"], 0)
        self.assertLess(s["outlier_contribution"]["net_without_best_trade"], 0)
        self.assertLess(s["outlier_contribution"]["profit_factor_without_best_trade"], 1e-9 + 0.0001)
    def test_winning_streak_runs_test(self):  # S12 clustered wins/losses -> strongly negative z (few runs)
        p = [5] * 30 + [-5] * 30; rt = T.stats(p, boot=50)["dependence"]["runs_test"]
        self.assertLess(rt["z"], -3); self.assertGreater(T.lag1(p), 0.8)
    def test_pvalue_adjust(self):  # S13 known values: p=[.01,.02,.03,.04]; m=4
        a = T.adjust([0.01, 0.02, 0.03, 0.04])
        self.assertAlmostEqual(a[0]["bonferroni"], 0.04); self.assertAlmostEqual(a[3]["bonferroni"], 0.16)
        self.assertAlmostEqual(a[0]["holm"], 0.04); self.assertAlmostEqual(a[1]["holm"], 0.06); self.assertAlmostEqual(a[3]["holm"], 0.06)
        self.assertTrue(all(abs(x["bh_fdr"] - 0.04) < 1e-9 for x in a))
    def test_adjust_unordered_input(self):  # S14
        a = T.adjust([0.04, 0.01]); self.assertAlmostEqual(a[1]["holm"], 0.02); self.assertAlmostEqual(a[0]["holm"], 0.04)
    def test_noise_strategy_not_flagged_significant_often(self):  # S15 zero-mean noise: bootstrap CI should usually contain 0
        rng = random.Random(3); hits = 0
        for _ in range(20):
            p = [rng.gauss(0, 10) for _ in range(200)]; ci = T.stats(p, boot=300, seed=1)["bootstrap_iid_95ci"]["expectancy"]
            hits += ci[0] <= 0 <= ci[1]
        self.assertGreaterEqual(hits, 16)   # 95% nominal; allow slack for n=20 reps
    def test_too_few_trades(self):  # S16
        self.assertIn("warning", T.stats([5.0]))
    def test_power_formula(self):  # S17 n=((1.96+0.8416)*sd/mean)^2 = 31.4 for sd/mean=1
        z = lambda p: T.nppf(p); n = ((z(.975) + z(.8)) * 1.0) ** 2; self.assertAlmostEqual(n, 7.849, places=1)
        self.assertAlmostEqual(T.nppf(0.975), 1.95996, places=3)

if __name__ == "__main__": unittest.main(verbosity=2)
