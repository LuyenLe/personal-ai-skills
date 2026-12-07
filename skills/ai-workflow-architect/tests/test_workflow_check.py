"""Unit tests for scripts/workflow_check.py. Run: python3 tests/test_workflow_check.py"""
import json, os, subprocess, sys, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.join(HERE, "..", "scripts", "workflow_check.py")
sys.path.insert(0, os.path.join(HERE, "..", "scripts"))
import workflow_check as wc  # noqa: E402


def T(id, role="implementer", **kw):
    d = {"id": id, "role": role, "inputs": ["ext:x"], "outputs": [f"o_{id}"], "retries": 0, "timeout_min": 10}
    d.update(kw)
    return d


def codes(tasks, **extra):
    data = {"tasks": tasks}
    data.update(extra)
    return sorted({f["code"] for f in wc.check(wc.Graph(data))})


def good():
    return [
        T("res", "researcher", agent="a1", deliverable=False, writes=[]),
        T("impl", agent="a2", depends_on=["res"], inputs=["o_res"], writes=["src/a.py"]),
        T("rev", "reviewer", agent="a3", depends_on=["impl"], inputs=["o_impl"], verifies=["impl"], deliverable=True),
    ]


class Check(unittest.TestCase):
    def test_clean_graph_no_errors(self):
        c = codes(good())
        self.assertFalse([x for x in c if x.startswith("E_")], c)

    def test_cycle_detected_with_path(self):
        t = [T("a", depends_on=["c"]), T("b", depends_on=["a"]), T("c", depends_on=["b"])]
        fs = wc.check(wc.Graph({"tasks": t}))
        cyc = [f for f in fs if f["code"] == "E_CYCLE"]
        self.assertEqual(len(cyc), 1)
        self.assertEqual(set(cyc[0]["tasks"]), {"a", "b", "c"})
        self.assertIn("->", cyc[0]["message"])

    def test_two_separate_cycles(self):
        t = [T("a", depends_on=["b"]), T("b", depends_on=["a"]), T("c", depends_on=["d"]), T("d", depends_on=["c"])]
        n = len([f for f in wc.check(wc.Graph({"tasks": t})) if f["code"] == "E_CYCLE"])
        self.assertEqual(n, 2)

    def test_self_dep_and_missing_dep_and_dup(self):
        t = [T("a", depends_on=["a", "zzz"]), T("a")]
        c = codes(t)
        for e in ("E_SELF_DEP", "E_MISSING_DEP", "E_DUP_ID"):
            self.assertIn(e, c)

    def test_write_conflict_between_parallel_tasks(self):
        t = [T("a", writes=["src/"]), T("b", writes=["src/x.py"])]
        self.assertIn("E_WRITE_CONFLICT", codes(t))

    def test_no_conflict_when_ordered(self):
        t = [T("a", writes=["src/x.py"]), T("b", depends_on=["a"], inputs=["o_a"], writes=["src/x.py"])]
        self.assertNotIn("E_WRITE_CONFLICT", codes(t))

    def test_no_conflict_disjoint_paths_and_prefix_boundary(self):
        t = [T("a", writes=["src/ab"]), T("b", writes=["src/abc.py"])]
        self.assertNotIn("E_WRITE_CONFLICT", codes(t))

    def test_wildcard_root_overlaps_all(self):
        t = [T("a", writes=["*"]), T("b", writes=["docs/x.md"])]
        self.assertIn("E_WRITE_CONFLICT", codes(t))

    def test_read_write_race_warns(self):
        t = [T("a", writes=["data/"]), T("b", reads=["data/in.csv"])]
        self.assertIn("W_READ_WRITE_RACE", codes(t))

    def test_self_approval_same_agent(self):
        t = good()
        t[2]["agent"] = "a2"
        self.assertIn("E_SELF_APPROVAL", codes(t))

    def test_verifier_must_be_downstream(self):
        t = good()
        t[2]["depends_on"] = []
        t[2]["inputs"] = ["ext:y"]
        self.assertIn("E_VERIFY_NOT_DOWNSTREAM", codes(t))

    def test_unknown_agent_cannot_prove_independence(self):
        t = good()
        del t[2]["agent"]
        c = codes(t)
        self.assertIn("W_AGENT_UNKNOWN", c)
        self.assertNotIn("E_SELF_APPROVAL", c)

    def test_unverified_state_change_warns_and_irreversible_errors(self):
        t = [T("impl", writes=["a"])]
        self.assertIn("W_UNVERIFIED", codes(t))
        t = [T("impl", writes=["a"], irreversible=True)]
        c = codes(t)
        self.assertIn("E_UNVERIFIED", c)
        self.assertIn("E_NO_APPROVAL_GATE", c)

    def test_irreversible_with_human_gate_ok(self):
        t = [T("impl", agent="a", writes=["a"]),
             T("rev", "reviewer", agent="b", depends_on=["impl"], verifies=["impl"], inputs=["o_impl"]),
             {"id": "gate", "role": "human", "depends_on": ["rev"]},
             T("deploy", agent="c", depends_on=["gate"], irreversible=True, writes=["prod"], inputs=["ext:z"])]
        t.append(T("rev2", "verifier", agent="d", depends_on=["deploy"], verifies=["deploy"], inputs=["o_deploy"]))
        c = codes(t)
        self.assertNotIn("E_NO_APPROVAL_GATE", c)
        self.assertNotIn("E_UNVERIFIED", c)

    def test_input_not_produced_and_unordered(self):
        t = [T("a", inputs=["missing_art"])]
        self.assertIn("E_INPUT_NOT_PRODUCED", codes(t))
        t = [T("a"), T("b", inputs=["o_a"])]
        self.assertIn("E_INPUT_UNORDERED", codes(t))

    def test_external_inputs_allowed(self):
        t = [T("a", inputs=["ext:brief"])]
        self.assertNotIn("E_INPUT_NOT_PRODUCED", codes(t))

    def test_retry_nonidempotent_error_and_unknown_warn(self):
        self.assertIn("E_RETRY_NONIDEMPOTENT", codes([T("a", retries=2, idempotent=False)]))
        c = codes([T("a", retries=2)])
        self.assertIn("W_IDEMPOTENCY_UNKNOWN", c)
        self.assertNotIn("E_RETRY_NONIDEMPOTENT", c)
        self.assertIn("W_RETRY_HIGH", codes([T("a", retries=9, idempotent=True)]))

    def test_missing_timeout_and_retries_warn(self):
        t = [{"id": "a", "role": "implementer", "inputs": ["ext:x"], "outputs": ["o"]}]
        c = codes(t)
        self.assertIn("W_NO_TIMEOUT", c)
        self.assertIn("W_RETRIES_UNSET", c)

    def test_lock_order_deadlock(self):
        t = [T("a", locks=["db", "repo"]), T("b", locks=["repo", "db"])]
        self.assertIn("E_LOCK_ORDER", codes(t))

    def test_consistent_lock_order_ok_and_ordered_tasks_ok(self):
        t = [T("a", locks=["db", "repo"]), T("b", locks=["db", "repo"])]
        self.assertNotIn("E_LOCK_ORDER", codes(t))
        t = [T("a", locks=["db", "repo"]), T("b", depends_on=["a"], inputs=["o_a"], locks=["repo", "db"])]
        self.assertNotIn("E_LOCK_ORDER", codes(t))

    def test_bad_role(self):
        self.assertIn("E_BAD_ROLE", codes([T("a", role="wizard")]))

    def test_duplicate_output_warns(self):
        t = [T("a", outputs=["same"]), T("b", outputs=["same"])]
        self.assertIn("W_DUP_OUTPUT", codes(t))

    def test_parallel_limit(self):
        t = [T(f"t{i}") for i in range(5)]
        self.assertIn("W_PARALLEL_LIMIT", codes(t, max_parallel=3))


