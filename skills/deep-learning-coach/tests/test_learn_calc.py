"""Unit tests for scripts/learn_calc.py. Run: python3 tests/test_learn_calc.py"""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "learn_calc.py")


def run(cmd, data, *args, raw=None):
    with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f:
        f.write(raw if raw is not None else json.dumps(data))
        path = f.name
    try:
        p = subprocess.run([sys.executable, "-I", SCRIPT, cmd, path, *args], capture_output=True, text=True)
    finally:
        os.unlink(path)
    return p.returncode, p.stdout, p.stderr


def N(i, tier="MUST", hours=1, pre=(), **kw):
    d = {"id": i, "tier": tier, "hours": hours, "prereqs": list(pre)}
    d.update(kw)
    return d


class TestGraph(unittest.TestCase):  # U-graph
    def test_order_and_hours(self):
        rc, o, _ = run("graph", {"nodes": [N("B", pre=["A"], hours=2), N("A", hours=3), N("C", "COULD", 4, ["B"])]})
        self.assertEqual(rc, 0)
        self.assertIn("ORDER A > B > C", o)
        self.assertIn("HOURS MUST 5 | SHOULD 0 | COULD 4 | ALL 9", o)
        self.assertIn("DEPTH A=0 B=1 C=2", o)

    def test_cycle_is_error_and_no_order(self):
        rc, o, _ = run("graph", {"nodes": [N("A", pre=["B"]), N("B", pre=["A"])]})
        self.assertEqual(rc, 2)
        self.assertIn("E_CYCLE", o)
        self.assertNotIn("ORDER ", o)

    def test_self_prereq(self):
        rc, o, _ = run("graph", {"nodes": [N("A", pre=["A"])]})
        self.assertEqual(rc, 2); self.assertIn("E_SELF_PREREQ", o)

    def test_unknown_prereq_and_dup(self):
        rc, o, _ = run("graph", {"nodes": [N("A", pre=["Q"]), N("A")]})
        self.assertEqual(rc, 2); self.assertIn("E_UNKNOWN_PREREQ", o); self.assertIn("E_DUP_ID", o)

    def test_tier_inversion_warning(self):
        rc, o, _ = run("graph", {"nodes": [N("A", "COULD"), N("B", "MUST", pre=["A"])]})
        self.assertEqual(rc, 0); self.assertIn("W_TIER_INVERSION B (MUST) requires A (COULD)", o)

    def test_no_inversion_when_must_requires_must(self):
        _, o, _ = run("graph", {"nodes": [N("A"), N("B", "COULD", pre=["A"])]})
        self.assertNotIn("W_TIER_INVERSION", o)

    def test_unknown_hours_reported_not_summed(self):
        _, o, _ = run("graph", {"nodes": [N("A", hours=None), N("B", hours=2)]})
        self.assertIn("UNKNOWN hours for 1 node(s): A", o); self.assertIn("ALL 2", o)

    def test_bad_tier_level_hours(self):
        rc, o, _ = run("graph", {"nodes": [N("A", tier="HIGH"), N("B", level="guru"), N("C", hours=-1), N("D", hours=True)]})
        self.assertEqual(rc, 2)
        for c in ("E_BAD_TIER", "E_BAD_LEVEL", "E_BAD_HOURS"):
            self.assertIn(c, o)

    def test_malformed_inputs_no_traceback(self):
        for raw in ("[]", "{}", '{"nodes": 3}', "not json", '{"nodes":[1,2]}', '{"nodes":[{"id":"A","tier":"MUST","prereqs":"B"}]}'):
            rc, o, e = run("graph", None, raw=raw)
            self.assertEqual(rc, 2, raw); self.assertNotIn("Traceback", e + o)

    def test_missing_file(self):
        p = subprocess.run([sys.executable, "-I", SCRIPT, "graph", "/nonexistent.json"], capture_output=True, text=True)
        self.assertEqual(p.returncode, 2); self.assertIn("E_NO_FILE", p.stdout)

    def test_tie_break_by_input_order(self):
        _, o, _ = run("graph", {"nodes": [N("Z"), N("A")]})
        self.assertIn("ORDER Z > A", o)

    def test_tier_priority_among_ready_nodes(self):
        _, o, _ = run("graph", {"nodes": [N("C", "COULD"), N("S", "SHOULD"), N("M", "MUST"), N("M2", "MUST", pre=["C"])]})
        self.assertIn("ORDER M > S > C > M2", o)

    def test_tier_priority_never_breaks_prereqs(self):
        _, o, _ = run("graph", {"nodes": [N("M", "MUST", pre=["C"]), N("C", "COULD")]})
        self.assertIn("ORDER C > M", o)

    def test_diamond_depth(self):
        _, o, _ = run("graph", {"nodes": [N("A"), N("B", pre=["A"]), N("C", pre=["A"]), N("D", pre=["B", "C"])]})
        self.assertIn("DEPTH A=0 B=1 C=1 D=2", o)


