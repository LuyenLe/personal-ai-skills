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

def wtxt(text, suffix=".csv", enc="utf-8"):
    f = tempfile.NamedTemporaryFile("wb", suffix=suffix, delete=False); f.write(text.encode(enc)); f.close(); return f.name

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

class DataRegression(unittest.TestCase):
    def _txt(self, text, enc="utf-8"): return wtxt(text, enc=enc)
    def _bars_txt(self, delim=",", fmt="%Y-%m-%d %H:%M:%S", n=120, split=False, extra_hdr=None):
        rows = make_bars(n); lines = []
        hdr = ["Date", "Time", "Open", "High", "Low", "Close", "Volume"] if split else ["Timestamp", "Open", "High", "Low", "Close", "Volume"]
        lines.append(delim.join(hdr))
        for r in rows:
            d = datetime.strptime(r[0], "%Y-%m-%d %H:%M:%S")
            tsf = [d.strftime("%Y.%m.%d"), d.strftime("%H:%M")] if split else [d.strftime(fmt)]
            lines.append(delim.join(tsf + [str(x) for x in r[1:6]]))
        return "\n".join(lines) + "\n"
    def test_R11_mt4_date_time_columns(self):
        r = A.audit(self._txt(self._bars_txt(split=True))); self.assertNotIn("SCHEMA_MISSING_COLUMNS", codes(r)); self.assertEqual(r["stats"]["inferred_bar_seconds"], 60)
    def test_R11_semicolon_and_dayfirst(self):
        txt = self._bars_txt(delim=";", fmt="%d/%m/%Y %H:%M:%S"); r = A.audit(self._txt(txt), dayfirst=True)
        self.assertEqual(r["stats"]["delimiter"], ";"); self.assertNotIn("TIMESTAMP_UNPARSEABLE", codes(r)); self.assertEqual(r["stats"]["first_ts"], "2024-01-01 00:00:00")
    def test_R11_float_epoch(self):
        lines = ["timestamp,open,high,low,close"] + [f"{1700000000.0 + 60 * k},1,1.1,0.9,1" for k in range(30)]
        r = A.audit(self._txt("\n".join(lines) + "\n")); self.assertNotIn("TIMESTAMP_UNPARSEABLE", codes(r)); self.assertEqual(r["stats"]["inferred_bar_seconds"], 60)
    def test_R02_duplicate_headers(self):
        r = A.audit(self._txt("timestamp,open,open,high,low,close\n2024-01-01 00:00:00,1,1,1,1,1\n")); self.assertEqual(r["findings"][0]["code"], "DUPLICATE_HEADERS")
    def test_R16_dst_offsets_not_false_duplicates(self):  # 2024-10-27 Europe DST end: 02:00+02:00 then 02:00+01:00 are different UTC hours
        hrs = ["2024-10-27T01:00:00+02:00", "2024-10-27T02:00:00+02:00", "2024-10-27T02:00:00+01:00", "2024-10-27T03:00:00+01:00", "2024-10-27T04:00:00+01:00"]
        r = A.audit(self._txt("timestamp,open,high,low,close\n" + "\n".join(f"{h},1,1.1,0.9,1" for h in hrs) + "\n")); c = codes(r)
        self.assertNotIn("DUPLICATE_TIMESTAMPS", c); self.assertIn("TIMEZONE_MULTIPLE_OFFSETS", c)
    def test_R17_quantised_returns_not_flooded(self):
        rows = []; t = datetime(2024, 1, 1); p = 100.0
        for k in range(200):
            if k % 5 == 0: p += 0.01
            rows.append([t.strftime("%Y-%m-%d %H:%M:%S"), p, p + 0.0, p, p]); t += timedelta(minutes=1)
        r = A.audit(write_csv(rows, ["timestamp", "open", "high", "low", "close"])); self.assertNotIn("RETURN_OUTLIERS_REVIEW", codes(r)); self.assertIn("RETURN_OUTLIERS_REVIEW_SKIPPED", codes(r))
    def test_R18_single_wick_spike_flagged(self):
        rows = make_bars(300); rows[150][2] = round(rows[150][2] * 1.3, 4)
        r = A.audit(write_csv(rows, HDR)); f = [x for x in r["findings"] if x["code"] == "RANGE_OUTLIERS_REVIEW"]; self.assertTrue(f); self.assertIn(152, f[0]["row_numbers"])
    def test_R19_constant_spread_and_dense_small_file(self):
        rows = [r[:6] + [2.0] for r in make_bars(10)]; c = codes(A.audit(write_csv(rows, HDR)))
        self.assertIn("CONSTANT_SPREAD", c); self.assertNotIn("SPREAD_COLUMN_SPARSE", c)
    def test_R20_non_utf8_and_short_row_no_crash(self):
        txt = "open,high,low,close,timestamp\n1,1.1,0.9,1,2024-01-01 00:00:00\n1,1.1,0.9,1\n1,1.1,0.9,1,2024-01-01 00:02:00\ncaf\xe9,1,1,1,2024-01-01 00:03:00\n"
        r = A.audit(self._txt(txt, enc="latin-1")); c = codes(r); self.assertIn("RAGGED_ROWS", c); self.assertTrue(any(k.startswith("ENCODING_NOT_") for k in c))
    def test_R34_identical_vs_conflicting_duplicates(self):
        txt = "timestamp,open,high,low,close\n2024-01-01 00:00:00,1,1.1,0.9,1\n2024-01-01 00:00:00,1,1.1,0.9,1\n2024-01-01 00:01:00,1,1.1,0.9,1\n2024-01-01 00:01:00,2,2.1,1.9,2\n"
        f = [x for x in A.audit(self._txt(txt))["findings"] if x["code"] == "DUPLICATE_TIMESTAMPS"][0]; self.assertIn("2 distinct times, 1 with CONFLICTING", f["message"])
    def test_resample_check_detects_bad_aggregation(self):
        fine = make_bars(120); f1 = write_csv([r[:5] for r in fine], HDR[:5])
        good = []; 
        for k in range(0, 120, 60):
            blk = fine[k:k + 60]; good.append([blk[0][0], blk[0][1], max(b[2] for b in blk), min(b[3] for b in blk), blk[-1][4]])
        c1 = write_csv(good, HDR[:5]); r = A.resample_check(f1, c1, 3600); self.assertEqual(r["field_mismatches"], {"open": 0, "high": 0, "low": 0, "close": 0}); self.assertEqual(r["common"], 2)
        bad = [row[:] for row in good]; bad[0][2] = bad[0][2] + 1; c2 = write_csv(bad, HDR[:5]); r2 = A.resample_check(f1, c2, 3600); self.assertEqual(r2["field_mismatches"]["high"], 1)