class Plan(unittest.TestCase):
    def test_waves_and_critical_path_minutes(self):
        t = [T("a", est_minutes=5), T("b", est_minutes=30), T("c", depends_on=["a", "b"], est_minutes=5)]
        p = wc.plan(wc.Graph({"tasks": t}))
        self.assertEqual(p["waves"], [["a", "b"], ["c"]])
        self.assertEqual(p["critical_path"], ["b", "c"])
        self.assertEqual(p["critical_path_length"], 35)
        self.assertEqual(p["length_unit"], "minutes")

    def test_unknown_durations_not_invented(self):
        t = [T("a", est_minutes=5), T("b", depends_on=["a"])]
        p = wc.plan(wc.Graph({"tasks": t}))
        self.assertEqual(p["critical_path_length"], 5)  # known minutes only: a LOWER BOUND
        self.assertIn("LOWER BOUND", p["length_unit"])
        self.assertEqual(p["unknown_duration"], ["b"])
        p2 = wc.plan(wc.Graph({"tasks": [T("a"), T("b", depends_on=["a"])]}))
        self.assertEqual(p2["critical_path_length"], 2)
        self.assertIn("UNKNOWN", p2["length_unit"])

    def test_cycle_gives_no_plan(self):
        t = [T("a", depends_on=["b"]), T("b", depends_on=["a"])]
        self.assertIn("error", wc.plan(wc.Graph({"tasks": t})))


