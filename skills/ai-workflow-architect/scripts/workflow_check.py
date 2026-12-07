#!/usr/bin/env python3
"""workflow_check.py - validate, plan, resume and cost a multi-agent task graph.

Standard library only. Input is JSON (see references/graph-format.md section 1).
Subcommands:
  check  FILE [--json] [--max-retries N]   structural + governance checks
  plan   FILE [--json]                     parallel waves, critical path
  resume FILE --now ISO8601 [--json]       what is ready / stale / must be redone
  cost   FILE [--budget-money X] [--budget-tokens N] [--json]
Exit codes: 0 no errors (warnings allowed), 1 at least one ERROR finding,
2 unreadable/invalid input. The tool never invents values: missing data is
reported as UNKNOWN and excluded, never defaulted silently.
"""
import argparse
import json
import sys
from datetime import datetime, timezone

ROLES = {"orchestrator", "researcher", "implementer", "reviewer", "verifier", "human"}
STATUSES = {"pending", "running", "done", "failed", "blocked"}


def load(path):
    try:
        with open(path, encoding="utf-8") as fh:
            data = json.load(fh)
    except (OSError, json.JSONDecodeError) as exc:
        print(f"ERROR: cannot read {path}: {exc}", file=sys.stderr)
        sys.exit(2)
    if not isinstance(data, dict) or not isinstance(data.get("tasks"), list):
        print("ERROR: top level must be an object with a 'tasks' list", file=sys.stderr)
        sys.exit(2)
    for i, t in enumerate(data["tasks"]):
        if not isinstance(t, dict) or not isinstance(t.get("id"), str) or not t["id"]:
            print(f"ERROR: task #{i} has no string 'id'", file=sys.stderr)
            sys.exit(2)
    return data


def lst(t, key):
    v = t.get(key) or []
    return [x for x in v if isinstance(x, str)] if isinstance(v, list) else []


def norm_path(p):
    p = p.strip().replace("\\", "/")
    for suf in ("/**", "/*"):
        if p.endswith(suf):
            p = p[: -len(suf)]
    p = p.rstrip("/")
    if p.startswith("./"):
        p = p[2:]
    return "" if p in ("", ".", "*", "**") else p


def overlap(a, b):
    a, b = norm_path(a), norm_path(b)
    if a == "" or b == "":
        return True  # root / wildcard overlaps everything
    return a == b or b.startswith(a + "/") or a.startswith(b + "/")


class Graph:
    def __init__(self, data):
        self.data = data
        self.tasks = {}
        self.dups = []
        for t in data["tasks"]:
            if t["id"] in self.tasks:
                self.dups.append(t["id"])
                continue  # first definition wins; the duplicate is reported
            self.tasks[t["id"]] = t
        self.deps = {i: [d for d in lst(t, "depends_on") if d in self.tasks and d != i]
                     for i, t in self.tasks.items()}
        self.missing = [(i, d) for i, t in self.tasks.items() for d in lst(t, "depends_on")
                        if d not in self.tasks]
        self.selfdep = [i for i, t in self.tasks.items() if i in lst(t, "depends_on")]
        self.children = {i: [] for i in self.tasks}
        for i, ds in self.deps.items():
            for d in ds:
                self.children[d].append(i)
        self.cycles = self._cycles()
        self._anc = {}

    def _cycles(self):
        # Tarjan SCC (iterative); an SCC of size > 1 is a cycle group.
        index, low, on, stack, out, idx = {}, {}, set(), [], [], [0]
        for root in self.tasks:
            if root in index:
                continue
            work = [(root, iter(self.deps[root]))]
            index[root] = low[root] = idx[0]; idx[0] += 1
            stack.append(root); on.add(root)
            while work:
                v, it = work[-1]
                adv = False
                for w in it:
                    if w not in index:
                        index[w] = low[w] = idx[0]; idx[0] += 1
                        stack.append(w); on.add(w)
                        work.append((w, iter(self.deps[w])))
                        adv = True
                        break
                    if w in on:
                        low[v] = min(low[v], index[w])
                if adv:
                    continue
                work.pop()
                if work:
                    low[work[-1][0]] = min(low[work[-1][0]], low[v])
                if low[v] == index[v]:
                    comp = []
                    while True:
                        w = stack.pop(); on.discard(w); comp.append(w)
                        if w == v:
                            break
                    if len(comp) > 1:
                        out.append(self._one_cycle(comp))
        return out

    def _one_cycle(self, comp):
        s = set(comp)
        start = sorted(comp)[0]
        path, seen = [start], {start}
        cur = start
        while True:
            nxt = next((d for d in self.deps[cur] if d in s and (d == start or d not in seen)), None)
            if nxt is None:
                return sorted(comp)
            if nxt == start:
                return path + [start]
            path.append(nxt); seen.add(nxt); cur = nxt

    def ancestors(self, i):
        if i in self._anc:
            return self._anc[i]
        seen, todo = set(), list(self.deps[i])
        while todo:
            d = todo.pop()
            if d in seen:
                continue
            seen.add(d)
            todo.extend(self.deps[d])
        self._anc[i] = seen
        return seen

    def ordered(self, a, b):
        return a in self.ancestors(b) or b in self.ancestors(a)

    def waves(self):
        if self.cycles:
            return None
        level = {}
        order, indeg = [], {i: len(self.deps[i]) for i in self.tasks}
        q = [i for i, n in indeg.items() if n == 0]
        while q:
            v = q.pop(0); order.append(v)
            for c in self.children[v]:
                indeg[c] -= 1
                if indeg[c] == 0:
                    q.append(c)
        for v in order:
            level[v] = 1 + max((level[d] for d in self.deps[v]), default=-1) if self.deps[v] else 0
        w = {}
        for v, l in level.items():
            w.setdefault(l, []).append(v)
        return [sorted(w[k]) for k in sorted(w)]