class TestPlan(unittest.TestCase):  # U-plan
    G = {"nodes": [N("A", hours=10), N("B", "SHOULD", 10, ["A"]), N("C", "COULD", 10, ["B"])]}

    def test_fit_yes_and_weeks(self):
        rc, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6")
        self.assertEqual(rc, 0)
        self.assertIn("A (MUST) 10 h, cumulative 10 h, finishes in week 2", o)
        self.assertIn("C (COULD) 10 h, cumulative 30 h, finishes in week 6", o)
        self.assertIn("FIT YES: 30 h required <= 30 h capacity (slack 0 h)", o)

    def test_fit_no_shortfall(self):
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "4")
        self.assertIn("FIT NO: 30 h required > 20 h capacity (shortfall 10 h; 6 weeks needed at 5 h/week usable)", o)

    def test_buffer_reduces_capacity(self):
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6", "--buffer", "0.2")
        self.assertIn("capacity = 5 h/week x 6 weeks x (1 - buffer 0.2) = 24 h", o)
        self.assertIn("FIT NO: 30 h required > 24 h capacity (shortfall 6 h; 7.5 weeks needed at 4 h/week usable)", o)

    def test_include_excludes_and_warns(self):
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6", "--include", "MUST,COULD")
        self.assertIn("W_PREREQ_EXCLUDED C requires B (SHOULD)", o)
        self.assertIn("INCLUDED MUST,COULD: 2 lessons, 20 h required", o)

    def test_must_alone_does_not_fit(self):
        g = {"nodes": [N("A", hours=100), N("B", "SHOULD", 1, ["A"])]}
        _, o, _ = run("plan", g, "--hours-per-week", "2", "--weeks", "2", "--include", "MUST")
        self.assertIn("W_MUST_DOES_NOT_FIT", o)

    def test_retention_week_lines(self):
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6")
        self.assertIn("A (MUST) 10 h, cumulative 10 h, finishes in week 2, earliest retention check week 3", o)
        self.assertIn("RETENTION LAST EARLIEST CHECK week 7", o)
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6", "--retention-days", "14")
        self.assertIn("earliest retention check week 4", o)
        _, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6", "--retention-days", "0")
        self.assertIn("A (MUST) 10 h, cumulative 10 h, finishes in week 2, earliest retention check week 2", o)
        rc, o, _ = run("plan", self.G, "--hours-per-week", "5", "--weeks", "6", "--retention-days", "-1")
        self.assertEqual(rc, 2)

    def test_bad_args_error(self):
        for args in (("--hours-per-week", "0", "--weeks", "3"), ("--hours-per-week", "3", "--weeks", "-1"),
                     ("--hours-per-week", "3", "--weeks", "3", "--buffer", "1"), ("--hours-per-week", "3", "--weeks", "3", "--include", "BIG")):
            rc, o, _ = run("plan", self.G, *args)
            self.assertEqual(rc, 2, args); self.assertIn("no plan printed", o)

    def test_cycle_blocks_plan(self):
        g = {"nodes": [N("A", pre=["B"]), N("B", pre=["A"])]}
        rc, o, _ = run("plan", g, "--hours-per-week", "3", "--weeks", "3")
        self.assertEqual(rc, 2); self.assertIn("E_CYCLE", o); self.assertNotIn("FIT", o)

    def test_unknown_hours_flagged(self):
        g = {"nodes": [N("A", hours=4), N("B", hours=None, pre=["A"])]}
        _, o, _ = run("plan", g, "--hours-per-week", "2", "--weeks", "5")
        self.assertIn("UNKNOWN hours for B", o); self.assertIn("B (MUST) hours UNKNOWN", o)