class Resume(unittest.TestCase):
    NOW = "2026-12-07T12:00:00+07:00"

    def run_resume(self, tasks):
        return wc.resume(wc.Graph({"tasks": tasks}), self.NOW)

    def test_ready_and_waiting(self):
        r = self.run_resume([T("a", status="done"), T("b", depends_on=["a"], status="pending"),
                             T("c", depends_on=["b"], status="pending")])
        self.assertEqual(r["ready"], ["b"])
        self.assertEqual(r["waiting"], ["c"])

    def test_stale_running_detected(self):
        r = self.run_resume([T("a", status="running", started_at="2026-12-07T10:00:00+07:00", timeout_min=30),
                             T("b", status="running", started_at="2026-12-07T11:50:00+07:00", timeout_min=30)])
        self.assertEqual(r["stale_running"], ["a"])

    def test_running_without_timeout_is_unknown(self):
        t = {"id": "a", "role": "implementer", "status": "running", "started_at": "2026-12-07T10:00:00+07:00"}
        r = self.run_resume([t])
        self.assertEqual(r["stale_running"], [])
        self.assertTrue(r["unknown"])

    def test_upstream_rerun_invalidates_downstream_done(self):
        r = self.run_resume([T("a", status="done", finished_at="2026-12-07T11:00:00+07:00"),
                             T("b", depends_on=["a"], status="done", finished_at="2026-12-07T10:00:00+07:00"),
                             T("c", depends_on=["b"], status="done", finished_at="2026-12-07T10:30:00+07:00")])
        self.assertEqual(r["redo"], ["b", "c"])
        self.assertEqual(r["ready"], ["b"])

    def test_done_with_not_done_dependency_is_inconsistent(self):
        r = self.run_resume([T("a", status="failed", attempts=1, retries=0), T("b", depends_on=["a"], status="done")])
        self.assertEqual(r["redo"], ["b"])
        self.assertEqual(r["escalate"], ["a"])

    def test_failed_retry_only_if_idempotent_and_attempts_left(self):
        r = self.run_resume([T("a", status="failed", attempts=1, retries=2, idempotent=True),
                             T("b", status="failed", attempts=1, retries=2, idempotent=False),
                             T("c", status="failed", attempts=3, retries=2, idempotent=True),
                             T("d", status="failed", attempts=1, retries=2)])
        self.assertEqual(r["retry"], ["a"])
        self.assertEqual(r["escalate"], ["b", "c", "d"])


class Cost(unittest.TestCase):
    def data(self):
        return {"currency": "USD", "prices": {"m1": {"input_per_mtok": 2.0, "output_per_mtok": 10.0}},
                "tasks": [T("a", model="m1", est_input_tokens=1_000_000, est_output_tokens=100_000, retries=1),
                          T("b", model="m1", est_input_tokens=500_000, est_output_tokens=50_000, retries=0)]}

    def test_cost_math_and_worst_case(self):
        c = wc.cost(wc.Graph(self.data()))
        self.assertAlmostEqual(c["expected_cost_known_tasks"], 3.0 + 1.5)   # (2+1) + (1+0.5)
        self.assertAlmostEqual(c["worst_case_cost_known_tasks"], 3.0 * 2 + 1.5)
        self.assertEqual(c["expected_tokens"], 1_650_000)
        self.assertEqual(c["worst_case_tokens"], 1_100_000 * 2 + 550_000)
        self.assertFalse(c["lower_bound"])

    def test_missing_price_is_unknown_not_zero(self):
        d = self.data()
        d["tasks"][1]["model"] = "m_unpriced"
        c = wc.cost(wc.Graph(d))
        self.assertTrue(c["lower_bound"])
        self.assertAlmostEqual(c["expected_cost_known_tasks"], 3.0)
        self.assertTrue(any("m_unpriced" in u for u in c["unknown"]))
        self.assertEqual(c["expected_tokens"], 1_650_000)

    def test_missing_tokens_unknown(self):
        d = self.data()
        del d["tasks"][0]["est_output_tokens"]
        c = wc.cost(wc.Graph(d))
        self.assertTrue(any(u.startswith("a:") for u in c["unknown"]))

    def test_budget_flags_use_worst_case(self):
        c = wc.cost(wc.Graph(self.data()), budget_money=5.0, budget_tokens=2_000_000)
        self.assertEqual(len(c["flags"]), 2)
        c = wc.cost(wc.Graph(self.data()), budget_money=100.0)
        self.assertEqual(c["flags"], [])

    def test_human_tasks_excluded(self):
        d = self.data()
        d["tasks"].append({"id": "g", "role": "human"})
        self.assertEqual(len(wc.cost(wc.Graph(d))["tasks"]), 2)