class TradeStats(unittest.TestCase):
    P = [100, -50, 100, -50, 100, -50, -50, 100]   # hand-computed below
    def test_known_values(self):  # S09
        s = T.stats(self.P, boot=200)
        self.assertEqual(s["n_trades"], 8); self.assertEqual(s["net_profit"], 200)
        self.assertAlmostEqual(s["win_rate"], 0.5); self.assertAlmostEqual(s["profit_factor"], 400 / 200)
        self.assertAlmostEqual(s["payoff_ratio"], 2.0); self.assertAlmostEqual(s["expectancy_per_trade"], 25.0)
    def test_max_drawdown_known(self):  # S10  equity: 100,50,150,100,200,150,100,200 -> peak200 then 100 => dd 100
        mdd, ln, eq, in_dd, cur, curlen = T.drawdown(self.P); self.assertEqual(mdd, 100); self.assertEqual(eq, 200); self.assertEqual(ln, 3); self.assertFalse(in_dd)
    def test_outlier_dependence(self):  # S11: profit made by one trade
        p = [-10] * 40 + [-10] * 9 + [1000]
        s = T.stats(p, boot=200); self.assertGreater(s["net_profit"], 0)
        self.assertLess(s["outlier_contribution"]["net_without_best_trade"], 0)
        self.assertAlmostEqual(s["outlier_contribution"]["profit_factor_without_best_trade"], 0.0)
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