def F(sev, code, msg, tasks=()):
    return {"severity": sev, "code": code, "message": msg, "tasks": list(tasks)}


def check(g, max_retries=3):
    f = []
    for d in g.dups:
        f.append(F("ERROR", "E_DUP_ID", f"duplicate task id '{d}'", [d]))
    for i, d in g.missing:
        f.append(F("ERROR", "E_MISSING_DEP", f"task '{i}' depends on unknown task '{d}'", [i]))
    for i in g.selfdep:
        f.append(F("ERROR", "E_SELF_DEP", f"task '{i}' depends on itself", [i]))
    for c in g.cycles:
        f.append(F("ERROR", "E_CYCLE", "circular dependency (each task depends on the next): " + " -> ".join(c), c))
    ids = list(g.tasks)
    # roles
    for i in ids:
        r = g.tasks[i].get("role")
        if r not in ROLES:
            f.append(F("ERROR", "E_BAD_ROLE", f"task '{i}' role {r!r} not in {sorted(ROLES)}", [i]))
    # contracts and artifact flow
    producers = {}
    for i in ids:
        for o in lst(g.tasks[i], "outputs"):
            producers.setdefault(o, []).append(i)
    for o, ps in producers.items():
        if len(ps) > 1:
            f.append(F("WARN", "W_DUP_OUTPUT", f"artifact '{o}' is produced by {ps}: duplicate work or overwrite", ps))
    consumed = set()
    for i in ids:
        t = g.tasks[i]
        if t.get("role") in ("orchestrator", "human"):
            pass
        elif not lst(t, "inputs") and not lst(t, "outputs"):
            f.append(F("WARN", "W_NO_CONTRACT", f"task '{i}' declares no inputs and no outputs", [i]))
        for inp in lst(t, "inputs"):
            if inp.startswith("ext:"):
                continue
            consumed.add(inp)
            ps = producers.get(inp, [])
            if not ps:
                f.append(F("ERROR", "E_INPUT_NOT_PRODUCED", f"task '{i}' needs '{inp}' but no task outputs it (mark external inputs 'ext:...')", [i]))
            elif not any(p in g.ancestors(i) for p in ps):
                f.append(F("ERROR", "E_INPUT_UNORDERED", f"task '{i}' needs '{inp}' from {ps} but does not depend on it", [i] + ps))
    for i in ids:
        t = g.tasks[i]
        if lst(t, "outputs") and not g.children[i] and not t.get("deliverable") \
                and not any(o in consumed for o in lst(t, "outputs")):
            f.append(F("WARN", "W_UNCONSUMED_OUTPUT", f"task '{i}' outputs are consumed by nobody and not marked deliverable", [i]))
    # concurrency: write/write and read/write races between unordered tasks
    for a_i in range(len(ids)):
        for b_i in range(a_i + 1, len(ids)):
            a, b = ids[a_i], ids[b_i]
            if g.ordered(a, b):
                continue
            ta, tb = g.tasks[a], g.tasks[b]
            ww = [(x, y) for x in lst(ta, "writes") for y in lst(tb, "writes") if overlap(x, y)]
            if ww:
                f.append(F("ERROR", "E_WRITE_CONFLICT", f"'{a}' and '{b}' can run concurrently and both write {ww[0][0]} / {ww[0][1]}", [a, b]))
                continue
            rw = [(x, y) for x in lst(ta, "writes") for y in lst(tb, "reads") if overlap(x, y)] + \
                 [(x, y) for x in lst(tb, "writes") for y in lst(ta, "reads") if overlap(x, y)]
            if rw:
                f.append(F("WARN", "W_READ_WRITE_RACE", f"'{a}' and '{b}' are unordered and one reads what the other writes ({rw[0][0]} / {rw[0][1]})", [a, b]))
    # lock order (potential deadlock)
    edges = {}
    for i in ids:
        ls = lst(g.tasks[i], "locks")
        for x in range(len(ls)):
            for y in range(x + 1, len(ls)):
                edges.setdefault((ls[x], ls[y]), set()).add(i)
    adj = {}
    for (u, v) in edges:
        adj.setdefault(u, []).append(v)

    def reaches(src, dst):
        seen, todo = set(), [src]
        while todo:
            n = todo.pop()
            if n == dst:
                return True
            if n not in seen:
                seen.add(n)
                todo.extend(adj.get(n, []))
        return False

    cyc_edges = [(e, ts) for e, ts in sorted(edges.items()) if reaches(e[1], e[0])]
    involved = sorted({t for _, ts in cyc_edges for t in ts})
    if cyc_edges and any(not g.ordered(x, y) for x in involved for y in involved if x < y):
        locks = sorted({n for e, _ in cyc_edges for n in e})
        f.append(F("ERROR", "E_LOCK_ORDER", f"inconsistent lock acquisition order over {locks} between unordered tasks {involved}: deadlock possible; impose one global acquisition order", involved))
    # independence of verification
    verified = set()
    for i in ids:
        t = g.tasks[i]
        if t.get("role") not in ("reviewer", "verifier"):
            continue
        targets = lst(t, "verifies")
        if not targets:
            f.append(F("WARN", "W_VERIFIER_NO_TARGET", f"'{i}' is a {t['role']} but verifies nothing", [i]))
        for v in targets:
            if v not in g.tasks:
                f.append(F("ERROR", "E_MISSING_VERIFIES", f"'{i}' verifies unknown task '{v}'", [i]))
                continue
            verified.add(v)
            if v not in g.ancestors(i):
                f.append(F("ERROR", "E_VERIFY_NOT_DOWNSTREAM", f"'{i}' verifies '{v}' but does not depend on it", [i, v]))
            ai, av = t.get("agent"), g.tasks[v].get("agent")
            if not ai or not av:
                f.append(F("WARN", "W_AGENT_UNKNOWN", f"independence of '{i}' from '{v}' cannot be shown: 'agent' missing", [i, v]))
            elif ai == av:
                f.append(F("ERROR", "E_SELF_APPROVAL", f"'{i}' and '{v}' use the same agent '{ai}': self-approval", [i, v]))
    for i in ids:
        t = g.tasks[i]
        if (t.get("role") == "implementer" or lst(t, "writes")) and t.get("role") not in ("reviewer", "verifier") and i not in verified:
            sev = "ERROR" if t.get("irreversible") else "WARN"
            f.append(F(sev, "E_UNVERIFIED" if sev == "ERROR" else "W_UNVERIFIED", f"task '{i}' changes state but no reviewer/verifier task verifies it", [i]))
    # human gates
    for i in ids:
        t = g.tasks[i]
        if t.get("irreversible"):
            gates = [d for d in g.deps[i] if g.tasks[d].get("role") == "human"]
            if not gates:
                f.append(F("ERROR", "E_NO_APPROVAL_GATE", f"irreversible task '{i}' has no direct human-approval dependency", [i]))
    # retries, timeouts, idempotency
    for i in ids:
        t = g.tasks[i]
        if t.get("role") == "human":
            continue
        r = t.get("retries")
        if t.get("timeout_min") is None:
            f.append(F("WARN", "W_NO_TIMEOUT", f"task '{i}' has no timeout_min: a hung agent blocks the graph", [i]))
        if isinstance(r, int) and r > 0:
            if t.get("idempotent") is False:
                f.append(F("ERROR", "E_RETRY_NONIDEMPOTENT", f"task '{i}' retries {r}x but is not idempotent: a retry can repeat a side effect", [i]))
            elif "idempotent" not in t:
                f.append(F("WARN", "W_IDEMPOTENCY_UNKNOWN", f"task '{i}' retries {r}x and idempotency is not declared", [i]))
            if r > max_retries:
                f.append(F("WARN", "W_RETRY_HIGH", f"task '{i}' retries {r}x (> {max_retries}): unbounded cost risk", [i]))
        elif r is None and t.get("role") != "orchestrator":
            f.append(F("WARN", "W_RETRIES_UNSET", f"task '{i}' does not state a retry limit", [i]))
    # parallel limit
    w = g.waves()
    mp = g.data.get("max_parallel")
    if w and isinstance(mp, int):
        for n, wave in enumerate(w):
            if len(wave) > mp:
                f.append(F("WARN", "W_PARALLEL_LIMIT", f"wave {n} has {len(wave)} tasks > max_parallel {mp}", wave))
    return f


