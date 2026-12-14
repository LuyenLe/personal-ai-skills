#!/usr/bin/env python3
"""Unit tests for scripts/ (rtm_check, testgen, api_scenarios, release_metrics). Expected values are derived
independently (by hand or brute force inside the test), not copied from the script's own output.
Run: python3 tests/test_scripts.py   (regenerates synthetic inputs first)"""
import csv, itertools, json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.join(HERE, "..")
S = os.path.join(ROOT, "scripts")
IN = os.path.join(HERE, "inputs")
subprocess.run([sys.executable, os.path.join(HERE, "make_inputs.py")], check=True)


def run(script, *args, code=0):
    p = subprocess.run([sys.executable, os.path.join(S, script), *args], capture_output=True, text=True)
    assert p.returncode == code, f"exit {p.returncode} != {code}: {p.stdout[-400:]} {p.stderr[-400:]}"
    return json.loads(p.stdout) if p.stdout.strip().startswith(("{", "[")) else p.stdout


def tmp(name, text, enc="utf-8"):
    d = tempfile.mkdtemp()
    p = os.path.join(d, name)
    with open(p, "w", encoding=enc, newline="") as f:
        f.write(text)
    return p


R, T, X, D = (os.path.join(IN, f) for f in ("reqs.csv", "tests.csv", "results.csv", "defects.csv"))


class Rtm(unittest.TestCase):
    def test_rtm_coverage(self):
        o = run("rtm_check.py", "coverage", "--reqs", R, "--tests", T, "--results", X)
        s = o["summary"]
        self.assertEqual(12, s["requirements"]); self.assertEqual(11, s["with_linked_test"]); self.assertEqual(["R12"], s["without_test"])
        self.assertEqual(91.7, s["link_coverage_pct"])
        self.assertEqual(["TC-020"], o["orphan_tests_without_req"])
        self.assertEqual([{"test_id": "TC-019", "unknown_req_id": "R99"}], o["tests_citing_unknown_req"])
        # hand count: R06 (TC-010,011 BLOCKED) and R10 (TC-016 NOT_RUN) are not executed; R12 has no test; 12-3 = 9 verified
        self.assertEqual(9, s["verified_all_linked_pass"]); self.assertEqual(2, s["not_executed_or_blocked_only"])
        self.assertEqual({"R03", "R07", "R08", "R10"}, set(s["requirements_with_only_one_test"]))
        st = {r["req_id"]: r["state"] for r in o["requirements"]}
        self.assertEqual("NO_TEST", st["R12"]); self.assertEqual("NOT_EXECUTED_OR_BLOCKED", st["R06"]); self.assertEqual("VERIFIED", st["R01"])

    def test_rtm_failing_test_state(self):
        x = tmp("r.csv", "test_id,status\nTC-001,PASS\nTC-002,FAIL\n")
        o = run("rtm_check.py", "coverage", "--reqs", R, "--tests", T, "--results", x)
        st = {r["req_id"]: r["state"] for r in o["requirements"]}
        self.assertEqual("HAS_FAIL", st["R01"])
        self.assertIn("TC-003", o["tests_without_result_row_treated_as_NOT_RUN"])

    def test_rtm_csv_robustness_bom_semicolon_blank_id_dupes(self):
        r = tmp("r.csv", "﻿req_id;title;priority\nA1;x;high\n;no id;low\nA1;dup;low\nA2;y;low\n")
        t = tmp("t.csv", "test_id;req_ids\nT1;A1,A2\n")
        o = run("rtm_check.py", "coverage", "--reqs", r, "--tests", t)
        self.assertEqual(2, o["summary"]["requirements"])  # distinct IDs A1, A2 (duplicate A1 row reported, blank id rejected)
        self.assertTrue(any("duplicate requirement IDs" in w for w in o["data_quality_warnings"]))
        self.assertEqual([{"line": 3, "reason": "empty req_id"}], o["input"]["rejected_rows"])
        self.assertEqual([{"id": "A1", "lines": [2, 4]}], o["input"]["duplicate_req_ids"])

    def test_rtm_missing_column_exit2(self):
        r = tmp("r.csv", "id_x,title\n1,a\n")
        o = run("rtm_check.py", "coverage", "--reqs", r, "--tests", T, code=2)
        self.assertIn("missing required column", o["error"])

    def test_rtm_bad_status_reported(self):
        x = tmp("r.csv", "test_id,status\nTC-001,PASSED?\n")
        o = run("rtm_check.py", "coverage", "--reqs", R, "--tests", T, "--results", x)
        self.assertEqual("TC-001", o["input"]["rejected_rows"][0]["test_id"])

    def test_rtm_impact(self):
        o = run("rtm_check.py", "impact", "--reqs", R, "--tests", T, "--changed", "R01,ZZ")
        self.assertEqual({"R01", "R04", "R05", "R06", "R09", "R10"}, set(o["impacted_requirements"]))  # dependents via depends_on
        self.assertEqual(["ZZ"], o["unknown_changed_ids"])
        # tests linked to any impacted req (hand-derived from tests.csv)
        self.assertEqual({"TC-001", "TC-002", "TC-003", "TC-018", "TC-007", "TC-008", "TC-009", "TC-010", "TC-011", "TC-014", "TC-015", "TC-016"}, set(o["tests_to_rerun_or_review"]))
        self.assertTrue(o["tests_to_rerun_or_review"]["TC-001"]["direct"]); self.assertFalse(o["tests_to_rerun_or_review"]["TC-008"]["direct"])

    def test_rtm_impact_parent_child_and_depth(self):
        o = run("rtm_check.py", "impact", "--reqs", R, "--tests", T, "--changed", "R02")
        self.assertEqual({"R02", "R11"}, set(o["impacted_requirements"]))
        r = tmp("r.csv", "req_id,depends_on\nA,\nB,A\nC,B\n")
        t = tmp("t.csv", "test_id,req_ids\nT1,C\n")
        o = run("rtm_check.py", "impact", "--reqs", r, "--tests", t, "--changed", "A")
        self.assertEqual(2, o["impacted_requirements"]["C"]["depth"]); self.assertEqual("indirect", o["impacted_requirements"]["C"]["kind"])

    def test_rtm_diff(self):
        old = tmp("o.csv", "req_id,title,version\nR1,a,1\nR2,b,1\nR3,c,1\n")
        new = tmp("n.csv", "req_id,title,version\nR1,a,1\nR2,b changed,2\nR4,d,1\n")
        t = tmp("t.csv", "test_id,req_ids\nT1,R1\nT2,R2\nT3,R3\n")
        o = run("rtm_check.py", "diff", "--old", old, "--new", new, "--tests", t)
        self.assertEqual(["R4"], o["added"]); self.assertEqual(["R3"], o["removed"]); self.assertEqual(["R2"], list(o["changed"]))
        self.assertEqual({"T2": ["R2"], "T3": ["R3"]}, o["suspect_tests"]); self.assertEqual(["T3"], o["tests_for_removed_reqs_now_orphaned"])


