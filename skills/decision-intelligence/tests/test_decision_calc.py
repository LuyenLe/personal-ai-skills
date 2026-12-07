#!/usr/bin/env python3
"""Unit tests for scripts/decision_calc.py. Run: python3 tests/test_decision_calc.py"""
import json, os, subprocess, sys, tempfile, unittest, datetime, copy

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "decision_calc.py")
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import decision_calc as dc  # noqa: E402


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def ev_doc(p=True):
    sc = [{"id": "w"}, {"id": "b"}, {"id": "g"}]
    if p:
        for s, v in zip(sc, (0.3, 0.5, 0.2)):
            s["p"] = v
    return {"unit": "k", "scenarios": sc, "options": [
        {"id": "A", "payoffs": {"w": -20, "b": 0, "g": 10}},
        {"id": "B", "payoffs": {"w": -8, "b": 12, "g": 30}},
        {"id": "C", "payoffs": {"w": -60, "b": 25, "g": 70}}]}


def run_ev(d, sweep=None):
    return dc.cmd_ev(d, sweep)


def reg_doc():
    return {"options": [{"id": "O1", "status_quo": True}, {"id": "O2"}], "recommended_option": "O2",
            "evidence": [
                {"id": "E1", "label": "FACT", "text": "t", "source": "s", "reliability": "high", "date": "2026-11-01", "supports": ["O2"], "against": ["O1"]},
                {"id": "E2", "label": "UNKNOWN", "text": "u"},
                {"id": "E3", "label": "INFERENCE", "text": "i", "basis": ["E1"], "against": ["O2"]}],
            "actions": [{"id": "S1", "owner": "o", "deadline": "2026-12-20", "depends_on": []}],
            "review_triggers": [{"kind": "stop", "condition": "c"}]}


def run_reg(d, today=None, age=None):
    return dc.cmd_register(d, today, age)