def plan(g):
    w = g.waves()
    if w is None:
        return {"error": "graph has a cycle; no plan", "cycles": g.cycles}
    dur = {i: g.tasks[i].get("est_minutes") for i in g.tasks}
    known = all(isinstance(v, (int, float)) for v in dur.values())
    weight = {i: (dur[i] if known else 1) for i in g.tasks}
    best, prev = {}, {}
    for wave in w:
        for v in wave:
            p = max(g.deps[v], key=lambda d: best[d], default=None)
            best[v] = weight[v] + (best[p] if p else 0)
            prev[v] = p
    end = max(best, key=lambda k: best[k])
    path, cur = [], end
    while cur:
        path.append(cur); cur = prev[cur]
    return {"waves": w, "max_width": max(len(x) for x in w),
            "critical_path": path[::-1], "critical_path_length": best[end],
            "length_unit": "minutes" if known else "tasks (est_minutes missing on some tasks: duration UNKNOWN)"}


def parse_ts(s):
    d = datetime.fromisoformat(s.replace("Z", "+00:00"))
    return d if d.tzinfo else d.replace(tzinfo=timezone.utc)


def resume(g, now):
    now = parse_ts(now)
    res = {"ready": [], "redo": [], "stale_running": [], "retry": [], "escalate": [], "waiting": [], "unknown": []}
    st = {i: (t.get("status") or "pending") for i, t in g.tasks.items()}
    for i, s in st.items():
        if s not in STATUSES:
            res["unknown"].append(f"{i}: unrecognised status {s!r}")
    redo = set()
    for i, t in g.tasks.items():
        if st[i] != "done":
            continue
        for d in g.deps[i]:
            fin_i, fin_d = t.get("finished_at"), g.tasks[d].get("finished_at")
            if st[d] != "done":
                redo.add(i)
            elif fin_i and fin_d and parse_ts(fin_d) > parse_ts(fin_i):
                redo.add(i)
    changed = True
    while changed:
        changed = False
        for i in g.tasks:
            if st[i] == "done" and i not in redo and any(d in redo for d in g.deps[i]):
                redo.add(i); changed = True
    res["redo"] = sorted(redo)
    eff = {i: ("redo" if i in redo else st[i]) for i in g.tasks}
    for i, t in g.tasks.items():
        s = eff[i]
        if s == "running":
            to, sa = t.get("timeout_min"), t.get("started_at")
            if to is None or not sa:
                res["unknown"].append(f"{i}: running but timeout_min/started_at missing; cannot tell if it is dead")
            elif (now - parse_ts(sa)).total_seconds() / 60 > to:
                res["stale_running"].append(i)
        elif s == "failed":
            att, r = t.get("attempts", 1), t.get("retries", 0)
            if att <= r and t.get("idempotent") is True:
                res["retry"].append(i)
            else:
                res["escalate"].append(i)
        elif s in ("pending", "redo"):
            if all(eff[d] == "done" for d in g.deps[i]):
                res["ready"].append(i)
            else:
                res["waiting"].append(i)
        elif s == "blocked":
            res["escalate"].append(i)
    for k in res:
        res[k] = sorted(res[k]) if k != "unknown" else res[k]
    return res