class Bva(unittest.TestCase):
    def vals(self, *a, code=0):
        o = run("testgen.py", "bva", *a, code=code)
        return [(p["value"], p["class"]) for p in o["points"]] if code == 0 else o

    def test_bva_two_point(self):
        self.assertEqual([("17", "invalid"), ("18", "valid"), ("65", "valid"), ("66", "invalid")], self.vals("--min", "18", "--max", "65"))

    def test_bva_three_point(self):
        self.assertEqual(["17", "18", "19", "64", "65", "66"], [v for v, _ in self.vals("--min", "18", "--max", "65", "--three-point")])

    def test_bva_decimal_step_no_float_error(self):
        self.assertEqual(["-0.01", "0.00", "100.00", "100.01"], [v for v, _ in self.vals("--min", "0.00", "--max", "100.00", "--step", "0.01")])

    def test_bva_single_point_range_dedupes(self):
        v = self.vals("--min", "5", "--max", "5", "--three-point")
        self.assertEqual(["4", "5", "6"], [x for x, _ in v])
        self.assertEqual("valid", dict(v)["5"])

    def test_bva_open_ended_and_contradiction(self):
        self.assertEqual([("0", "invalid"), ("1", "valid")], self.vals("--min", "1"))
        self.assertIn("contradictory", self.vals("--min", "10", "--max", "5", code=2)["error"])
        self.assertIn("step", self.vals("--min", "1", "--max", "5", "--step", "0", code=2)["error"])


def all_pairs(params):
    names = list(params)
    return {(a, va, b, vb) for a, b in itertools.combinations(names, 2) for va in params[a] for vb in params[b]}


def got_pairs(tests, names):
    return {(a, t[a], b, t[b]) for t in tests for a, b in itertools.combinations(names, 2)}


class Pairwise(unittest.TestCase):
    def test_pairwise_full_coverage_independent_check(self):
        params = {"OS": ["Win", "Mac", "Linux"], "Browser": ["Chrome", "Firefox", "Safari"], "Lang": ["en", "vi"], "Plan": ["free", "pro", "team"]}
        spec = ";".join(f"{k}={','.join(v)}" for k, v in params.items())
        o = run("testgen.py", "pairwise", "--params", spec)
        self.assertTrue(all_pairs(params) <= got_pairs(o["tests"], list(params)))
        self.assertLess(o["generated_tests"], 54); self.assertGreaterEqual(o["generated_tests"], 9)  # >= largest pair space 3x3
        self.assertEqual(54, o["exhaustive_combinations"]); self.assertTrue(o["verified_all_feasible_pairs_covered"])

    def test_pairwise_exclusion_respected(self):
        params = {"OS": ["Win", "Mac"], "Browser": ["Chrome", "Safari", "IE"], "Lang": ["en", "vi"]}
        spec = ";".join(f"{k}={','.join(v)}" for k, v in params.items())
        o = run("testgen.py", "pairwise", "--params", spec, "--exclude", "OS=Mac&Browser=IE", "--exclude", "OS=Win&Browser=Safari")
        for t in o["tests"]:
            self.assertFalse(t["OS"] == "Mac" and t["Browser"] == "IE"); self.assertFalse(t["OS"] == "Win" and t["Browser"] == "Safari")
        self.assertEqual(2, o["infeasible_pairs_due_to_exclusions"])
        feas = {p for p in all_pairs(params) if not (p[:2] == ("OS", "Mac") and p[2:] == ("Browser", "IE")) and not (p[:2] == ("OS", "Win") and p[2:] == ("Browser", "Safari"))}
        self.assertTrue(feas <= got_pairs(o["tests"], list(params)))

    def test_pairwise_large_sampling_mode_still_covers(self):
        params = {f"P{i}": ["a", "b", "c"] for i in range(11)}  # 177147 combos > exhaustive cap
        spec = ";".join(f"{k}={','.join(v)}" for k, v in params.items())
        o = run("testgen.py", "pairwise", "--params", spec)
        self.assertIn("sampling", o["mode"]); self.assertTrue(all_pairs(params) <= got_pairs(o["tests"], list(params)))
        self.assertLess(o["generated_tests"], 60)

    def test_pairwise_input_errors(self):
        self.assertIn("at least 2", run("testgen.py", "pairwise", "--params", "A=1,2", code=2)["error"])
        self.assertIn("unknown", run("testgen.py", "pairwise", "--params", "A=1,2;B=x,y", "--exclude", "A=9", code=2)["error"])
        self.assertIn("duplicate values", run("testgen.py", "pairwise", "--params", "A=1,1;B=x", code=2)["error"])


class DecisionAndState(unittest.TestCase):
    def test_dt_uncovered_and_conflict_counts_match_bruteforce(self):
        o = run("testgen.py", "decision-table", "--conditions", "Member,Over100,Coupon", "--rule", "T,T,*=free", "--rule", "T,F,F=std", "--rule", "*,*,T=disc")
        rules = [("TT*", "free"), ("TFF", "std"), ("**T", "disc")]
        cov = unc = con = 0
        for c in itertools.product("TF", repeat=3):
            acts = {a for p, a in rules if all(x in ("*", y) for x, y in zip(p, c))}
            if not acts: unc += 1
            elif len(acts) > 1: con += 1
            else: cov += 1
        self.assertEqual({"covered": cov, "uncovered": unc, "conflict": con}, o["summary"]); self.assertEqual((5, 2, 1), (cov, unc, con))

    def test_dt_complete_consistent_table_and_dash_syntax(self):
        o = run("testgen.py", "decision-table", "--conditions", "A,B", "--rule", "T,T=x", "--rule", "T,F=y", "--rule", "F,*=z")
        self.assertEqual({"covered": 4, "uncovered": 0, "conflict": 0}, o["summary"])
        o = run("testgen.py", "decision-table", "--conditions", "A,B", "--rule=-,-=any")
        self.assertEqual(4, o["summary"]["covered"])

    def test_dt_bad_rule_exit2(self):
        run("testgen.py", "decision-table", "--conditions", "A,B", "--rule", "T=x", code=2)

    def test_state_transitions_model_checks(self):
        args = ["state-transitions", "--states", "New,Paid,Shipped,Cancelled,Lost", "--initial", "New", "--terminal", "Shipped,Cancelled",
                "--transition", "New->Paid:pay", "--transition", "New->Cancelled:cancel", "--transition", "Paid->Shipped:ship",
                "--transition", "Paid->Cancelled:cancel", "--transition", "Shipped->Paid:undo"]
        o = run("testgen.py", *args)
        self.assertEqual(["Lost"], o["unreachable_states"]); self.assertEqual(["Lost"], o["dead_end_states_not_declared_terminal"])
        self.assertEqual(["Shipped"], o["terminal_states_with_outgoing"])
        # each declared transition appears in at least one generated path
        steps = {s for t in o["valid_path_tests"] for s in t["steps"]}
        for tr in ("New --pay--> Paid", "New --cancel--> Cancelled", "Paid --ship--> Shipped", "Paid --cancel--> Cancelled", "Shipped --undo--> Paid"):
            self.assertIn(tr, steps)
        # invalid event-in-state pairs = states x events - defined (events: pay, cancel, ship, undo)
        self.assertEqual(15, len(o["invalid_event_in_state_tests"]))  # 5x4 pairs = 20; defined pairs = 5

    def test_state_nondeterminism_flagged(self):
        o = run("testgen.py", "state-transitions", "--states", "A,B,C", "--initial", "A", "--transition", "A->B:go", "--transition", "A->C:go")
        self.assertEqual([{"state": "A", "event": "go", "targets": ["B", "C"]}], o["nondeterministic_transitions"])