import json, subprocess
SC = os.path.join(os.path.dirname(__file__), "..", "scripts", "trade_stats.py")
class Regression(unittest.TestCase):   # defects found by independent review (R-xx ids)
    def test_R01_accounting_losses_not_silently_dropped(self):
        p = wtxt('trade,pnl\n1,10\n2,"(5.00)"\n3,12\n4,"(4.00)"\n5,"$-3.5"\n6,"1,234.50"\n7,8\n')
        recs, meta = T.load_trades(p); P = [r[1] for r in recs]
        self.assertEqual(meta["rows_rejected"], 0); self.assertEqual(sorted(P), [-5.0, -4.0, -3.5, 8.0, 10.0, 12.0, 1234.5])
    def test_R01_unparseable_rows_reported_loudly(self):
        p = wtxt("trade,pnl\n1,5\n2,NaN\n3,8\n4,inf\n5,abc\n6,-2\n")
        r = subprocess.run([sys.executable, SC, "stats", p, "--boot", "50"], capture_output=True, text=True)
        out = json.loads(r.stdout); self.assertEqual(out["input"]["rows_rejected"], 3); self.assertIn("WARNING", out["input"]); self.assertIn("WARNING", r.stderr)
        self.assertEqual(out["input"]["rejected_row_numbers"], [3, 5, 6])
    def test_R02_duplicate_headers_error(self):
        p = wtxt("pnl,pnl\n5,1\n-3,2\n"); r = subprocess.run([sys.executable, SC, "stats", p], capture_output=True, text=True)
        self.assertNotEqual(r.returncode, 0); self.assertIn("duplicate", r.stderr + r.stdout)
    def test_R05_pf_identity_breakeven(self):
        P = [10] * 4 + [-5] * 2 + [0] * 4; s = T.stats(P, boot=50)
        self.assertAlmostEqual(s["profit_factor"], 4.0); self.assertEqual(s["breakeven"], 4)   # naive W/(1-W) formula would give 1.33
    def test_R09_adjust_with_m(self):
        a = T.adjust([0.01], m=200); self.assertAlmostEqual(a[0]["bonferroni"], 1.0); self.assertAlmostEqual(a[0]["holm"], 1.0)
        b = T.adjust([0.0001], m=48); self.assertAlmostEqual(b[0]["bonferroni"], 0.0048); self.assertAlmostEqual(b[0]["holm"], 0.0048)
        with self.assertRaises(ValueError): T.adjust([0.5, 0.2], m=1)
    def test_R14_student_t_p_small_n(self):   # t=3.5, df=5: two-sided p = 0.01729 (standard tables)
        self.assertAlmostEqual(T.t_two_sided_p(3.5, 5), 0.01729, places=4); self.assertAlmostEqual(T.t_two_sided_p(2.0, 10), 0.07339, places=4)
        self.assertAlmostEqual(T.t_two_sided_p(1.96, 100000), 0.05, places=3)
    def test_R15_all_wins_pf_null_not_inf_token(self):
        p = wtxt("pnl\n" + "\n".join(["5", "3", "8", "2", "9", "1"]) + "\n"); r = subprocess.run([sys.executable, SC, "stats", p, "--boot", "100"], capture_output=True, text=True)
        out = json.loads(r.stdout); self.assertIsNone(out["profit_factor"]); self.assertIn("profit_factor_note", out); self.assertNotIn("Infinity", r.stdout)
    def test_R15_dropped_share_reported(self):
        s = T.stats([10] * 19 + [-1], boot=400); self.assertGreater(s["bootstrap_iid_95ci"]["profit_factor_resamples_without_loser_share"], 0.2)
    def test_R21_missing_pnl_column_message_and_semicolon(self):
        p = wtxt("Profit;Commission\n5;-1\n-2;-1\n"); r = subprocess.run([sys.executable, SC, "stats", p], capture_output=True, text=True)
        self.assertIn("Available columns", r.stderr); self.assertIn("profit", r.stderr)
        r2 = subprocess.run([sys.executable, SC, "stats", p, "--pnl-col", "profit", "--cost-cols", "commission", "--boot", "50"], capture_output=True, text=True)
        o = json.loads(r2.stdout); self.assertEqual(o["input"]["delimiter"], ";"); self.assertAlmostEqual(o["net_profit"], 1.0)  # (5-1)+(-2-1)
    def test_R21_non_utf8_no_crash(self):
        p = wtxt("pnl;note\n5;caf\xe9\n-2;x\n", enc="latin-1"); r = subprocess.run([sys.executable, SC, "stats", p, "--boot", "50"], capture_output=True, text=True)
        self.assertEqual(r.returncode, 0, r.stderr); self.assertIn("latin-1", json.loads(r.stdout)["input"]["encoding_note"])
    def test_R22_unsorted_time_sorted_and_flagged(self):
        p = wtxt("exit_time,pnl\n2024-01-03,-5\n2024-01-02,10\n2024-01-01,10\n"); r = subprocess.run([sys.executable, SC, "stats", p, "--time-col", "exit_time", "--boot", "50"], capture_output=True, text=True)
        o = json.loads(r.stdout); self.assertEqual(o["input"]["time_column_order"], "descending"); self.assertEqual(o["max_drawdown_abs"], 5.0)
    def test_R23_drawdown_unrecovered(self):
        mdd, ln, eq, in_dd, cur, curlen = T.drawdown([10, -5, -5, 5, -1]); self.assertTrue(in_dd); self.assertEqual(ln, 4); self.assertEqual(cur, 6)
        self.assertEqual(T.drawdown([5, 5, -3, -3, 6])[1], 3)
    def test_R30_input_validation(self):
        for bad in ([-0.2, 0.5], [1.5], [float("nan")]):
            with self.assertRaises(ValueError): T.adjust(bad)
        r = subprocess.run([sys.executable, SC, "power", "--mean", "1", "--sd", "1", "--alpha", "0"], capture_output=True, text=True); self.assertNotEqual(r.returncode, 0)
    def test_R33_top_share_null_when_net_nonpositive(self):
        self.assertIsNone(T.stats([5, -10, 1, -3], boot=50)["outlier_contribution"]["top_1_trade_share_of_net"])
    def test_R32_runs_not_computed_reason(self):
        self.assertIn("not_computed", T.runs_test([1, -1, 1]))