class CLI(unittest.TestCase):
    def run_cli(self, data, *args):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as fh:
            json.dump(data, fh)
        try:
            return subprocess.run([sys.executable, SCRIPT, args[0], fh.name, *args[1:]], capture_output=True, text=True)
        finally:
            os.unlink(fh.name)

    def test_exit_codes(self):
        self.assertEqual(self.run_cli({"tasks": good()}, "check").returncode, 0)
        bad = [T("a", depends_on=["b"]), T("b", depends_on=["a"])]
        r = self.run_cli({"tasks": bad}, "check")
        self.assertEqual(r.returncode, 1)
        self.assertIn("E_CYCLE", r.stdout)
        self.assertEqual(self.run_cli({"nope": 1}, "check").returncode, 2)

    def test_json_output_parses(self):
        r = self.run_cli({"tasks": good()}, "check", "--json")
        self.assertIn("findings", json.loads(r.stdout))

    def test_resume_bad_timestamp(self):
        r = self.run_cli({"tasks": good()}, "resume", "--now", "not-a-time")
        self.assertEqual(r.returncode, 2)


def findings(tasks, code, **extra):
    data = {"tasks": tasks}
    data.update(extra)
    return [f for f in wc.check(wc.Graph(data)) if f["code"] == code]


class ReviewRound1(unittest.TestCase):
    """Regression tests for independent review findings R-02..R-11, R-15, R-17 (reports/skill-reviews/03-...)."""

    def deploy(self, **kw):
        base = [T("impl", agent="a", writes=["src/"]),
                T("rev", "reviewer", agent="b", depends_on=["impl"], verifies=["impl"], inputs=["o_impl"]),
                T("gate", "human", depends_on=["rev"], inputs=[], outputs=[]),
                T("dep", agent="c", depends_on=["gate"], irreversible=True, writes=["prod/"], inputs=["ext:x"])]
        base[3].update(kw)
        return base

    def test_R02_verifier_with_writes_is_error(self):
        t = [T("w", "verifier", agent="v", writes=["prod/"], irreversible=True)]
        self.assertTrue(findings(t, "E_VERIFIER_WRITES"))

    def test_R03_gate_needs_prior_verifier(self):
        t = [T("gate", "human", inputs=[], outputs=[]),
             T("dep", depends_on=["gate"], irreversible=True, writes=["prod/"], agent="c"),
             T("ver", "verifier", depends_on=["dep"], verifies=["dep"], agent="d")]
        self.assertTrue(findings(t, "E_GATE_WITHOUT_EVIDENCE"))
        self.assertFalse(findings(self.deploy(), "E_GATE_WITHOUT_EVIDENCE"))

    def test_R03_deploy_chain_fully_verified_is_clean_of_errors(self):
        t = self.deploy()
        t.append(T("ver2", "verifier", agent="d", depends_on=["dep"], verifies=["dep"]))
        c = codes(t)
        self.assertFalse([x for x in c if x.startswith("E_")], c)

    def test_R04_path_aliases_conflict(self):
        pairs = [("./a/../b", "b"), ("a//b", "a/b"), ("a/./b", "a/b"), ("/a/b", "a/b"), ("Src/x", "src/x"),
                 ("src/*.py", "src/x.py"), ("**/*.md", "docs/a.md"), ("a/*/b", "a/c/b"), ("file:///a", "a")]
        for x, y in pairs:
            t = [T("p", writes=[x], outputs=["op"]), T("q", writes=[y], outputs=["oq"])]
            self.assertTrue(findings(t, "E_WRITE_CONFLICT"), (x, y))
        t = [T("p", writes=["a/b"]), T("q", writes=["a/c"])]
        self.assertFalse(findings(t, "E_WRITE_CONFLICT"))

    def test_R04_duplicate_outputs_count_as_writes(self):
        t = [T("p", outputs=["./r.md"]), T("q", outputs=["r.md"])]
        self.assertTrue(findings(t, "E_WRITE_CONFLICT"))
        self.assertTrue(findings(t, "W_DUP_OUTPUT"))
        t = [T("p", outputs=["r.md"]), T("q", depends_on=["p"], outputs=["r.md"])]
        self.assertFalse(findings(t, "E_WRITE_CONFLICT"))

    def test_R11_shared_lock_serialises_writers(self):
        t = [T("p", writes=["f"], locks=["L"]), T("q", writes=["f"], locks=["L"])]
        self.assertFalse(findings(t, "E_WRITE_CONFLICT"))

    def test_R10_agent_identity_normalised(self):
        t = [T("p", agent="A"), T("v", "verifier", agent=" a ", depends_on=["p"], verifies=["p"])]
        self.assertTrue(findings(t, "E_SELF_APPROVAL"))

    def test_R10_upstream_agent_reuse_warns(self):
        t = [T("p", agent="A", writes=["x"]), T("q", agent="B", depends_on=["p"], writes=["y"]),
             T("v", "verifier", agent="A", depends_on=["q"], verifies=["q"])]
        self.assertTrue(findings(t, "W_VERIFIER_SHARES_UPSTREAM_AGENT"))

    def test_R05_resume_validates_graph(self):
        now = "2026-12-07T12:00:00+07:00"
        r = wc.resume(wc.Graph({"tasks": [T("a", depends_on=["ghost"]), T("b", depends_on=["b"])]}), now)
        self.assertEqual(r["ready"], [])
        self.assertEqual(len(r["invalid"]), 2)
        r = wc.resume(wc.Graph({"tasks": [T("a", depends_on=["b"]), T("b", depends_on=["a"])]}), now)
        self.assertTrue(r["invalid"])
        self.assertEqual(r["ready"], [])

    def test_R09_human_done_without_approver_flagged(self):
        now = "2026-12-07T12:00:00+07:00"
        t = [T("g", "human", status="done"), T("d", depends_on=["g"], irreversible=True)]
        r = wc.resume(wc.Graph({"tasks": t}), now)
        self.assertEqual(r["ready"], ["d"])
        self.assertTrue(r["unverified_approval"])
        self.assertTrue(r["needs_gate_evidence"])
        t[0].update(approved_by="owner", approved_at="2026-12-07T11:00:00+07:00")
        self.assertFalse(wc.resume(wc.Graph({"tasks": t}), now)["unverified_approval"])

    def test_R15_transitive_ordering_needed(self):
        t = [T("a", writes=["f"]), T("b", depends_on=["a"]), T("c", depends_on=["b"], writes=["f"])]
        self.assertFalse(findings(t, "E_WRITE_CONFLICT"))

    def test_R15_three_lock_cycle(self):
        t = [T("a", locks=["x", "y"]), T("b", locks=["y", "z"]), T("c", locks=["z", "x"])]
        self.assertTrue(findings(t, "E_LOCK_ORDER"))

    def test_R15_human_gate_must_be_direct_dependency(self):
        t = [T("g", "human"), T("m", depends_on=["g"]), T("d", depends_on=["m"], irreversible=True)]
        self.assertTrue(findings(t, "E_NO_APPROVAL_GATE"))

    def test_R15_human_tasks_not_in_cost(self):
        t = [T("h", "human", est_input_tokens=999, est_output_tokens=999), T("a", est_input_tokens=10, est_output_tokens=5)]
        self.assertEqual(wc.cost(wc.Graph({"tasks": t}))["expected_tokens"], 15)

    def test_R15_stale_boundary_and_naive_timestamp(self):
        t = [T("a", status="running", timeout_min=30, started_at="2026-12-07T10:00:00")]
        self.assertEqual(wc.resume(wc.Graph({"tasks": t}), "2026-12-07T10:30:00Z")["stale_running"], [])
        self.assertEqual(wc.resume(wc.Graph({"tasks": t}), "2026-12-07T10:30:01Z")["stale_running"], ["a"])
        self.assertEqual(wc.resume(wc.Graph({"tasks": t}), "2026-12-07T17:31:00+07:00")["stale_running"], ["a"])

    def test_R15_retry_boundary(self):
        mk = lambda att: [T("a", status="failed", attempts=att, retries=2, idempotent=True)]
        self.assertEqual(wc.resume(wc.Graph({"tasks": mk(2)}), "2026-12-07T10:00:00Z")["retry"], ["a"])
        self.assertEqual(wc.resume(wc.Graph({"tasks": mk(3)}), "2026-12-07T10:00:00Z")["escalate"], ["a"])

    def test_R15_parallel_limit_boundary(self):
        t = [T("a"), T("b")]
        self.assertFalse(findings(t, "W_PARALLEL_LIMIT", max_parallel=2))
        self.assertTrue(findings(t, "W_PARALLEL_LIMIT", max_parallel=1))

    def test_R15_missing_verifies_target(self):
        t = [T("a"), T("v", "verifier", agent="v", depends_on=["a"], verifies=["ghost"])]
        self.assertTrue(findings(t, "E_MISSING_VERIFIES"))

    def test_R08_budget_flags(self):
        t = [T("a", model="m", est_input_tokens=1000000, est_output_tokens=0, retries=0),
             T("b", est_input_tokens=1, est_output_tokens=1)]
        pr = {"m": {"input_per_mtok": 1.0, "output_per_mtok": 1.0}}
        o = wc.cost(wc.Graph({"tasks": t, "prices": pr}), budget_money=0.5)
        self.assertTrue(any("already exceeds" in x for x in o["flags"]))
        self.assertTrue(any("NOT confirmed" in x for x in o["flags"]))
        o = wc.cost(wc.Graph({"tasks": t[:1], "prices": pr}), budget_money=5)
        self.assertFalse(o["flags"])

    def test_R17_plan_lower_bound_with_human_gate(self):
        t = [T("a", est_minutes=10), T("g", "human", depends_on=["a"]), T("b", depends_on=["g"], est_minutes=20)]
        p = wc.plan(wc.Graph({"tasks": t}))
        self.assertEqual(p["critical_path_length"], 30)
        self.assertEqual(p["unknown_duration"], ["g"])