def cost(g, budget_money=None, budget_tokens=None):
    prices = g.data.get("prices") or {}
    cur = g.data.get("currency", "UNSPECIFIED")
    rows, unknown = [], []
    tot = {"in": 0, "out": 0, "money": 0.0, "wc_in": 0, "wc_out": 0, "wc_money": 0.0}
    by_role = {}
    for i, t in g.tasks.items():
        if t.get("role") == "human":
            continue
        ti, to = t.get("est_input_tokens"), t.get("est_output_tokens")
        m = t.get("model")
        if not isinstance(ti, (int, float)) or not isinstance(to, (int, float)):
            unknown.append(f"{i}: token estimate missing")
            continue
        mult = 1 + (t.get("retries") if isinstance(t.get("retries"), int) else 0)
        tot["in"] += ti; tot["out"] += to; tot["wc_in"] += ti * mult; tot["wc_out"] += to * mult
        br = by_role.setdefault(t.get("role"), 0); by_role[t.get("role")] = br + ti + to
        p = prices.get(m) if m else None
        if not p or "input_per_mtok" not in p or "output_per_mtok" not in p:
            unknown.append(f"{i}: no user-supplied price for model {m!r}; money cost UNKNOWN")
            rows.append({"task": i, "model": m, "tokens": ti + to, "cost": None})
            continue
        c = (ti * p["input_per_mtok"] + to * p["output_per_mtok"]) / 1e6
        tot["money"] += c; tot["wc_money"] += c * mult
        rows.append({"task": i, "model": m, "tokens": ti + to, "cost": round(c, 6), "worst_case": round(c * mult, 6)})
    out = {"currency": cur, "tasks": rows, "unknown": unknown,
           "expected_tokens": tot["in"] + tot["out"], "worst_case_tokens": tot["wc_in"] + tot["wc_out"],
           "expected_cost_known_tasks": round(tot["money"], 6), "worst_case_cost_known_tasks": round(tot["wc_money"], 6),
           "lower_bound": bool(unknown), "tokens_by_role": by_role, "flags": []}
    if unknown:
        out["flags"].append("Totals are LOWER BOUNDS: tasks listed in 'unknown' are not included.")
    if budget_money is not None and out["worst_case_cost_known_tasks"] > budget_money:
        out["flags"].append(f"Worst-case cost {out['worst_case_cost_known_tasks']} exceeds money budget {budget_money}.")
    if budget_tokens is not None and out["worst_case_tokens"] > budget_tokens:
        out["flags"].append(f"Worst-case tokens {out['worst_case_tokens']} exceed token budget {budget_tokens}.")
    return out