class EV(unittest.TestCase):
    def test_expected_values_and_evpi(self):
        errs, out = run_ev(ev_doc())
        self.assertEqual(errs, [])
        t = "\n".join(out)
        self.assertIn("'A': -4.0, 'B': 9.6, 'C': 8.5", t)
        self.assertIn("EVPI (upper bound on what perfect information about the scenario is worth, same units): 14.5", t)
        self.assertIn("top: B", t)

    def test_dominance(self):
        _, out = run_ev(ev_doc())
        self.assertIn("B dominates A", "\n".join(out))
        self.assertNotIn("C dominates", "\n".join(out))

    def test_no_dominance_when_equal(self):
        d = ev_doc(False)
        d["options"][1]["payoffs"] = dict(d["options"][0]["payoffs"])
        _, out = run_ev(d)
        self.assertIn("DOMINANCE: none", "\n".join(out))

    def test_lenses(self):
        _, out = run_ev(ev_doc(False))
        t = "\n".join(out)
        self.assertIn("maximin (best worst case): B", t)
        self.assertIn("maximax (best best case): C", t)
        self.assertIn("minimax regret: B", t)
        self.assertIn("max regret {'A': 60.0, 'B': 40.0, 'C': 52.0}", t)

    def test_no_probabilities_no_ev(self):
        _, out = run_ev(ev_doc(False))
        t = "\n".join(out)
        self.assertIn("EV/EVPI: not computed", t)
        self.assertNotIn("EXPECTED VALUE", t)

    def test_prob_sum_error(self):
        d = ev_doc()
        d["scenarios"][0]["p"] = 0.4
        errs, _ = run_ev(d)
        self.assertTrue(any(e.startswith("E_PROB_SUM") for e in errs))

    def test_prob_partial_error(self):
        d = ev_doc()
        del d["scenarios"][2]["p"]
        errs, _ = run_ev(d)
        self.assertTrue(any(e.startswith("E_PROB_PARTIAL") for e in errs))

    def test_prob_out_of_range(self):
        d = ev_doc()
        d["scenarios"][0]["p"] = -0.1
        errs, _ = run_ev(d)
        self.assertTrue(any(e.startswith("E_PROB:") for e in errs))

    def test_missing_payoff_and_extra(self):
        d = ev_doc(False)
        del d["options"][0]["payoffs"]["b"]
        d["options"][1]["payoffs"]["zz"] = 1
        errs, _ = run_ev(d)
        self.assertTrue(any(e.startswith("E_PAYOFF:") for e in errs))
        self.assertTrue(any(e.startswith("E_PAYOFF_EXTRA") for e in errs))

    def test_bool_and_nan_payoffs_rejected(self):
        d = ev_doc(False)
        d["options"][0]["payoffs"]["w"] = True
        d["options"][1]["payoffs"]["w"] = float("nan")
        errs, _ = run_ev(d)
        self.assertEqual(len([e for e in errs if e.startswith("E_PAYOFF:")]), 2)

    def test_needs_two_options_and_scenarios(self):
        errs, _ = run_ev({"options": [{"id": "A", "payoffs": {}}], "scenarios": [{"id": "x"}, {"id": "y"}]})
        self.assertTrue(any(e.startswith("E_OPTIONS") for e in errs))
        errs, _ = run_ev({"options": [{"id": "A"}, {"id": "B"}], "scenarios": [{"id": "x"}]})
        self.assertTrue(any(e.startswith("E_SCENARIOS") for e in errs))

    def test_duplicates(self):
        d = ev_doc(False)
        d["options"].append({"id": "A", "payoffs": {"w": 0, "b": 0, "g": 0}})
        d["scenarios"].append({"id": "w"})
        errs, _ = run_ev(d)
        self.assertTrue(any(e.startswith("E_DUP_OPTION") for e in errs))
        self.assertTrue(any(e.startswith("E_DUP_SCENARIO") for e in errs))

    def test_sweep_crossover_exact(self):
        _, out = run_ev(ev_doc(), "g")
        t = "\n".join(out)
        self.assertIn("EV(B) = EV(C) at p(g) = 0.2214", t)

    def test_sweep_unknown_scenario(self):
        errs, _ = run_ev(ev_doc(), "nope")
        self.assertTrue(any(e.startswith("E_SWEEP") for e in errs))

    def test_sweep_no_swap_when_dominant(self):
        d = ev_doc()
        d["options"] = [d["options"][0], {"id": "Z", "payoffs": {"w": 1, "b": 1, "g": 11}}]
        _, out = run_ev(d, "g")
        self.assertIn("no pair of options swaps rank", "\n".join(out))

    def test_evpi_zero_when_dominant(self):
        d = ev_doc()
        d["options"] = [d["options"][0], {"id": "Z", "payoffs": {"w": 1, "b": 1, "g": 11}}]
        _, out = run_ev(d)
        self.assertIn("same units): 0", "\n".join(out))

    def test_tie_reports_both(self):
        d = {"scenarios": [{"id": "x"}, {"id": "y"}], "options": [
            {"id": "A", "payoffs": {"x": 1, "y": 2}}, {"id": "B", "payoffs": {"x": 2, "y": 1}}]}
        _, out = run_ev(d)
        self.assertIn("maximin (best worst case): A, B", "\n".join(out))

    def test_sweep_on_degenerate_single_other(self):
        d = {"scenarios": [{"id": "x", "p": 1.0}, {"id": "y", "p": 0.0}], "options": [
            {"id": "A", "payoffs": {"x": 1, "y": 0}}, {"id": "B", "payoffs": {"x": 0, "y": 5}}]}
        errs, out = run_ev(d, "y")
        self.assertEqual(errs, [])
        self.assertIn("EV(A) = EV(B) at p(y) = 0.1667", "\n".join(out))