class Api(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.o = run("api_scenarios.py", os.path.join(IN, "orders_api.json"))
        cls.sc = cls.o["scenarios"]

    def find(self, op, cat=None, text=None):
        return [s for s in self.sc if s["operation"] == op and (cat is None or s["category"] == cat) and (text is None or text in s["scenario"])]

    def test_api_boundaries_from_schema(self):
        b = [s["input"]["body"]["quantity"] for s in self.find("POST /orders", "boundary") if "quantity" in s["scenario"]]
        self.assertEqual({0, 1, 50, 51}, set(b))

    def test_api_length_boundaries_and_enum(self):
        lens = {len(s["input"]["body"]["note"]) for s in self.find("POST /orders", "boundary") if "'note'" in s["scenario"]}
        self.assertEqual({200, 201}, lens)
        self.assertTrue(self.find("POST /orders", "validation-enum"))

    def test_api_expected_codes_not_invented(self):
        bad = self.find("POST /orders", "boundary", "maxLength+1")[0]
        self.assertEqual("400", bad["expected"]); self.assertEqual("SPEC", bad["expected_basis"])  # spec documents only 400
        g = self.find("GET /orders", "boundary", "just outside max")[0]
        self.assertEqual("CONFIRM", g["expected_basis"]); self.assertIn("CONFIRM", g["expected"])  # GET documents no 4xx validation code
        for s in self.sc:
            self.assertIn(s["expected_basis"], ("SPEC", "CONFIRM"))

    def test_api_auth_public_vs_secured(self):
        self.assertFalse([s for s in self.find("GET /health") if s["category"] in ("authn", "authz") and "No credentials" in s["scenario"] and s["expected"] == "401"])
        self.assertTrue(self.find("GET /health", "authn", "documented as public"))
        self.assertTrue(self.find("POST /orders", "authn", "No credentials"))
        self.assertEqual("401", self.find("POST /orders", "authn", "No credentials")[0]["expected"])

    def test_api_no_invented_rate_limit(self):
        self.assertFalse([s for s in self.sc if s["category"] == "rate-limit"])
        self.assertTrue([g for g in self.o["gaps"] if "rate limit not documented" in g["gap"]])

    def test_api_idempotency_pagination_sort_filter(self):
        self.assertTrue(self.find("DELETE /orders/{id}", "idempotency"))
        self.assertTrue([g for g in self.o["gaps"] if g["operation"] == "POST /orders" and "idempotency" in g["gap"]])
        for cat in ("pagination", "sorting", "filtering"):
            self.assertTrue(self.find("GET /orders", cat), cat)

    def test_api_additional_properties_false_and_path_param(self):
        self.assertTrue(self.find("POST /orders", "validation", "Unknown extra property"))
        self.assertTrue(self.find("DELETE /orders/{id}", "validation-format"))
        self.assertTrue(self.find("DELETE /orders/{id}", "not-found"))

    def test_api_both_400_and_422_documented_is_confirm(self):
        spec = {"openapi": "3.0.0", "paths": {"/x": {"post": {"requestBody": {"required": True, "content": {"application/json": {"schema": {"type": "object", "required": ["a"], "properties": {"a": {"type": "integer", "minimum": 1}}}}}},
                "responses": {"201": {"description": "ok"}, "400": {"description": "b"}, "422": {"description": "u"}}}}}}
        p = tmp("s.json", json.dumps(spec))
        o = run("api_scenarios.py", p)
        r = [s for s in o["scenarios"] if s["category"] == "validation-required"][0]
        self.assertEqual("CONFIRM", r["expected_basis"]); self.assertIn("400 or 422", r["expected"])

    def test_api_not_openapi_and_markdown_format(self):
        p = tmp("n.json", '{"foo": 1}')
        self.assertIn("not an OpenAPI", subprocess.run([sys.executable, os.path.join(S, "api_scenarios.py"), p], capture_output=True, text=True).stderr + subprocess.run([sys.executable, os.path.join(S, "api_scenarios.py"), p], capture_output=True, text=True).stdout)
        md = run("api_scenarios.py", os.path.join(IN, "orders_api.json"), "--format", "md")
        self.assertTrue(md.startswith("| ID |"))

    def test_api_ref_cycle_guard(self):
        spec = {"openapi": "3.0.0", "paths": {"/n": {"post": {"requestBody": {"content": {"application/json": {"schema": {"$ref": "#/components/schemas/N"}}}}, "responses": {"200": {"description": "ok"}}}}},
                "components": {"schemas": {"N": {"type": "object", "required": ["child"], "properties": {"child": {"$ref": "#/components/schemas/N"}}}}}}
        run("api_scenarios.py", tmp("c.json", json.dumps(spec)))  # must terminate without crashing


class Release(unittest.TestCase):
    def summary(self, *extra, code=0):
        return run("release_metrics.py", "summary", "--results", X, *extra, code=code)

    def test_rel_execution_counts_and_pass_rate_caveat(self):
        o = self.summary()
        self.assertEqual({"PASS": 17, "FAIL": 0, "BLOCKED": 2, "NOT_RUN": 1, "SKIPPED": 0}, o["execution"]["counts"]); self.assertEqual(20, o["execution"]["tests_counted"])
        self.assertEqual(100.0, o["execution"]["pass_rate_of_executed_pct"]); self.assertEqual(85.0, o["execution"]["executed_pct_of_total"])
        self.assertTrue(any("blocked" in f for f in o["flags"])); self.assertTrue(any("not run" in f for f in o["flags"]))

    def test_rel_defect_metrics_hand_computed(self):
        o = self.summary("--defects", D)["defects"]
        self.assertEqual(8, o["valid_defects_excluding_rejected_duplicate"])  # 9 rows minus 1 Rejected
        self.assertEqual({"open": 1, "fixed_awaiting_retest": 0, "deferred_or_waived": 0, "unknown_status": 0}, o["not_closed_by_severity"]["Critical"])
        self.assertEqual({"open": 0, "fixed_awaiting_retest": 1, "deferred_or_waived": 1, "unknown_status": 0}, o["not_closed_by_severity"]["High"])
        self.assertEqual(25.0, o["leakage"]["pct"])  # 2 production / (2 + 6 pre-release); rejected row excluded
        self.assertEqual({"reopened": 2, "ever_fixed_or_closed": 6, "rate_pct": 33.3}, {k: o["reopen"][k] for k in ("reopened", "ever_fixed_or_closed", "rate_pct")})
        self.assertIsNone(o["defect_density"]["value"]); self.assertIn("UNKNOWN", o["defect_density"]["basis"])

    def test_rel_density_with_size(self):
        d = self.summary("--defects", D, "--size", "12", "--size-unit", "KLOC")["defects"]["defect_density"]
        self.assertEqual(0.667, d["value"]); self.assertIn("KLOC", d["unit"])

    def test_rel_requirements_and_risk_exposure(self):
        o = self.summary("--defects", D, "--reqs", R, "--tests", T)
        # tests alone verify 9/12; two more requirements carry an open/unverified High defect via defects.req_id (R02 fixed-awaiting-retest, R05 deferred) => 7/12
        self.assertEqual(58.3, o["requirements"]["verified_pct"]); self.assertEqual(["R02", "R05", "R06", "R10"], o["requirements"]["unverified_high_priority"])
        states = {r["req_id"]: r["state"] for r in o["requirements"]["not_verified"]}
        self.assertEqual("VERIFIED_WITH_OPEN_DEFECT", states["R02"]); self.assertEqual("NOT_VERIFIED", states["R06"])
        # exposure = sum impact*likelihood: hand total 106; unverified = R02 15 + R05 8 + R06 15 + R10 10 + R12 1 = 49
        self.assertEqual(106, o["risk_exposure"]["total_score"]); self.assertEqual(49, o["risk_exposure"]["unverified_score"])

    def test_rel_no_criteria_means_no_verdict(self):
        o = self.summary("--defects", D)
        self.assertEqual("NO_CRITERIA_DECLARED", o["criteria_evaluation"]["status"])

    def test_rel_declared_criteria_evaluated(self):
        c = tmp("c.json", json.dumps({"max_open_critical": 0, "min_executed_pct": 80, "min_pass_rate_of_executed_pct": 95, "all_high_priority_reqs_verified": True, "max_leakage_pct": 30, "bogus": 1}))
        o = self.summary("--defects", D, "--reqs", R, "--tests", T, "--criteria", c)["criteria_evaluation"]
        met = {e["criterion"]: e["met"] for e in o["results"]}
        self.assertEqual({"max_open_critical": False, "min_executed_pct": True, "min_pass_rate_of_executed_pct": True, "all_high_priority_reqs_verified": False, "max_leakage_pct": True}, {k: v for k, v in met.items() if k != "bogus"})
        self.assertIn("UNRECOGNISED", met["bogus"]); self.assertFalse(o["all_met"])
        self.assertEqual({"max_open_critical", "all_high_priority_reqs_verified", "bogus"}, set(o["unmet_or_unknown"]))

    def test_rel_missing_input_is_unknown_not_true(self):
        c = tmp("c.json", json.dumps({"max_open_critical": 0}))
        o = self.summary("--criteria", c)["criteria_evaluation"]  # no defects file supplied
        self.assertIn("UNKNOWN", o["results"][0]["met"]); self.assertFalse(o["all_met"])

    def test_rel_dirty_defects_unmapped_and_unknown_status(self):
        d = tmp("d.csv", "defect_id,severity,status,found_in\nA,Blocker,Open,test\nB,weird,Open,test\nC,High,Pending Magic,production\nC,Low,Closed,test\n")
        o = self.summary("--defects", d)["defects"]
        self.assertEqual([{"defect_id": "B", "severity": "weird"}], o["unmapped_severity"])
        self.assertEqual([{"defect_id": "C", "status": "Pending Magic"}], o["unknown_status_treated_as_not_closed"])
        self.assertEqual([{"id": "C", "lines": [4, 5]}], o["input"]["duplicate_defect_ids"])
        self.assertEqual(1, o["not_closed_by_severity"]["High"]["unknown_status"]); self.assertEqual(1, o["not_closed_by_severity"]["Critical"]["open"])

    def test_rel_bad_results_status_and_args(self):
        x = tmp("x.csv", "test_id,status\nT1,PASS\nT2,GREEN\nT1,FAIL\n")
        o = run("release_metrics.py", "summary", "--results", x)
        self.assertEqual("T2", o["execution"]["input"]["rejected_rows"][0]["test_id"]); self.assertEqual(["T1"], o["execution"]["input"]["duplicate_test_ids"])
        self.assertEqual(1, o["execution"]["counts"]["FAIL"])  # last row wins, duplicate is reported
        run("release_metrics.py", "summary", "--results", X, "--reqs", R, code=2)


class Round2(unittest.TestCase):
    """Regression tests for the independent review findings R-01..R-03, R-13..R-16 (hostile / vocabulary-drift inputs)."""

    def rel(self, results, *extra, code=0, defects=None, reqs=None, tests=None, crit=None):
        a = ["summary", "--results", tmp("x.csv", results)]
        if defects: a += ["--defects", tmp("d.csv", defects)]
        if reqs: a += ["--reqs", tmp("q.csv", reqs), "--tests", tmp("t.csv", tests)]
        if crit is not None: a += ["--criteria", tmp("c.json", json.dumps(crit) if not isinstance(crit, str) else crit)]
        return run("release_metrics.py", *a, *extra, code=code)

    def met(self, o):
        return {e["criterion"]: e["met"] for e in o["criteria_evaluation"]["results"]}

    def test_r01_unknown_priority_vocabulary_is_unknown_not_met(self):
        o = self.rel("test_id,status\nT1,FAIL\nT2,NOT_RUN\n", reqs="req_id,priority\nR1,P1\nR2,Must\n", tests="test_id,req_ids\nT1,R1\nT2,R2\n", crit={"all_high_priority_reqs_verified": True})
        self.assertIn("UNKNOWN", self.met(o)["all_high_priority_reqs_verified"]); self.assertTrue(any("no requirement matched" in f for f in o["flags"]))
        o = self.rel("test_id,status\nT1,FAIL\nT2,NOT_RUN\n", reqs="req_id,priority\nR1,P1\nR2,Must\n", tests="test_id,req_ids\nT1,R1\nT2,R2\n", crit={"all_high_priority_reqs_verified": True, "high_priority_values": ["P1", "Must"]})
        self.assertIs(False, self.met(o)["all_high_priority_reqs_verified"])  # explicit vocabulary => evaluated, and it fails

    def test_r01_severity_vocabularies(self):
        d = "defect_id,severity,status\nA,1 - Critical,Open\nB,Showstopper,Open\nC,P1,Open\nD,Sev2,Open\n"
        o = self.rel("test_id,status\nT1,PASS\n", defects=d, crit={"max_open_critical": 0})
        self.assertEqual(2, sum(o["defects"]["not_closed_by_severity"]["Critical"].values()))  # "1 - Critical" and Showstopper
        self.assertEqual([{"defect_id": "C", "severity": "P1"}], o["defects"]["unmapped_severity"])
        self.assertIn("UNKNOWN", self.met(o)["max_open_critical"])  # never a silent true/false while a severity is unmapped
        sm = tmp("m.json", json.dumps({"P1": "Critical"}))
        o = self.rel("test_id,status\nT1,PASS\n", "--severity-map", sm, defects=d, crit={"max_open_critical": 0})
        self.assertIs(False, self.met(o)["max_open_critical"]); self.assertEqual([], o["defects"]["unmapped_severity"])

    def test_r02_status_synonyms_and_unrecognised(self):
        o = self.rel("test_id,status\nT1,Passed\nT2,Failed\nT3,Untested\nT4,Not Run\nT5,Skipped\n")
        self.assertEqual({"PASS": 1, "FAIL": 1, "BLOCKED": 0, "NOT_RUN": 2, "SKIPPED": 1}, o["execution"]["counts"])
        o = self.rel("test_id,status\nT1,PASS\nT2,Banana\n", crit={"min_pass_rate_of_executed_pct": 90})
        self.assertIsNone(o["execution"]["pass_rate_of_executed_pct"]); self.assertIn("UNKNOWN", self.met(o)["min_pass_rate_of_executed_pct"])
        self.assertTrue(any("unrecognised status" in f for f in o["flags"]))

    def test_r03_tests_without_result_rows_count_as_not_run(self):
        o = self.rel("test_id,status\nT1,PASS\n", reqs="req_id,priority\nR1,high\n", tests="test_id,req_ids\nT1,R1\nT2,R1\nT3,R1\nT4,R1\n", crit={"min_executed_pct": 100})
        self.assertEqual(4, o["execution"]["tests_counted"]); self.assertEqual(25.0, o["execution"]["executed_pct_of_total"])
        self.assertEqual(["T2", "T3", "T4"], o["execution"]["tests_without_result_row_counted_NOT_RUN"]); self.assertIs(False, self.met(o)["min_executed_pct"])

    def test_r13_unrecognised_found_in_makes_leakage_unreliable(self):
        d = "defect_id,severity,status,found_in\nA,High,Closed,PRD\nB,High,Closed,test\n"
        o = self.rel("test_id,status\nT1,PASS\n", defects=d, crit={"max_leakage_pct": 10})
        self.assertFalse(o["defects"]["leakage"]["reliable"]); self.assertIn("UNKNOWN", self.met(o)["max_leakage_pct"])

    def test_r14_open_critical_defect_blocks_requirement_verification(self):
        d = "defect_id,severity,status,req_id\nD1,Critical,Open,R1\n"
        o = self.rel("test_id,status\nT1,PASS\n", defects=d, reqs="req_id,priority\nR1,high\nR2,low\n", tests="test_id,req_ids\nT1,R1\nT2,R2\n")
        self.assertEqual(["R1"], o["requirements"]["unverified_high_priority"]); self.assertEqual("VERIFIED_WITH_OPEN_DEFECT", o["requirements"]["not_verified"][0]["state"])

    def test_r15_bad_arguments_exit_2_not_traceback(self):
        x = tmp("x.csv", "test_id,status\nT1,PASS\n")
        for crit in ('{"max_open_critical": "0"}', '{"max_open_critical": null}', "{not json"):
            p = subprocess.run([sys.executable, os.path.join(S, "release_metrics.py"), "summary", "--results", x, "--criteria", tmp("c.json", crit)], capture_output=True, text=True)
            self.assertEqual(2, p.returncode, crit); self.assertNotIn("Traceback", p.stderr)
        for size in ("nan", "-5", "inf"):
            p = subprocess.run([sys.executable, os.path.join(S, "release_metrics.py"), "summary", "--results", x, "--size", size], capture_output=True, text=True)
            self.assertEqual(2, p.returncode, size)

    def test_g2_design_progress(self):
        o = self.rel("test_id,status\nT1,PASS\n", "--planned-tests", "10", reqs="req_id\nR1\n", tests="test_id,req_ids\nT1,R1\nT2,R1\n")
        self.assertEqual({"designed": 2, "planned": 10, "pct": 20.0}, {k: o["test_design_progress"][k] for k in ("designed", "planned", "pct")})

    def test_r16_rtm_links_not_lost(self):
        r = tmp("r.csv", "req_id,priority\nR1,high\nR2,high\nR3,low\n")
        t = tmp("t.csv", "test_id,req_ids\nT1,R1\nT1,R2\nT2,r3\nT3,R1,R2\n")  # T1 split over two rows; T2 wrong case; T3 unquoted multi-value cell
        o = run("rtm_check.py", "coverage", "--reqs", r, "--tests", t)
        self.assertEqual(["R3"], o["summary"]["without_test"])  # T2 cites 'r3' (wrong case): not silently matched
        self.assertIn("R2", [x["req_id"] for x in o["requirements"] if x["tests"]])  # T1's second row was merged, not overwritten
        self.assertEqual("R3", o["tests_citing_unknown_req"][0]["did_you_mean"])
        self.assertTrue(any("more fields than header" in x["reason"] for x in o["input"]["rejected_rows"]))
        self.assertTrue(any("duplicate test IDs" in w for w in o["data_quality_warnings"]))

    def test_r16_partial_pass_counted_and_synonyms(self):
        x = tmp("x.csv", "test_id,status\nTC-001,Passed\nTC-002,Failed\nTC-003,PASS\n")
        o = run("rtm_check.py", "coverage", "--reqs", R, "--tests", T, "--results", x)
        s = o["summary"]
        self.assertEqual(s["with_linked_test"], s["verified_all_linked_pass"] + s["with_failing_test"] + s["not_executed_or_blocked_only"] + s["partial_pass_some_linked_not_passed"])


class ApiRound2(unittest.TestCase):
    """Regression tests for review findings R-05, R-19, R-20, R-21."""

    def gen(self, spec, *extra, code=0):
        return run("api_scenarios.py", tmp("s.json", json.dumps(spec)), *extra, code=code)

    def body_spec(self, schema, extra_resp=None, path="/x"):
        resp = {"201": {"description": "ok"}, "400": {"description": "b"}}
        resp.update(extra_resp or {})
        return {"openapi": "3.1.0", "paths": {path: {"post": {"requestBody": {"required": True, "content": {"application/json": {"schema": schema}}}, "responses": resp}}}}

    def test_r05_openapi_31_type_arrays_oneof_empty_enum_exclusive_numeric(self):
        o = self.gen(self.body_spec({"type": "object", "required": ["n"], "properties": {
            "n": {"type": "integer", "exclusiveMinimum": 0, "maximum": 5}, "s": {"type": ["string", "null"], "maxLength": 3}, "e": {"type": "string", "enum": []}}}))
        vals = {s_["input"]["body"]["n"] for s_ in o["scenarios"] if s_["category"] == "boundary" and "'n'" in s_["scenario"]}
        self.assertEqual({1, 0, 5, 6}, vals)  # exclusive 0 => first valid 1, outside 0; inclusive max 5 / 6
        self.assertTrue([s_ for s_ in o["scenarios"] if "'s'" in s_["scenario"] and "null" not in s_["scenario"].lower().split("=")[0]])
        self.assertFalse([s_ for s_ in o["scenarios"] if "'s'" in s_["scenario"] and s_["category"] == "validation-null"])  # nullable via type array
        o = self.gen(self.body_spec({"oneOf": [{"type": "object", "properties": {"a": {"type": "string", "maxLength": 2}}, "required": ["a"]}, {"type": "object", "properties": {"b": {"type": "integer"}}}]}))
        self.assertTrue([s_ for s_ in o["scenarios"] if "'a'" in s_["scenario"]])  # first branch analysed, no crash

    def test_r05_internal_error_isolated_to_one_operation(self):
        spec = self.body_spec({"type": "object", "properties": {"a": {"type": "string"}}})
        spec["paths"]["/ok"] = {"get": {"responses": {"200": {"description": "ok"}}}}
        spec["paths"]["/bad"] = {"post": {"requestBody": {"content": {"application/json": {"schema": {"type": "object", "properties": ["not", "a", "mapping"]}}}}, "responses": {"200": {"description": "ok"}}}}
        o = self.gen(spec)
        self.assertTrue([s_ for s_ in o["scenarios"] if s_["operation"] == "GET /ok"])
        self.assertTrue([g_ for g_ in o["gaps"] if g_["operation"] == "POST /bad" and "could not analyse" in g_["gap"]])

    def test_r19_ref_response_range_keys_header_params_documented_errors(self):
        spec = {"openapi": "3.0.0", "components": {"responses": {"Created": {"description": "c", "content": {"application/json": {"schema": {"type": "object"}}}, "headers": {"Location": {"schema": {"type": "string"}}}}}},
                "security": [{"k": []}],
                "paths": {"/r": {"post": {"parameters": [{"name": "X-Tenant", "in": "header", "required": True, "schema": {"type": "string"}}],
                                          "requestBody": {"content": {"application/json": {"schema": {"type": "object", "properties": {"a": {"type": "string"}}}}}},
                                          "responses": {"201": {"$ref": "#/components/responses/Created"}, "4XX": {"description": "client"}, "409": {"description": "conflict"}, "503": {"description": "down"}}}}}}
        o = self.gen(spec)
        cats = {s_["category"] for s_ in o["scenarios"]}
        self.assertIn("contract", cats)  # $ref response dereferenced
        no_cred = [s_ for s_ in o["scenarios"] if s_["scenario"] == "No credentials"][0]
        self.assertIn("NOT documented", no_cred["expected"])  # superseded by N-06: a 4XX range does NOT document 401 (basis CONFIRM)
        self.assertTrue([s_ for s_ in o["scenarios"] if s_["category"] == "headers" and "X-Tenant" in s_["scenario"]])
        self.assertTrue([s_ for s_ in o["scenarios"] if s_["category"] == "error-response" and "409" in s_["scenario"]])
        self.assertTrue([s_ for s_ in o["scenarios"] if s_["category"] == "headers" and "'Location'" in s_["scenario"]])
        self.assertTrue([s_ for s_ in o["scenarios"] if s_["category"] == "method"])

    def test_r19_swagger2_rejected_cleanly(self):
        o = run("api_scenarios.py", tmp("s.json", json.dumps({"swagger": "2.0", "paths": {"/x": {}}})), code=2)
        self.assertIn("2.0", o["error"])

    def test_r20_format_is_confirm_md_has_input_and_escapes_pipes_prefix_filter(self):
        spec = self.body_spec({"type": "object", "properties": {"mail": {"type": "string", "format": "email"}, "k": {"type": "string", "enum": ["x|y"]}}})
        o = self.gen(spec)
        f = [s_ for s_ in o["scenarios"] if s_["category"] == "validation-format"][0]
        self.assertEqual("CONFIRM", f["expected_basis"])
        md = run("api_scenarios.py", tmp("s.json", json.dumps(spec)), "--format", "md")
        self.assertIn("| Input |", md); self.assertIn("x\\|y", md)
        spec["paths"]["/reorders"] = {"get": {"responses": {"200": {"description": "ok"}}}}
        o = self.gen(spec, "--path-filter", "/x")
        self.assertFalse([s_ for s_ in o["scenarios"] if "reorders" in s_["operation"]])

    def test_r21_huge_limits_do_not_exhaust_memory(self):
        o = self.gen(self.body_spec({"type": "object", "properties": {"blob": {"type": "string", "maxLength": 2000000000}, "l": {"type": "array", "items": {"type": "integer"}, "maxItems": 5000000}}}))
        big = [s_ for s_ in o["scenarios"] if "maxLength+1" in s_["scenario"]][0]
        self.assertEqual({"__generate__": "string of length 2000000001"}, big["input"]["body"]["blob"])

    def test_op_level_param_overrides_and_pagination_only_for_get(self):
        spec = {"openapi": "3.0.0", "paths": {"/p": {"parameters": [{"name": "limit", "in": "query", "schema": {"type": "integer", "minimum": 1, "maximum": 10}}],
                "get": {"parameters": [{"name": "limit", "in": "query", "schema": {"type": "integer", "minimum": 5, "maximum": 20}}], "responses": {"200": {"description": "ok"}}},
                "put": {"responses": {"200": {"description": "ok"}}}}}}
        o = self.gen(spec)
        lim = sorted({s_["input"]["params"]["limit"] for s_ in o["scenarios"] if s_["operation"] == "GET /p" and s_["category"] == "boundary"})
        self.assertEqual([4, 5, 20, 21], lim)  # operation-level bounds win; no duplicates
        self.assertFalse([s_ for s_ in o["scenarios"] if s_["operation"] == "PUT /p" and s_["category"] == "pagination"])


class TestgenRound2(unittest.TestCase):
    def test_r17_exclusive_bounds_and_nonfinite(self):
        o = run("testgen.py", "bva", "--min", "0", "--max", "100", "--min-exclusive", "--max-exclusive")  # "greater than 0, less than 100"
        self.assertEqual([("0", "invalid"), ("1", "valid"), ("99", "valid"), ("100", "invalid")], [(p["value"], p["class"]) for p in o["points"]])
        for bad in ("NaN", "Infinity", "1e400"):
            run("testgen.py", "bva", "--min", bad, code=2)
        run("testgen.py", "bva", "--min", "0", "--max", "1", "--min-exclusive", "--max-exclusive", code=2)  # no integer strictly between 0 and 1

    def test_r18_sampling_mode_feasible_recomputed_and_verified_from_raw_tests(self):
        params = ";".join(f"P{i}=" + ",".join(f"v{j}" for j in range(4)) for i in range(12))  # 4^12 > exhaustive cap
        ex = [f"P0=v0&P{i}=v{j}" for i in range(1, 12) for j in range(4)]  # every P0=v0 pair is infeasible
        o = run("testgen.py", "pairwise", "--params", params, *sum((["--exclude", e] for e in ex), []))
        self.assertTrue(o["verified_all_feasible_pairs_covered"]); self.assertEqual(o["required_pairs"], o["covered_pairs"])
        self.assertEqual(11 * 4, o["infeasible_pairs_due_to_exclusions"])
        self.assertTrue(all(t["P0"] != "v0" for t in o["tests"]))

    def test_r18_size_guard_and_time_budget_exit_2(self):
        big = ";".join(f"P{i}=" + ",".join(str(j) for j in range(10)) for i in range(60))
        self.assertIn("too large", run("testgen.py", "pairwise", "--params", big, code=2)["error"])
        mid = ";".join(f"P{i}=" + ",".join(str(j) for j in range(8)) for i in range(30))
        self.assertIn("time budget", run("testgen.py", "pairwise", "--params", mid, "--max-seconds", "0.05", code=2)["error"])

    def test_r26_dt_case_insensitive_actions_and_duplicate_conditions(self):
        o = run("testgen.py", "decision-table", "--conditions", "A", "--rule", "T=Free", "--rule", "T=free", "--rule", "F=none")
        self.assertEqual(0, o["summary"]["conflict"])
        run("testgen.py", "decision-table", "--conditions", "A,A", "--rule", "T,T=x", code=2)
        o = run("testgen.py", "state-transitions", "--states", "A,B", "--initial", "A", "--transition", "A\u2192B:go")
        self.assertEqual(1, o["valid_transitions"])


class Round3(unittest.TestCase):
    """Regression tests for review round-2 findings N-01..N-04, N-07, N-17 (silent 'met' on contradictory/dirty data)."""
    rel = Round2.rel
    met = Round2.met

    def test_n01_unrecognised_status_rows_stay_in_denominator_without_tests_file(self):
        o = self.rel("test_id,status\nT1,PASS\nT2,Blocked-by-env\nT3,Aborted\nT4,Passed with warnings\n", crit={"min_executed_pct": 100, "min_pass_rate_of_executed_pct": 90})
        self.assertEqual(4, o["execution"]["tests_counted"]); self.assertEqual(25.0, o["execution"]["executed_pct_of_total"])
        self.assertIs(False, self.met(o)["min_executed_pct"]); self.assertIn("UNKNOWN", self.met(o)["min_pass_rate_of_executed_pct"])

    def test_n03_conflicting_duplicates_are_order_independent_and_unknown(self):
        reqs, tests = "req_id,priority\nR1,High\nR2,High\n", "test_id,req_ids\nT1,R1\nT2,R1\nT3,R2\nT4,R2\n"
        crit = {"min_executed_pct": 100, "all_high_priority_reqs_verified": True, "min_verified_req_pct": 100}
        outs = []
        for rows in ("T1,FAIL\nT1,PASS\n", "T1,PASS\nT1,FAIL\n"):
            o = self.rel("test_id,status\n" + rows + "T2,PASS\nT3,PASS\nT4,PASS\n", reqs=reqs, tests=tests, crit=crit)
            outs.append(o)
            self.assertEqual(50.0, o["requirements"]["verified_pct"])  # conflict resolves to FAIL in both orders
            m = self.met(o)  # executed % is genuinely 100% in both orders (FAIL and PASS are both executed); verification criteria are not 'met'
            self.assertNotIn(True, (m["all_high_priority_reqs_verified"], m["min_verified_req_pct"]))
            self.assertTrue(any("conflicting duplicate" in f for f in o["flags"]))
        self.assertEqual(outs[0]["requirements"], outs[1]["requirements"])

    def test_n02_duplicate_requirement_ids_block_high_priority_criterion(self):
        o = self.rel("test_id,status\nT1,FAIL\nT2,PASS\n", reqs="req_id,priority\nR1,Low\nR1,Critical\nR2,High\n", tests="test_id,req_ids\nT1,R1\nT2,R2\n",
                     crit={"all_high_priority_reqs_verified": True})
        self.assertIn("UNKNOWN", self.met(o)["all_high_priority_reqs_verified"]); self.assertTrue(any("duplicate requirement ids" in f for f in o["flags"]))

    def test_n04_blank_and_unlisted_priorities_are_unknown_not_met(self):
        t, x = "test_id,req_ids\nT1,R1\nT2,R2\nT3,R3\n", "test_id,status\nT1,PASS\nT2,FAIL\nT3,PASS\n"
        o = self.rel(x, reqs="req_id,priority\nR1,P1\nR2,Must\nR3,Medium\n", tests=t, crit={"all_high_priority_reqs_verified": True, "high_priority_values": ["P1"]})
        self.assertIn("UNKNOWN", self.met(o)["all_high_priority_reqs_verified"])
        o = self.rel(x, reqs="req_id,priority\nR1,High\nR2,\nR3,Low\n", tests=t, crit={"all_high_priority_reqs_verified": True})
        self.assertIn("UNKNOWN", self.met(o)["all_high_priority_reqs_verified"]); self.assertTrue(any("(blank)" in f for f in o["flags"]))
        o = self.rel(x, reqs="req_id,priority\nR1,P1\nR2,Must\nR3,Medium\n", tests=t,
                     crit={"all_high_priority_reqs_verified": True, "high_priority_values": ["P1", "Must"], "low_priority_values": ["Medium"]})
        self.assertIs(False, self.met(o)["all_high_priority_reqs_verified"])  # fully classified vocabulary => evaluated

    def test_n07_unmapped_severities_cannot_hide_a_proven_violation(self):
        d = "defect_id,severity,status\nA,Critical,Open\nB,Critical (P1),Open\nC,Weird,Open\n"
        o = self.rel("test_id,status\nT1,PASS\n", defects=d, crit={"max_open_critical": 0})
        e = o["criteria_evaluation"]["results"][0]
        self.assertIn("UNKNOWN", e["met"]); self.assertIn("VIOLATED", e["met"]); self.assertTrue(e["violated_on_known_rows"])

    def test_n17_empty_and_duplicate_defect_files_are_flagged(self):
        o = self.rel("test_id,status\nT1,PASS\n", defects="defect_id,severity,status\n", crit={"max_open_critical": 0})
        self.assertIn("UNKNOWN", self.met(o)["max_open_critical"]); self.assertTrue(any("no rows" in f for f in o["flags"]))
        o = self.rel("test_id,status\nT1,PASS\n", defects="defect_id,severity,status\nD1,Critical,Open\nD1,Critical,Closed\n")
        self.assertTrue(any("duplicate defect ids" in f for f in o["flags"]))

    def test_n08_n11_n12_testgen_silent_failure_modes(self):
        self.assertIn("NO valid combination", run("testgen.py", "pairwise", "--params", "A=1;B=x,y", "--exclude", "A=1", code=2)["error"])
        self.assertIn("repeats parameter", run("testgen.py", "pairwise", "--params", "A=1,2;B=x,y", "--exclude", "A=1&A=2", code=2)["error"])
        o = run("testgen.py", "pairwise", "--params", "A=1,2;B=x,y", "--exclude", "A=2")
        self.assertEqual(["A=2"], o["values_never_tested_due_to_exclusions"])
        o = run("testgen.py", "decision-table", "--conditions", "A,B", "--rule", "T,T=discount=10%", "--rule", "F,*=none")
        self.assertIn("discount=10%", o["table"][0]["actions"])
        self.assertIn("empty action", run("testgen.py", "decision-table", "--conditions", "A", "--rule", "T=", code=2)["error"])
        o = run("testgen.py", "state-transitions", "--states", "A,B,C,D", "--initial", "A", "--transition", "A->B:go", "--transition", "D->C:ghost")
        self.assertEqual(["D --ghost--> C"], o["transitions_from_unreachable_states_not_covered"])
        run("testgen.py", "state-transitions", "--states", "A,B", "--initial", "A", "--transition", "A->B:go", "--transition", "A->B:go", code=2)
        run("testgen.py", "state-transitions", "--states", "A,B,B", "--initial", "A", "--transition", "A->B:go", code=2)

    def test_n05_diff_sees_status_and_acceptance_criteria_changes_and_missing_version_bump(self):
        old = tmp("o.csv", "req_id,text,status,acceptance_criteria,impact,version\nR1,Max 5,Approved,AC1,3,1\nR2,x,Approved,A,1,1\n")
        new = tmp("n.csv", "req_id,text,status,acceptance_criteria,impact,version\nR1,Max 50,Dropped,AC9,5,1\nR2,x,Approved,A,1,1\n")
        o = run("rtm_check.py", "diff", "--old", old, "--new", new, "--tests", tmp("t.csv", "test_id,req_ids\nT1,R1\n"))
        self.assertEqual({"text", "status", "acceptance_criteria", "impact"}, set(o["changed"]["R1"]))
        self.assertEqual(["R1"], o["changed_without_version_bump"]); self.assertEqual({"T1": ["R1"]}, o["suspect_tests"]); self.assertNotIn("R2", o["changed"])

    def test_n06_documented_4xx_range_does_not_document_401_415_429(self):
        spec = {"openapi": "3.0.3", "info": {"title": "t", "version": "1"}, "security": [{"b": []}],
                "paths": {"/a": {"get": {"responses": {"200": {"description": "ok"}, "4XX": {"description": "c"}}}}}}
        o = run("api_scenarios.py", tmp("s.json", json.dumps(spec)))
        authn = [s for s in o["scenarios"] if s["category"] == "authn"]
        self.assertTrue(authn and all(s.get("basis") != "SPEC" for s in authn))
        self.assertFalse(any(s["category"] == "rate-limit" for s in o["scenarios"]))
        self.assertTrue(any("rate limit not documented" in g["gap"] for g in o["gaps"])); self.assertTrue(any("401" in g["gap"] for g in o["gaps"]))


class Round4(unittest.TestCase):
    """Regression tests for review round-2 findings N-09 and N-10 (api_scenarios under-generation / invalid samples)."""

    def spec(self, **kw):
        base = {"openapi": "3.1.0", "info": {"title": "t", "version": "1"}}
        base.update(kw)
        return tmp("s.json", json.dumps(base))

    def test_n09_numeric_sample_respects_exclusive_bounds(self):
        op = {"get": {"parameters": [{"name": "d", "in": "query", "required": True, "schema": {"type": "number", "exclusiveMinimum": 0, "exclusiveMaximum": 1}},
                                     {"name": "n", "in": "query", "required": True, "schema": {"type": "integer", "exclusiveMinimum": 4, "exclusiveMaximum": 7}}],
                      "responses": {"200": {"description": "ok"}}}}
        o = run("api_scenarios.py", self.spec(paths={"/a": op}))
        happy = o["scenarios"][0]["input"]["params"]
        self.assertTrue(0 < happy["d"] < 1, happy); self.assertIn(happy["n"], (5, 6), happy)

    def test_n09_contradictory_bounds_give_gap_not_boundary_cases(self):
        sch = {"type": "object", "required": ["b"], "properties": {"b": {"type": "integer", "minimum": 10, "maximum": 5}}}
        op = {"post": {"requestBody": {"content": {"application/json": {"schema": sch}}}, "responses": {"200": {"description": "ok"}}}}
        o = run("api_scenarios.py", self.spec(paths={"/a": op}))
        self.assertTrue(any("contradictory schema" in g["gap"] for g in o["gaps"]))
        self.assertFalse(any(s["category"] == "boundary" and "'b'" in s["scenario"] for s in o["scenarios"]))

    def test_n10_oneof_variants_and_nullable_reported(self):
        sch = {"oneOf": [{"type": "object", "required": ["a"], "properties": {"a": {"type": ["string", "null"]}}}, {"type": "object", "properties": {"z": {"type": "string"}}}]}
        op = {"post": {"requestBody": {"content": {"application/json": {"schema": sch}}}, "responses": {"200": {"description": "ok"}}}}
        o = run("api_scenarios.py", self.spec(paths={"/u": op}))
        self.assertTrue(any("2 variants" in g["gap"] and "only variant 1" in g["gap"] for g in o["gaps"]))
        self.assertTrue(any("nullable" in s["scenario"] for s in o["scenarios"]))

    def test_n10_empty_paths_filter_miss_and_webhooks_are_reported_not_silent(self):
        o = run("api_scenarios.py", self.spec(paths={}))
        self.assertEqual(0, o["summary"]["scenarios"]); self.assertTrue(any("0 scenarios generated" in g["gap"] for g in o["gaps"]))
        op = {"get": {"responses": {"200": {"description": "ok"}}}}
        o = run("api_scenarios.py", self.spec(paths={"/a": op}), "--path-filter", "/nomatch")
        self.assertTrue(any("0 scenarios generated" in g["gap"] for g in o["gaps"]))
        o = run("api_scenarios.py", self.spec(webhooks={"evt": {"post": {}}}))
        self.assertTrue(any("webhooks" in g["operation"] for g in o["gaps"]))

    def test_n25_nonuniform_severity_labels_are_disclosed_with_mapping(self):
        d = tmp("d.csv", "defect_id,status,severity,found_in\nD1,Open,1 - Critical,UAT\nD2,Open,Showstopper,UAT\nD3,Open,P1,UAT\nD4,Open,Medium,UAT\n")
        r = tmp("r.csv", "test_id,status\nT1,Passed\n")
        o = run("release_metrics.py", "summary", "--results", r, "--defects", d)
        lm = o["defects"]["severity_label_mapping"]
        self.assertEqual("Critical", lm["1 - Critical"]["mapped_to"]); self.assertEqual("Critical", lm["Showstopper"]["mapped_to"])
        self.assertEqual("UNMAPPED", lm["P1"]["mapped_to"]); self.assertEqual(["D4"], lm["Medium"]["defects"])
        self.assertTrue(any("severity labels are not uniform" in f and "Showstopper" in f for f in o["flags"]))
        d2 = tmp("d2.csv", "defect_id,status,severity,found_in\nD1,Open,Critical,UAT\nD2,Open,High,UAT\n")
        o2 = run("release_metrics.py", "summary", "--results", r, "--defects", d2)
        self.assertFalse(any("severity labels are not uniform" in f for f in o2["flags"]))


if __name__ == "__main__":
    unittest.main(verbosity=2)