def emit(obj, as_json, fmt):
    print(json.dumps(obj, indent=2) if as_json else fmt(obj))


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    for name in ("check", "plan", "resume", "cost"):
        p = sub.add_parser(name)
        p.add_argument("file")
        p.add_argument("--json", action="store_true")
        if name == "check":
            p.add_argument("--max-retries", type=int, default=3)
        if name == "resume":
            p.add_argument("--now", required=True)
        if name == "cost":
            p.add_argument("--budget-money", type=float)
            p.add_argument("--budget-tokens", type=int)
    a = ap.parse_args(argv)
    g = Graph(load(a.file))
    if a.cmd == "check":
        fs = check(g, a.max_retries)
        n_err = sum(1 for x in fs if x["severity"] == "ERROR")
        emit({"errors": n_err, "warnings": len(fs) - n_err, "findings": fs}, a.json,
             lambda o: "\n".join([f"{x['severity']:5} {x['code']}: {x['message']}" for x in o["findings"]]
                                 + [f"RESULT: {o['errors']} error(s), {o['warnings']} warning(s)"]))
        return 1 if n_err else 0
    if a.cmd == "plan":
        o = plan(g)
        emit(o, a.json, lambda o: json.dumps(o, indent=2))
        return 1 if "error" in o else 0
    if a.cmd == "resume":
        try:
            o = resume(g, a.now)
        except ValueError as exc:
            print(f"ERROR: bad timestamp: {exc}", file=sys.stderr)
            return 2
        emit(o, a.json, lambda o: "\n".join(f"{k}: {v}" for k, v in o.items()))
        return 0
    o = cost(g, a.budget_money, a.budget_tokens)
    emit(o, a.json, lambda o: json.dumps(o, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