class Register(unittest.TestCase):
    def codes(self, errs, pre="E_"):
        return [e.split(":")[0] for e in errs]

    def test_clean(self):
        errs, out = run_reg(reg_doc(), datetime.date(2026, 12, 7), 90)
        self.assertEqual(errs, [])
        t = "\n".join(out)
        self.assertIn("evidence items: 3  FACT=1  INFERENCE=1  ASSUMPTION=0  HYPOTHESIS=0  UNKNOWN=1  RECOMMENDATION=0", t)
        self.assertIn("options: 2  actions: 1  review triggers: 1", t)
        self.assertIn("O1=0/1, O2=1/1", t)
        self.assertIn("0 error(s), 0 warning(s)", t)

    def test_fact_without_source_is_error(self):
        d = reg_doc()
        del d["evidence"][0]["source"]
        errs, _ = run_reg(d)
        self.assertIn("E_FACT_NO_SOURCE", self.codes(errs))

    def test_bad_label(self):
        d = reg_doc()
        d["evidence"][1]["label"] = "OPINION"
        errs, out = run_reg(d)
        self.assertIn("E_LABEL", self.codes(errs))
        self.assertIn("evidence items: 3  FACT=1  INFERENCE=1  ASSUMPTION=0  HYPOTHESIS=0  UNKNOWN=0  RECOMMENDATION=0  INVALID_LABEL=1", "\n".join(out))

    def test_stale_warning(self):
        errs, out = run_reg(reg_doc(), datetime.date(2027, 6, 1), 90)
        self.assertEqual(errs, [])
        self.assertIn("W_STALE: E1", "\n".join(out))

    def test_future_date_error(self):
        errs, _ = run_reg(reg_doc(), datetime.date(2026, 10, 1), 90)
        self.assertIn("E_FUTURE_DATE", self.codes(errs))

    def test_bad_date_format(self):
        d = reg_doc()
        d["evidence"][0]["date"] = "01/11/2026"
        errs, _ = run_reg(d)
        self.assertIn("E_DATE", self.codes(errs))

    def test_weak_source_warning(self):
        d = reg_doc()
        d["evidence"][0]["reliability"] = "unknown"
        _, out = run_reg(d)
        self.assertIn("W_FACT_WEAK_SOURCE", "\n".join(out))

    def test_bad_reliability(self):
        d = reg_doc()
        d["evidence"][0]["reliability"] = "great"
        errs, _ = run_reg(d)
        self.assertIn("E_RELIABILITY", self.codes(errs))

    def test_no_counter_evidence_warns(self):
        d = reg_doc()
        d["evidence"][2]["against"] = []
        _, out = run_reg(d)
        t = "\n".join(out)
        self.assertIn("W_NO_COUNTER_EVIDENCE", t)

    def test_one_sided_warns(self):
        d = reg_doc()
        d["evidence"][0]["against"] = []
        d["evidence"][2]["against"] = []
        _, out = run_reg(d)
        t = "\n".join(out)
        self.assertIn("W_ONE_SIDED", t)

    def test_no_status_quo_warns(self):
        d = reg_doc()
        d["options"][0].pop("status_quo")
        _, out = run_reg(d)
        self.assertIn("W_NO_STATUS_QUO", "\n".join(out))

    def test_no_unknowns_warns(self):
        d = reg_doc()
        d["evidence"].pop(1)
        _, out = run_reg(d)
        self.assertIn("W_NO_UNKNOWNS", "\n".join(out))

    def test_recommended_unknown_option(self):
        d = reg_doc()
        d["recommended_option"] = "O9"
        errs, _ = run_reg(d)
        self.assertIn("E_RECOMMENDED_UNKNOWN", self.codes(errs))

    def test_unknown_option_reference(self):
        d = reg_doc()
        d["evidence"][0]["supports"] = ["O7"]
        errs, _ = run_reg(d)
        self.assertIn("E_UNKNOWN_OPTION", self.codes(errs))

    def test_inference_basis_checks(self):
        d = reg_doc()
        d["evidence"][2]["basis"] = ["E99"]
        errs, _ = run_reg(d)
        self.assertIn("E_BASIS", self.codes(errs))
        d = reg_doc()
        d["evidence"][2].pop("basis")
        _, out = run_reg(d)
        self.assertIn("W_INFERENCE_NO_BASIS", "\n".join(out))

    def test_duplicate_evidence_id(self):
        d = reg_doc()
        d["evidence"][1]["id"] = "E1"
        errs, _ = run_reg(d)
        self.assertIn("E_DUP_EVIDENCE", self.codes(errs))

    def test_empty_evidence(self):
        d = reg_doc()
        d["evidence"] = []
        errs, _ = run_reg(d)
        self.assertIn("E_NO_EVIDENCE", self.codes(errs))

    def test_action_without_owner_and_missing_dep_and_cycle(self):
        d = reg_doc()
        d["actions"] = [{"id": "S1", "deadline": "2026-12-20", "depends_on": ["S9"]},
                        {"id": "S2", "owner": "o", "deadline": "2026-12-21", "depends_on": ["S3"]},
                        {"id": "S3", "owner": "o", "deadline": "2026-12-22", "depends_on": ["S2"]}]
        errs, _ = run_reg(d)
        c = self.codes(errs)
        self.assertIn("E_ACTION_NO_OWNER", c)
        self.assertIn("E_ACTION_DEP_MISSING", c)
        self.assertIn("E_ACTION_CYCLE", c)

    def test_action_deadline_warning_and_bad_date(self):
        d = reg_doc()
        d["actions"][0].pop("deadline")
        _, out = run_reg(d)
        self.assertIn("W_ACTION_NO_DEADLINE", "\n".join(out))
        d["actions"][0]["deadline"] = "soon"
        errs, _ = run_reg(d)
        self.assertIn("E_DATE", self.codes(errs))

    def test_trigger_validation(self):
        d = reg_doc()
        d["review_triggers"] = [{"kind": "maybe", "condition": "c"}]
        errs, _ = run_reg(d)
        self.assertIn("E_TRIGGER", self.codes(errs))
        d["review_triggers"] = []
        _, out = run_reg(d)
        self.assertIn("W_NO_TRIGGERS", "\n".join(out))

    def test_counts_are_generated_for_all_labels(self):
        d = reg_doc()
        for i, l in enumerate(["HYPOTHESIS", "ASSUMPTION", "RECOMMENDATION", "ASSUMPTION"]):
            d["evidence"].append({"id": f"X{i}", "label": l, "text": "t"})
        _, out = run_reg(d)
        self.assertIn("evidence items: 7  FACT=1  INFERENCE=1  ASSUMPTION=2  HYPOTHESIS=1  UNKNOWN=1  RECOMMENDATION=1", "\n".join(out))