class Round2(unittest.TestCase):   # N-xx findings from review round 2
    def test_N01_strict_parser_rejects_ambiguous(self):
        for bad in ["(5.00) USD", "Loss 5", "5.00 CR", "12abc3", "(\u22125)", "1,5", "(5", "5)", "--5"]: self.assertIsNone(T.parse_number(bad), bad)
        self.assertEqual(T.parse_number("$(5.00)"), -5.0); self.assertEqual(T.parse_number("(1,234.50)"), -1234.5); self.assertEqual(T.parse_number("1e3"), 1000.0)
    def test_N01_file_with_dollar_parens_counts_losses(self):
        p = wtxt('pnl\n"$10.00"\n"$(5.00)"\n"$(7.00)"\n"$12.00"\n"$(9.00)"\n"$4.00"\n'); recs, meta = T.load_trades(p)
        self.assertEqual(sum(1 for r in recs if r[1] < 0), 3); self.assertAlmostEqual(sum(r[1] for r in recs), 5.0)
    def test_N02_decimal_comma_semicolon_not_silently_rescaled(self):
        p = wtxt("pnl;x\n1,5;a\n-2,5;b\n3,25;c\n"); recs, meta = T.load_trades(p)
        self.assertEqual(meta["rows_rejected"], 3); self.assertIn("DECIMAL_HINT", meta)
        recs2, meta2 = T.load_trades(p, decimal=","); self.assertAlmostEqual(sum(r[1] for r in recs2), 2.25); self.assertEqual(meta2["decimal_assumed"], ",")
    def test_N03_time_col_dayfirst_not_string_sorted(self):
        p = wtxt("exit_time,pnl\n28/01/2024,1\n29/01/2024,1\n02/02/2024,-1\n03/02/2024,1\n")
        recs, meta = T.load_trades(p, time_col="exit_time", dayfirst=True); self.assertEqual(meta["time_column_order"], "ascending"); self.assertEqual([r[1] for r in recs], [1, 1, -1, 1])
        recs2, meta2 = T.load_trades(wtxt("exit_time,pnl\nweek1,1\nweek2,2\n"), time_col="exit_time"); self.assertIn("UNVERIFIABLE", meta2["time_column_order"])
    def test_N04_t_ci_reported(self):
        s = T.stats([2.0, 3.0, 1.0, 2.5, 1.5, 2.2, 1.8, 2.9], boot=50); lo, hi = s["expectancy_t_ci_95"]
        self.assertLess(lo, s["expectancy_per_trade"]); self.assertGreater(hi, s["expectancy_per_trade"])
        # n=3, values -2,1,0.5: mean -0.1667, sd 1.607, se .928, t crit(df2)=4.303 -> [-4.16, 3.83] straddles 0
        s3 = T.stats([-2.0, 1.0, 0.5], boot=50); self.assertLess(s3["expectancy_t_ci_95"][0], 0); self.assertGreater(s3["expectancy_t_ci_95"][1], 0); self.assertAlmostEqual(s3["expectancy_t_ci_95"][0], -4.16, places=1)
    def test_N13_positive_cost_warning(self):
        p = wtxt("profit,commission\n5,1\n-2,1\n"); recs, meta = T.load_trades(p, pnl_col="profit", cost_cols=["commission"]); self.assertIn("COST_SIGN_WARNING", meta)

