import json, os, subprocess, sys, tempfile, unittest
HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "growth_calc.py")
INP = os.path.join(HERE, "inputs")


def run(*args):
    p = subprocess.run([sys.executable, SCRIPT, *args], capture_output=True, text=True)
    return p.returncode, p.stdout


def tmp(obj):
    f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False, encoding="utf-8")
    json.dump(obj, f)
    f.close()
    return f.name


def habit(entries, target=3, hid="h"):
    return {"habits": [{"id": hid, "name": "n", "target_per_week": target,
                        "entries": [{"date": d, "status": s} for d, s in entries]}]}


class Habits(unittest.TestCase):
    def test_week_counts_and_unlogged_not_missed(self):
        # Mon 2026-12-07 .. Wed; Thu-Sun unlogged
        f = tmp(habit([("2026-12-07", "done"), ("2026-12-08", "minimum"), ("2026-12-09", "missed")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertEqual(rc, 0)
        self.assertIn("WEEK 2026-12-07: done 1, minimum 1, missed 1; logged 3 of 7 days; reached 2 of 3", out)
        self.assertIn("0 unlogged days in range", out)  # range ends at last entry

    def test_unlogged_gap_inside_range(self):
        f = tmp(habit([("2026-12-07", "done"), ("2026-12-10", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("2 unlogged days in range (UNKNOWN, not counted as missed)", out)
        self.assertIn("missed 0", out)

    def test_longest_run_requires_consecutive_days(self):
        f = tmp(habit([("2026-12-01", "done"), ("2026-12-02", "done"), ("2026-12-04", "done"),
                       ("2026-12-05", "minimum"), ("2026-12-06", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("LONGEST RUN of consecutive logged days with done/minimum: 3 day(s)", out)

    def test_missed_breaks_run(self):
        f = tmp(habit([("2026-12-01", "done"), ("2026-12-02", "done"), ("2026-12-03", "missed"),
                       ("2026-12-04", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("LONGEST RUN of consecutive logged days with done/minimum: 2 day(s)", out)

    def test_trailing_misses_and_days_since(self):
        rc, out = run("habits", os.path.join(INP, "b12_habits.json"), "--today", "2026-12-13")
        self.assertIn("TRAILING MISSES: last 3 logged entries in a row are missed; latest miss 2026-12-12 (1 day(s) before today)", out)
        self.assertIn("LONGEST RUN of consecutive logged days with done/minimum: 12 day(s)", out)

    def test_no_trailing_line_when_latest_is_done(self):
        f = tmp(habit([("2026-12-01", "missed"), ("2026-12-02", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-05")
        self.assertNotIn("TRAILING MISSES", out)
        self.assertIn("LATEST ENTRY: 2026-12-02 is done; last done/minimum 2026-12-02 (3 day(s) before today)", out)

    def test_few_days_no_trend(self):
        f = tmp(habit([("2026-12-07", "done"), ("2026-12-08", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("NO TREND: only 2 logged days (needs 14)", out)
        self.assertIn("W_FEW_DAYS", out)
        self.assertNotIn("TREND (last", out)

    def test_trend_needs_two_dense_weeks(self):
        # 14 logged days but spread so no two weeks have >=5 logged days
        ents = [(f"2026-11-{d:02d}", "done") for d in range(2, 8)]  # week 1: 6 days
        ents += [(f"2026-11-{d:02d}", "done") for d in range(9, 12)]  # week 2: 3 days
        ents += [(f"2026-11-{d:02d}", "missed") for d in range(16, 21)]  # week 3: 5 days -> weeks 1 and 3 dense, not adjacent
        f = tmp(habit(ents))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("TREND (last two weeks with 5+ logged days): week 2026-11-02 reached 6, week 2026-11-16 reached 0 (-6)", out)

    def test_trend_value_b01(self):
        rc, out = run("habits", os.path.join(INP, "b01_habits.json"), "--today", "2026-12-13")
        self.assertIn("week 2026-11-30 reached 5, week 2026-12-07 reached 4 (-1); two weeks are not a pattern", out)
        self.assertIn("NO TREND: only 12 logged days (needs 14)", out)

    def test_bad_inputs_stop_with_no_counts(self):
        rc, out = run("habits", os.path.join(INP, "b04_habits_bad.json"), "--today", "2026-12-13")
        self.assertEqual(rc, 2)
        for code in ("E_DUP_DATE", "E_BAD_STATUS", "E_FUTURE_DATE", "E_BAD_DATE"):
            self.assertIn(code, out)
        self.assertNotIn("WEEK ", out)
        self.assertNotIn("TREND", out)

    def test_duplicate_same_status_is_warning(self):
        f = tmp(habit([("2026-12-01", "done"), ("2026-12-01", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertEqual(rc, 0)
        self.assertIn("W_DUP_ENTRY", out)
        self.assertIn("done 1,", out)

    def test_target_validation(self):
        for bad in (0, 8, "5", True, 2.5):
            f = tmp(habit([("2026-12-01", "done")], target=bad))
            rc, out = run("habits", f, "--today", "2026-12-13")
            self.assertEqual(rc, 2, bad)
            self.assertIn("E_TARGET", out)

    def test_duplicate_habit_id_and_missing_id(self):
        obj = habit([("2026-12-01", "done")])
        obj["habits"].append(dict(obj["habits"][0]))
        rc, out = run("habits", tmp(obj), "--today", "2026-12-13")
        self.assertEqual(rc, 2)
        self.assertIn("E_DUP_HABIT", out)
        obj2 = {"habits": [{"name": "x", "target_per_week": 3, "entries": []}]}
        rc, out = run("habits", tmp(obj2), "--today", "2026-12-13")
        self.assertIn("E_NO_ID", out)

    def test_empty_and_malformed_files(self):
        rc, out = run("habits", tmp({"habits": []}))
        self.assertEqual(rc, 2); self.assertIn("E_NO_HABITS", out)
        rc, out = run("habits", "/nonexistent.json")
        self.assertEqual(rc, 2); self.assertIn("E_FILE", out)
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False); f.write("{bad"); f.close()
        rc, out = run("habits", f.name)
        self.assertEqual(rc, 2); self.assertIn("E_JSON", out)
        rc, out = run("habits", tmp(habit([("2026-12-01", "done")])), "--today", "2026/12/13")
        self.assertEqual(rc, 2); self.assertIn("E_TODAY", out)

    def test_habit_without_entries(self):
        rc, out = run("habits", tmp(habit([])), "--today", "2026-12-13")
        self.assertEqual(rc, 0)
        self.assertIn("NO ENTRIES", out)

    def test_note_is_neutral(self):
        rc, out = run("habits", os.path.join(INP, "b01_habits.json"), "--today", "2026-12-13")
        self.assertIn("say nothing about effort or worth", out)
        for bad in ("fail", "lazy", "streak broken", "shame"):
            self.assertNotIn(bad, out.lower())

    def test_week_boundaries_monday_start(self):
        # Sunday 2026-12-06 belongs to week of 2026-11-30; Monday 2026-12-07 starts a new week
        f = tmp(habit([("2026-12-06", "done"), ("2026-12-07", "done")]))
        rc, out = run("habits", f, "--today", "2026-12-13")
        self.assertIn("WEEK 2026-11-30: done 1", out)
        self.assertIn("WEEK 2026-12-07: done 1", out)


class Time(unittest.TestCase):
    base = {"sleep_hours_per_day": 7, "fixed_hours_per_week": {"work": 40},
            "domains": [{"name": "a", "priority": 1, "actual_hours": 10},
                        {"name": "b", "priority": 2, "actual_hours": 5}]}

    def test_available_and_fit(self):
        rc, out = run("time", tmp(self.base))
        self.assertEqual(rc, 0)
        self.assertIn("sleep 49 h; fixed commitments 40 h (work 40); AVAILABLE for domains 79 h", out)
        self.assertIn("ACTUAL: 15 h across 2 domains", out)
        self.assertIn("FIT ACTUAL YES: unallocated 64 h", out)
        self.assertIn("MISMATCH: none", out)

    def test_mismatch_pairs(self):
        rc, out = run("time", os.path.join(INP, "b03_time.json"))
        self.assertIn("MISMATCH: P1 health gets 2 h, less than P2 family (3 h)", out)
        self.assertIn("MISMATCH: P1 health gets 2 h, less than P4 gaming and social media (22 h)", out)
        self.assertEqual(out.count("MISMATCH:"), 7)

    def test_equal_hours_is_not_a_mismatch(self):
        obj = json.loads(json.dumps(self.base))
        obj["domains"][1]["actual_hours"] = 10
        rc, out = run("time", tmp(obj))
        self.assertIn("MISMATCH: none", out)

    def test_over_allocated(self):
        obj = json.loads(json.dumps(self.base))
        obj["domains"][0]["actual_hours"] = 90
        rc, out = run("time", tmp(obj))
        self.assertIn("FIT ACTUAL NO: actual 95 h > available 79 h (over by 16 h)", out)

    def test_desired_over_available(self):
        obj = json.loads(json.dumps(self.base))
        obj["domains"][0]["desired_hours"] = 60
        obj["domains"][1]["desired_hours"] = 30
        rc, out = run("time", tmp(obj))
        self.assertIn("DESIRED: 90 h", out)
        self.assertIn("FIT DESIRED NO: desired 90 h > available 79 h (over by 11 h)", out)

    def test_desired_missing_keeps_actual(self):
        obj = json.loads(json.dumps(self.base))
        obj["domains"][0]["desired_hours"] = 20
        rc, out = run("time", tmp(obj))
        self.assertIn("DESIRED: 25 h (domains without a desired value keep their actual hours)", out)
        self.assertIn("FIT DESIRED YES: desired 25 h <= available 79 h (slack 54 h)", out)

    def test_negative_available_warns(self):
        obj = json.loads(json.dumps(self.base))
        obj["fixed_hours_per_week"] = {"work": 130}
        rc, out = run("time", tmp(obj))
        self.assertIn("W_NEGATIVE_AVAILABLE", out)
        self.assertNotIn("FIT ACTUAL", out)

    def test_energy_tally(self):
        rc, out = run("time", os.path.join(INP, "b03_time.json"))
        self.assertIn("HOURS BY ENERGY (tagged domains only): gives 6, drains 22, neutral 6 of 34 h tagged", out)

    def test_priority_errors(self):
        obj = json.loads(json.dumps(self.base))
        obj["domains"][1]["priority"] = 1
        rc, out = run("time", tmp(obj))
        self.assertEqual(rc, 2); self.assertIn("E_PRIORITY_TIE", out)
        obj["domains"][1]["priority"] = 0
        rc, out = run("time", tmp(obj))
        self.assertIn("E_PRIORITY", out)
        self.assertNotIn("AVAILABLE", out)

    def test_input_errors(self):
        for mutate, code in [
            (lambda o: o.update(sleep_hours_per_day=30), "E_SLEEP"),
            (lambda o: o.update(fixed_hours_per_week={"w": -1}), "E_FIXED"),
            (lambda o: o.update(domains=[]), "E_NO_DOMAINS"),
            (lambda o: o["domains"][0].update(actual_hours=-3), "E_HOURS"),
            (lambda o: o["domains"][0].update(energy="great"), "E_ENERGY"),
            (lambda o: o["domains"][1].update(name="a"), "E_DOMAIN_NAME"),
        ]:
            obj = json.loads(json.dumps(self.base)); mutate(obj)
            rc, out = run("time", tmp(obj))
            self.assertEqual(rc, 2, code); self.assertIn(code, out)

    def test_note_says_priorities_are_users(self):
        rc, out = run("time", os.path.join(INP, "b11_time.json"))
        self.assertIn("Priorities are the user's ranking", out)
        self.assertIn("FIT DESIRED YES: desired 37 h <= available 49 h (slack 12 h)", out)


class Purchases(unittest.TestCase):
    def test_tallies_b14(self):
        rc, out = run("purchases", os.path.join(INP, "b14_purchases.json"))
        self.assertEqual(rc, 0)
        self.assertIn("PURCHASES: 10 entries; total 7,400,000 VND", out)
        self.assertIn("PLANNED: 4 entries, 3,070,000 VND", out)
        self.assertIn("UNPLANNED: 6 entries, 4,330,000 VND", out)
        self.assertIn("UNPLANNED SHARE of amount: 59%", out)
        self.assertIn("WOULD BUY AGAIN: yes 5, no 4, unsure 1", out)
        self.assertIn("UNPLANNED AND WOULD NOT BUY AGAIN: 4 entries, 3,890,000 VND", out)
        self.assertIn("stressed 2 entries, 1,690,000 VND", out)

    def test_few_entries_warning_and_zero_total(self):
        obj = {"currency": "USD", "purchases": [{"date": "2026-12-01", "amount": 0, "planned": False}]}
        rc, out = run("purchases", tmp(obj))
        self.assertIn("W_FEW_ENTRIES", out)
        self.assertIn("not defined (total is 0)", out)
        self.assertIn("not recorded", out)

    def test_errors(self):
        obj = {"purchases": [{"date": "x", "amount": -5, "planned": "yes", "would_buy_again": "maybe"}]}
        rc, out = run("purchases", tmp(obj))
        self.assertEqual(rc, 2)
        for code in ("E_AMOUNT", "E_BAD_DATE", "E_PLANNED", "E_AGAIN"):
            self.assertIn(code, out)
        self.assertNotIn("PURCHASES:", out)

    def test_empty(self):
        rc, out = run("purchases", tmp({"purchases": []}))
        self.assertEqual(rc, 2); self.assertIn("E_NO_PURCHASES", out)

    def test_note_hands_off_finance(self):
        rc, out = run("purchases", os.path.join(INP, "b14_purchases.json"))
        self.assertIn("finance analysis", out)


class Dates(unittest.TestCase):
    def test_add_weeks(self):
        rc, out = run("dates", "--from", "2026-12-13", "--add-weeks", "2")
        self.assertEqual(rc, 0)
        self.assertIn("DATE: 2026-12-27 (Sunday) is 14 day(s) after 2026-12-13 (Sunday)", out)

    def test_add_days_crosses_year(self):
        rc, out = run("dates", "--from", "2026-12-30", "--add-days", "3")
        self.assertIn("DATE: 2027-01-02 (Saturday)", out)

    def test_between_and_order(self):
        rc, out = run("dates", "--from", "2026-12-13", "--to", "2027-01-13")
        self.assertIn("DAYS BETWEEN 2026-12-13 and 2027-01-13: 31 day(s); 2027-01-13 is after 2026-12-13", out)
        rc, out = run("dates", "--from", "2026-12-13", "--to", "2026-12-10")
        self.assertIn("3 day(s); 2026-12-10 is before 2026-12-13", out)

    def test_errors(self):
        self.assertEqual(run("dates", "--from", "13/12/2026", "--add-days", "1")[0], 2)
        self.assertIn("E_ARGS", run("dates", "--from", "2026-12-13")[1])
        self.assertIn("E_ARGS", run("dates", "--from", "2026-12-13", "--add-days", "1", "--to", "2026-12-20")[1])
        self.assertIn("E_DATE", run("dates", "--from", "2026-12-13", "--to", "x")[1])


class TimeGaps(unittest.TestCase):
    def test_gap_total_and_largest(self):
        rc, out = run("time", os.path.join(INP, "b11_time.json"))
        self.assertIn("GAP TOTAL (desired minus actual, domains with a desired value): +17 h", out)
        self.assertIn("LARGEST GAP: income side project +5 h", out)

    def test_largest_gap_tie_and_none(self):
        rc, out = run("time", os.path.join(INP, "b03_time.json"))
        self.assertIn("LARGEST GAP: family +5 h", out)
        obj = {"sleep_hours_per_day": 7, "fixed_hours_per_week": {},
               "domains": [{"name": "a", "priority": 1, "actual_hours": 5, "desired_hours": 5}]}
        rc, out = run("time", tmp(obj))
        self.assertIn("LARGEST GAP: none", out)
        obj["domains"].append({"name": "b", "priority": 2, "actual_hours": 1, "desired_hours": 4})
        obj["domains"].append({"name": "c", "priority": 3, "actual_hours": 2, "desired_hours": 5})
        rc, out = run("time", tmp(obj))
        self.assertIn("LARGEST GAP: b +3 h, c +3 h", out)

    def test_no_gap_lines_without_desired(self):
        obj = {"sleep_hours_per_day": 7, "fixed_hours_per_week": {},
               "domains": [{"name": "a", "priority": 1, "actual_hours": 5}]}
        rc, out = run("time", tmp(obj))
        self.assertNotIn("GAP TOTAL", out)

    def test_purchases_names_finance_skill(self):
        rc, out = run("purchases", os.path.join(INP, "b14_purchases.json"))
        self.assertIn("personal-finance-analyst", out)


if __name__ == "__main__":
    unittest.main()