class Malformed(CLI):
    """R-07/R-08: malformed input must exit 2 with a message, never a traceback or exit 1."""

    CASES = [
        {"tasks": [{"id": "a", "role": ["x"]}]},
        {"tasks": [{"id": "a", "status": ["x"]}]},
        {"tasks": [{"id": "a", "model": ["x"]}]},
        {"tasks": [{"id": "a", "est_input_tokens": -5}]},
        {"tasks": [{"id": "a", "est_input_tokens": True}]},
        {"tasks": [{"id": "a", "retries": "3"}]},
        {"tasks": [{"id": "a", "retries": -1}]},
        {"tasks": [{"id": "a", "retries": 2.5}]},
        {"tasks": [{"id": "a", "timeout_min": "30"}]},
        {"tasks": [{"id": "a", "attempts": None, "started_at": 12345}]},
        {"tasks": [{"id": "a", "depends_on": "b"}]},
        {"tasks": [{"id": "a", "idempotent": "yes"}]},
        {"tasks": [{"id": "a"}], "prices": []},
        {"tasks": [{"id": "a"}], "prices": {"m": 1}},
        {"tasks": [{"id": "a"}], "prices": {"m": {"input_per_mtok": "1"}}},
        {"tasks": [{"id": "a"}], "max_parallel": 0},
        {"tasks": []},
    ]

    def test_all_malformed_exit_2_without_traceback(self):
        for data in self.CASES:
            for cmd in ("check", "plan", "cost"):
                r = self.run_cli(data, cmd)
                self.assertEqual(r.returncode, 2, (data, cmd, r.stdout, r.stderr))
                self.assertNotIn("Traceback", r.stderr)

    def test_non_utf8_and_nan_input(self):
        for raw in (b"\xff\xfe\x00", b'{"tasks":[{"id":"a","est_minutes":NaN}]}', b'{"tasks":[{"id":"a","est_minutes":Infinity}]}'):
            with tempfile.NamedTemporaryFile("wb", suffix=".json", delete=False) as fh:
                fh.write(raw)
            try:
                r = subprocess.run([sys.executable, SCRIPT, "check", fh.name], capture_output=True, text=True)
            finally:
                os.unlink(fh.name)
            self.assertEqual(r.returncode, 2, raw)
            self.assertNotIn("Traceback", r.stderr)

    def test_bad_budget_values(self):
        for v in ("nan", "-1", "inf"):
            r = self.run_cli({"tasks": good()}, "cost", "--budget-money", v)
            self.assertEqual(r.returncode, 2, v)

    def test_resume_cli_exit_1_on_invalid_graph(self):
        r = self.run_cli({"tasks": [T("a", depends_on=["ghost"])]}, "resume", "--now", "2026-12-07T12:00:00Z")
        self.assertEqual(r.returncode, 1)
        self.assertIn("ghost", r.stdout)

    def test_scale_does_not_hang(self):
        data = {"tasks": [T(f"t{i}", writes=[f"d{i}/"]) for i in range(600)]}
        r = self.run_cli(data, "check")
        self.assertIn(r.returncode, (0, 1))