class Round3(unittest.TestCase):   # M-01 (ambiguous d/m dates)
    def test_M01_ambiguous_dmy_not_resorted(self):
        p = wtxt("exit_time,pnl\n05/01/2024,1\n06/01/2024,1\n07/02/2024,-1\n08/02/2024,1\n")   # chronological as d/m; as m/d it would look UNSORTED
        recs, meta = T.load_trades(p, time_col="exit_time"); self.assertIn("UNVERIFIABLE", meta["time_column_order"]); self.assertIn("WARNING_TIME", meta); self.assertEqual([r[1] for r in recs], [1, 1, -1, 1])
        recs2, meta2 = T.load_trades(p, time_col="exit_time", dayfirst=True); self.assertEqual(meta2["time_column_order"], "ascending")
    def test_M01_inconsistent_detected_and_audit_flags(self):
        self.assertEqual(A.detect_slash_convention(["13/01/2024", "01/14/2024"]), "inconsistent"); self.assertEqual(A.detect_slash_convention(["13/01/2024"]), "dayfirst")
        self.assertEqual(A.detect_slash_convention(["01/13/2024"]), "monthfirst"); self.assertIsNone(A.detect_slash_convention(["2024-01-01"]))
        lines = ["timestamp,open,high,low,close"] + [f"{d:02d}/01/2024 00:00,1,1.1,0.9,1" for d in range(1, 12)]
        self.assertIn("DATE_FORMAT_AMBIGUOUS", codes(A.audit(wtxt("\n".join(lines) + "\n"))))

class Tools(unittest.TestCase):
    def test_wilson_known(self):  # 8/10: standard Wilson 95% interval = [0.4902, 0.9433]
        lo, hi = T.wilson(8, 10); self.assertAlmostEqual(lo, 0.4902, places=3); self.assertAlmostEqual(hi, 0.9433, places=3)
    def test_periods_table(self):
        p = wtxt("exit_time,pnl\n2024-01-05,10\n2024-02-05,-4\n2024-04-02,5\n2024-05-02,-9\n2024-06-02,-1\n"); recs, _ = T.load_trades(p, time_col="exit_time")
        q = T.periods_table(recs, "quarter"); self.assertEqual([r["period"] for r in q["periods"]], ["2024-Q1", "2024-Q2"]); self.assertEqual(q["periods"][0]["net"], 6); self.assertEqual(q["periods"][1]["net"], -5); self.assertEqual(q["periods_negative"], 1)
        self.assertEqual(q["periods"][0]["profit_factor"], 2.5)
    def test_montecarlo_known(self):   # all-equal-magnitude alternating: shuffles can only make dd >= some value; observed dd present; net unchanged
        P = [5, -5, 5, -5, 5, -5]; m = T.monte_carlo_dd(P, 300, 1)
        self.assertEqual(m["observed_max_drawdown"], 5); self.assertGreaterEqual(m["shuffled_max_dd_percentiles"]["p99"], 5); self.assertTrue(0 < m["share_of_shuffles_with_dd_ge_observed"] <= 1)
        lossy = [10] * 5 + [-10] * 5; self.assertEqual(T.monte_carlo_dd(lossy, 200, 2)["observed_max_drawdown"], 0 + 0 if False else T.drawdown(lossy)[0])
    def test_block_bootstrap_wider_for_dependent(self):
        rng = random.Random(5); p = []; cur = 0.0
        for _ in range(300): cur = 0.9 * cur + rng.gauss(0, 1); p.append(cur)       # strongly autocorrelated pnl
        iid = T.stats(p, boot=800, seed=1)["bootstrap_iid_95ci"]["expectancy"]; blk = T.stats(p, boot=800, seed=1, block=20)["block_bootstrap_expectancy_95ci"]["interval"]
        self.assertGreater(blk[1] - blk[0], 1.5 * (iid[1] - iid[0]))
    def test_cli_new_subcommands(self):
        p = wtxt("exit_time,pnl\n" + "\n".join(f"2024-{(i % 12) + 1:02d}-0{(i % 8) + 1},{(-1) ** i * (i % 5 + 1)}" for i in range(40)) + "\n")
        for args in (["periods", p, "--time-col", "exit_time", "--freq", "month"], ["montecarlo", p, "--sims", "100"], ["stats", p, "--boot", "100", "--block", "5"]):
            r = subprocess.run([sys.executable, SC] + args, capture_output=True, text=True); self.assertEqual(r.returncode, 0, r.stderr); json.loads(r.stdout)
    def test_M02_comma_in_semicolon_file_warns(self):
        recs, meta = T.load_trades(wtxt("pnl;x\n0,125;a\n1,5;b\n"), decimal="."); self.assertIn("DECIMAL_WARNING", meta)

if __name__ == "__main__": unittest.main(verbosity=2)