class CLI(unittest.TestCase):
    def run_cli(self, args):
        return subprocess.run([sys.executable, SCRIPT] + args, capture_output=True, text=True)

    def write(self, obj):
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump(obj, f)
        f.close()
        self.addCleanup(os.unlink, f.name)
        return f.name

    def test_usage(self):
        self.assertEqual(self.run_cli([]).returncode, 2)

    def test_missing_file(self):
        r = self.run_cli(["ev", "/nonexistent.json"])
        self.assertEqual(r.returncode, 1)
        self.assertIn("ERROR", r.stdout)

    def test_not_object(self):
        r = self.run_cli(["ev", self.write([1, 2])])
        self.assertEqual(r.returncode, 1)

    def test_ev_ok_and_error_exit_codes(self):
        self.assertEqual(self.run_cli(["ev", self.write(ev_doc())]).returncode, 0)
        d = ev_doc()
        d["scenarios"][0]["p"] = 0.9
        self.assertEqual(self.run_cli(["ev", self.write(d)]).returncode, 1)

    def test_register_cli(self):
        r = self.run_cli(["register", self.write(reg_doc()), "--today", "2026-12-07", "--max-age-days", "90"])
        self.assertEqual(r.returncode, 0)
        self.assertIn("SUMMARY: 0 error(s)", r.stdout)
        self.assertEqual(self.run_cli(["register", self.write(reg_doc()), "--today", "bad"]).returncode, 2)
        self.assertEqual(self.run_cli(["register", self.write(reg_doc()), "--max-age-days", "x"]).returncode, 2)

    def test_examples_match_recorded_output(self):
        ex = os.path.join(HERE, "..", "examples")
        r = self.run_cli(["ev", os.path.join(ex, "launch_ev.json"), "--sweep", "best"])
        self.assertEqual(r.stdout, read(os.path.join(ex, "launch_ev.out.txt")))
        r = self.run_cli(["register", os.path.join(ex, "launch_register.json"), "--today", "2026-12-07", "--max-age-days", "90"])
        self.assertEqual(r.stdout, read(os.path.join(ex, "launch_register.out.txt")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