class Run8(unittest.TestCase):
    """Run 8 regression tests: R-12d, R-19, R-20, R-21, R-23."""

    def test_R12d_missing_done_when_and_model_aggregated(self):
        fs = wc.check(wc.Graph({"tasks": good()}))
        dw = [f for f in fs if f["code"] == "W_NO_DONE_WHEN"]
        md = [f for f in fs if f["code"] == "W_NO_MODEL"]
        self.assertEqual(len(dw), 1)  # one aggregated finding, not one per task
        self.assertEqual(sorted(dw[0]["tasks"]), ["impl", "res", "rev"])
        self.assertEqual(len(md), 1)

    def test_R12d_present_fields_silence_warning(self):
        t = [dict(x, done_when="checked by someone else", model="tier-x") for x in good()]
        self.assertNotIn("W_NO_DONE_WHEN", codes(t))
        self.assertNotIn("W_NO_MODEL", codes(t))

    def test_R12d_blank_done_when_counts_as_missing(self):
        t = [dict(x, done_when="  ", model="m") for x in good()]
        self.assertIn("W_NO_DONE_WHEN", codes(t))

    def test_R12d_human_tasks_not_flagged(self):
        t = [dict(x, done_when="d", model="m") for x in good()] + [{"id": "g", "role": "human", "depends_on": ["rev"]}]
        c = codes(t)
        self.assertNotIn("W_NO_DONE_WHEN", c)
        self.assertNotIn("W_NO_MODEL", c)

    def test_R21_human_reviewer_counts_as_verifier(self):
        t = [T("impl", agent="a", writes=["src/a"]), T("h", "human", depends_on=["impl"], verifies=["impl"])]
        self.assertNotIn("W_UNVERIFIED", codes(t))

    def test_R21_human_verify_must_be_downstream(self):
        t = [T("impl", agent="a", writes=["src/a"]), T("h", "human", verifies=["impl"])]
        c = codes(t)
        self.assertIn("E_VERIFY_NOT_DOWNSTREAM", c)
        self.assertIn("W_UNVERIFIED", c)

    def test_R21_human_verify_unknown_target(self):
        self.assertIn("E_MISSING_VERIFIES", codes([T("h", "human", verifies=["nope"])]))

    def test_R21_human_without_verifies_still_a_plain_gate(self):
        t = [T("impl", agent="a", writes=["src/a"]), T("g", "human", depends_on=["impl"])]
        self.assertIn("W_UNVERIFIED", codes(t))

    def test_R23_ext_input_that_is_produced_is_warned(self):
        t = [T("a", outputs=["data.csv"]), T("b", inputs=["ext:data.csv"])]
        self.assertIn("W_EXT_PRODUCED", codes(t))

    def test_R23_true_external_input_not_warned(self):
        self.assertNotIn("W_EXT_PRODUCED", codes([T("b", inputs=["ext:vendor_feed"])]))

    def test_R23_empty_ext_name_warned(self):
        self.assertIn("W_EXT_EMPTY", codes([T("b", inputs=["ext:"])]))

    def test_R19_future_timestamps_reported(self):
        now = "2026-12-07T12:00:00+07:00"
        t = [T("a", status="done", finished_at="2099-01-01T00:00:00Z")]
        r = wc.resume(wc.Graph({"tasks": t}), now)
        self.assertTrue(any("later than --now" in u for u in r["unknown"]), r["unknown"])
        t = [T("a", status="running", started_at="2027-01-01T00:00:00Z", timeout_min=5)]
        r = wc.resume(wc.Graph({"tasks": t}), now)
        self.assertTrue(any("later than --now" in u for u in r["unknown"]))

    def test_R19_past_timestamps_not_reported(self):
        now = "2026-12-07T12:00:00+07:00"
        t = [T("a", status="done", finished_at="2026-12-07T01:00:00Z")]
        self.assertFalse(wc.resume(wc.Graph({"tasks": t}), now)["unknown"])

    def test_R20_by_code_summary_line(self):
        d = {"tasks": [T("a"), T("b"), T("c")]}
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump(d, f); f.close()
        r = subprocess.run([sys.executable, SCRIPT, "check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        line = [l for l in r.stdout.splitlines() if l.startswith("BY CODE:")]
        self.assertEqual(len(line), 1)
        self.assertIn("W_UNVERIFIED=3", line[0])
        self.assertTrue(r.stdout.rstrip().splitlines()[-1].startswith("RESULT:"))

    def test_R20_no_by_code_line_when_clean(self):
        t = [dict(x, done_when="d", model="m") for x in good()]
        t[0]["done_when"] = "d"
        f = tempfile.NamedTemporaryFile("w", suffix=".json", delete=False)
        json.dump({"tasks": t}, f); f.close()
        r = subprocess.run([sys.executable, SCRIPT, "check", f.name], capture_output=True, text=True)
        os.unlink(f.name)
        self.assertEqual(r.returncode, 0, r.stdout)


class Run9(unittest.TestCase):
    run_cli = CLI.run_cli
    """Regression tests for round-3 review findings N-01..N-04 (reports/skill-reviews/03-...-round3.md)."""

    def chain(self, ver_kw, dep_agent="c", extra=None):
        t = [T("impl", agent="a", writes=["src/"]),
             T("rev", "reviewer", **ver_kw),
             T("gate", "human", depends_on=["rev"], inputs=[], outputs=[]),
             T("dep", agent=dep_agent, depends_on=["gate"], irreversible=True, writes=["prod/"], inputs=["ext:x"])]
        t[1].update(depends_on=["impl"], inputs=["o_impl"])
        return t + (extra or [])

    def test_N01_reviewer_that_verifies_nothing_is_no_evidence(self):
        t = self.chain(dict(agent="b", verifies=[]))
        self.assertTrue(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N01_reviewer_verifying_unrelated_task_is_no_evidence(self):
        t = self.chain(dict(agent="b", verifies=["other"]), extra=[T("other", agent="z", writes=["x/"])])
        self.assertTrue(findings(t, "E_VERIFY_NOT_DOWNSTREAM"))
        self.assertTrue(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N01_reviewer_same_agent_as_deployer_is_no_evidence(self):
        t = self.chain(dict(agent="c", verifies=["impl"]))
        self.assertTrue(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N08_unknown_agents_are_no_evidence_for_irreversible(self):
        t = self.chain(dict(verifies=["impl"]), dep_agent=None)
        t[0].pop("agent"); t[3].pop("agent")
        self.assertTrue(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N01_proper_independent_reviewer_is_evidence(self):
        t = self.chain(dict(agent="b", verifies=["impl"]))
        self.assertFalse(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N04_human_verifier_before_gate_counts_as_evidence(self):
        t = [T("impl", agent="a", writes=["src/"]),
             T("hv", "human", depends_on=["impl"], verifies=["impl"], inputs=[], outputs=[]),
             T("gate", "human", depends_on=["hv"], inputs=[], outputs=[]),
             T("dep", agent="c", depends_on=["gate"], irreversible=True, writes=["prod/"], inputs=["ext:x"])]
        self.assertFalse(findings(t, "E_GATE_WITHOUT_EVIDENCE"))

    def test_N03_human_relabel_with_producer_agent_is_self_approval(self):
        t = [T("impl", agent="a", writes=["src/"]),
             T("hv", "human", agent="a", depends_on=["impl"], verifies=["impl"], inputs=[], outputs=[])]
        self.assertTrue(findings(t, "E_SELF_APPROVAL"))
        self.assertTrue(findings(t, "W_UNVERIFIED"))

    def test_N02_plan_and_cost_refuse_duplicate_ids_and_missing_deps(self):
        dup = [T("a", est_tokens_in=1), T("a", est_tokens_in=1000000)]
        miss = [T("a", depends_on=["ghost"])]
        for tasks in (dup, miss):
            for cmd in ("plan", "cost"):
                r = self.run_cli({"tasks": tasks}, cmd)
                self.assertEqual(r.returncode, 1, (cmd, r.stdout))
                self.assertIn("refused", r.stdout)


if __name__ == "__main__":
    unittest.main(verbosity=1)