class TestSchedule(unittest.TestCase):  # U-schedule
    def S(self, items, today="2026-12-20", **kw):
        d = {"items": items}; d.update(kw)
        return run("schedule", d, "--today", today)

    def test_new_item_due_after_first_rung(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-19", "reviews": []}])
        self.assertIn("a: DUE TODAY 2026-12-20", o)

    def test_overdue_and_not_yet(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-10", "reviews": []},
                          {"id": "b", "taught": "2026-12-19", "reviews": [{"date": "2026-12-20", "ok": True}]}])
        self.assertIn("a: OVERDUE by 9 day(s), was due 2026-12-11", o)
        self.assertIn("b: NOT YET, due 2026-12-23 in 3 day(s)", o)

    def test_overdue_by_one_day(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-18", "reviews": []}])
        self.assertIn("a: OVERDUE by 1 day(s), was due 2026-12-19", o)

    def test_fail_resets_ladder(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-01", "reviews": [
            {"date": "2026-12-02", "ok": True}, {"date": "2026-12-05", "ok": True}, {"date": "2026-12-12", "ok": False}]}])
        self.assertIn("a: OVERDUE by 7 day(s), was due 2026-12-13 (step 1", o)

    def test_ladder_complete(self):
        revs = [{"date": d, "ok": True} for d in ("2026-12-02", "2026-12-05", "2026-12-12", "2026-12-26", "2027-01-25")]
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-01", "reviews": revs}], today="2027-02-01")
        self.assertIn("a: LADDER COMPLETE after 5 reviews", o)

    def test_custom_ladder(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-18", "reviews": []}], ladder=[2, 4])
        self.assertIn("a: DUE TODAY 2026-12-20", o)

    def test_action_line(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-10", "reviews": []}, {"id": "b", "taught": "2026-12-20", "reviews": []},
                          {"id": "c", "taught": "2026-12-19", "reviews": []}])
        self.assertIn("ACTION NEEDED NOW 2 of 3 items (OVERDUE 1 + DUE TODAY 1)", o)

    def test_summary_counts(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-10", "reviews": []}, {"id": "b", "taught": "2026-12-20", "reviews": []}])
        self.assertIn("SUMMARY 2 items: OVERDUE 1, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0", o)

    def test_errors(self):
        cases = [
            [{"id": "a", "taught": "2026-13-01", "reviews": []}],
            [{"id": "a", "taught": "2026-12-10", "reviews": [{"date": "2026-12-09", "ok": True}]}],
            [{"id": "a", "taught": "2026-12-10", "reviews": [{"date": "2026-12-25", "ok": True}]}],
            [{"id": "a", "taught": "2026-12-25", "reviews": []}],
            [{"id": "a", "taught": "2026-12-10", "reviews": [{"date": "2026-12-11", "ok": "yes"}]}],
            [{"taught": "2026-12-10"}],
        ]
        for items in cases:
            rc, o, e = self.S(items)
            self.assertEqual(rc, 2, items); self.assertNotIn("Traceback", e)
            self.assertNotIn("OVERDUE", o)

    def test_bad_today_and_ladder(self):
        rc, o, _ = run("schedule", {"items": [{"id": "a", "taught": "2026-12-01"}]}, "--today", "tomorrow")
        self.assertEqual(rc, 2)
        rc, o, _ = self.S([{"id": "a", "taught": "2026-12-01"}], ladder=[0, 2])
        self.assertEqual(rc, 2); self.assertIn("E_BAD_LADDER", o)

    def test_non_increasing_ladder_warns(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-19"}], ladder=[3, 3])
        self.assertIn("W_LADDER_NOT_INCREASING", o)

    def test_heuristic_disclosed(self):
        _, o, _ = self.S([{"id": "a", "taught": "2026-12-19"}])
        self.assertIn("heuristic default, not a proven optimum", o)


def A(d, item, kind="recall", ok=True, hint=False, tag=None):
    x = {"date": d, "item": item, "kind": kind, "correct": ok, "hint": hint}
    if tag: x["tag"] = tag
    return x


class TestMastery(unittest.TestCase):  # U-mastery
    def M(self, attempts, taught="2026-12-01", *args):
        return run("mastery", {"skills": [{"id": "s", "taught": taught, "attempts": attempts}]}, *args)

    def test_one_correct_not_mastered(self):
        _, o, _ = self.M([A("2026-12-01", "q1")])
        self.assertIn("s: NOT YET", o); self.assertNotIn("MASTERED by", o.split("RULE")[1].split("\n", 1)[1])

    def test_mastered_all_criteria(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-03", "q2", "apply"), A("2026-12-09", "q3", "transfer")])
        self.assertIn("s: MASTERED by the rule above", o)

    def test_hint_does_not_count(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-03", "q2", "apply", hint=True), A("2026-12-09", "q3", "transfer")])
        self.assertIn("NOT YET", o); self.assertIn("distinct correct no-hint items 2 < 3", o)

    def test_duplicate_item_counts_once(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-03", "q1", "apply"), A("2026-12-09", "q1", "apply")])
        self.assertIn("distinct correct no-hint items 1 < 3", o)

    def test_needs_apply_transfer(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-03", "q2"), A("2026-12-09", "q3")])
        self.assertIn("MISSING no correct apply/transfer item", o)

    def test_needs_retention_delay(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-02", "q2", "apply"), A("2026-12-03", "q3")])
        self.assertIn("MISSING no correct no-hint answer >= 7 days after teaching", o)

    def test_retention_boundary_inclusive(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-02", "q2", "apply"), A("2026-12-08", "q3")])
        self.assertIn("MASTERED by", o)

    def test_latest_wrong_blocks(self):
        _, o, _ = self.M([A("2026-12-01", "q1"), A("2026-12-03", "q2", "apply"), A("2026-12-09", "q3"), A("2026-12-10", "q4", ok=False, tag="t")])
        self.assertIn("MISSING latest attempt is wrong", o); self.assertIn("NOT YET", o)

    def test_order_independent_of_input_order(self):
        _, o, _ = self.M([A("2026-12-09", "q3"), A("2026-12-01", "q1"), A("2026-12-03", "q2", "apply")])
        self.assertIn("MASTERED by", o)

    def test_latest_is_by_date_not_input_order(self):
        _, o, _ = self.M([A("2026-12-10", "q4", ok=False, tag="t"), A("2026-12-01", "q1"), A("2026-12-03", "q2", "apply"), A("2026-12-09", "q3")])
        self.assertIn("MISSING latest attempt is wrong", o)

    def test_needs_more_and_retention_date_lines(self):
        _, o, _ = self.M([A("2026-12-01", "q1")])
        self.assertIn("distinct correct no-hint items 1 < 3 (needs 2 more)", o)
        self.assertIn("(counts from 2026-12-08)", o)
        self.assertIn("RETENTION ANSWERS COUNT FROM 2026-12-08 (last teaching 2026-12-01 + 7 days)", o)

    def test_retaught_restarts_retention_delay(self):
        att = [A("2026-12-01", "q1"), A("2026-12-02", "q2", "apply"), A("2026-12-09", "q3")]
        d = {"skills": [{"id": "s", "taught": "2026-12-01", "attempts": att}]}
        _, o, _ = run("mastery", d); self.assertIn("MASTERED by", o)
        d["skills"][0]["retaught"] = "2026-12-05"
        _, o, _ = run("mastery", d)
        self.assertIn("NOT YET", o); self.assertIn("counts from 2026-12-12", o)
        d["skills"][0]["retaught"] = ["2026-12-01", "2026-12-02"]
        _, o, _ = run("mastery", d); self.assertIn("MASTERED by", o)

    def test_retaught_bad(self):
        d = {"skills": [{"id": "s", "taught": "2026-12-01", "retaught": "soon", "attempts": []}]}
        rc, o, _ = run("mastery", d); self.assertEqual(rc, 2)
        d["skills"][0]["retaught"] = 5
        rc, o, _ = run("mastery", d); self.assertEqual(rc, 2); self.assertIn("E_BAD_RETAUGHT", o)

    def test_no_evidence(self):
        _, o, _ = self.M([])
        self.assertIn("s: NO EVIDENCE (0 attempts); mastery UNKNOWN", o)

    def test_misconception_tally_sorted(self):
        _, o, _ = self.M([A("2026-12-01", "a", ok=False, tag="y"), A("2026-12-02", "b", ok=False, tag="x"),
                          A("2026-12-03", "c", ok=False, tag="x"), A("2026-12-04", "d", ok=False)])
        self.assertIn("MISCONCEPTIONS x x2, y x1", o); self.assertIn("W_UNTAGGED 1", o)

    def test_next_difficulty(self):
        _, o, _ = self.M([A("2026-12-01", "a"), A("2026-12-02", "b")]); self.assertIn("HARDER", o)
        _, o, _ = self.M([A("2026-12-01", "a", ok=False), A("2026-12-02", "b", ok=False)]); self.assertIn("EASIER or re-teach", o)
        _, o, _ = self.M([A("2026-12-01", "a"), A("2026-12-02", "b", ok=False)]); self.assertIn("SAME level", o)

    def test_custom_limits(self):
        _, o, _ = self.M([A("2026-12-01", "q1", "apply")], "2026-12-01", "--min-items", "1", "--retention-days", "0")
        self.assertIn("MASTERED by", o)

    def test_errors(self):
        bad = [[A("2026-11-30", "q")], [{"date": "x", "item": "q", "kind": "recall", "correct": True}],
               [A("2026-12-02", "q", kind="guess")], [{"date": "2026-12-02", "item": "q", "kind": "recall", "correct": "yes"}], ["x"]]
        for att in bad:
            rc, o, e = self.M(att)
            self.assertEqual(rc, 2, att); self.assertNotIn("Traceback", e)
            self.assertNotIn("MASTERED by", o.split("\n", 1)[-1])

    def test_bad_limits(self):
        rc, o, _ = self.M([A("2026-12-01", "q")], "2026-12-01", "--min-items", "0")
        self.assertEqual(rc, 2); self.assertIn("E_BAD_LIMIT", o)


class TestRubric(unittest.TestCase):  # U-rubric
    C = [{"id": "C1", "name": "correct", "max": 4, "weight": 60}, {"id": "C2", "name": "explained", "max": 2, "weight": 40}]

    def test_weighted_total(self):
        _, o, _ = run("rubric", {"criteria": self.C, "scores": {"C1": 3, "C2": 1}})
        self.assertIn("C1 correct: 3/4, weight 60 -> 45 points", o); self.assertIn("TOTAL 65%", o)

    def test_threshold_verdict(self):
        _, o, _ = run("rubric", {"criteria": self.C, "scores": {"C1": 3, "C2": 1}}, "--pass", "65")
        self.assertIn("VERDICT MEETS against owner threshold 65%", o)
        _, o, _ = run("rubric", {"criteria": self.C, "scores": {"C1": 3, "C2": 1}}, "--pass", "66")
        self.assertIn("VERDICT BELOW", o)

    def test_no_threshold_no_verdict(self):
        _, o, _ = run("rubric", {"criteria": self.C, "scores": {"C1": 4, "C2": 2}})
        self.assertNotIn("VERDICT", o); self.assertIn("no pass threshold supplied", o)

    def test_unscored_is_partial(self):
        _, o, _ = run("rubric", {"criteria": self.C, "scores": {"C1": 4}}, "--pass", "50")
        self.assertIn("C2 explained: UNKNOWN (not scored)", o); self.assertIn("TOTAL PARTIAL 100% of the 60 weight scored", o)
        self.assertNotIn("VERDICT", o)

    def test_weights_not_100_warns(self):
        c = [{"id": "C1", "max": 1, "weight": 30}, {"id": "C2", "max": 1, "weight": 30}]
        _, o, _ = run("rubric", {"criteria": c, "scores": {"C1": 1, "C2": 0}})
        self.assertIn("W_WEIGHTS_SUM weights sum to 60", o); self.assertIn("TOTAL 50%", o)

    def test_errors(self):
        for d in ({"criteria": self.C, "scores": {"C1": 5}}, {"criteria": self.C, "scores": {"C9": 1}},
                  {"criteria": [{"id": "C1", "max": 0, "weight": 1}], "scores": {}}, {"criteria": [], "scores": {}},
                  {"criteria": self.C + self.C, "scores": {}}, {"criteria": self.C, "scores": {"C1": -1}}):
            rc, o, e = run("rubric", d)
            self.assertEqual(rc, 2, d); self.assertNotIn("Traceback", e); self.assertNotIn("TOTAL", o)


if __name__ == "__main__":
    unittest.main(verbosity=1)
