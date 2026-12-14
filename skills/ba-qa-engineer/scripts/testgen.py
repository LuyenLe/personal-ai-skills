#!/usr/bin/env python3
"""Test-design generators with built-in verification (stdlib only). Prints JSON.

  bva  --min A [--max B] [--step S] [--three-point] [--min-exclusive] [--max-exclusive]
  pairwise --params "OS=Win,Mac;Browser=Chrome,Firefox" [--exclude "OS=Mac&Browser=IE" ...] [--seed N]
  decision-table --conditions "Member,Over100" --rule "T,T=free" --rule "T,F=none" ...   (values T / F / * = don't care (also "-", but a rule starting with "-" must be passed as --rule=...))
  state-transitions --states A,B,C --initial A [--terminal C] --transition "A->B:pay" ...

These produce INPUTS and structure only. Expected results come from the requirements; the tools never invent them.
"""
import argparse, itertools, json, random, sys, time
from collections import deque
from decimal import Decimal, InvalidOperation


def die(msg):
    print(json.dumps({"error": msg}))
    sys.exit(2)


# ---------------------------------------------------------------- BVA
def cmd_bva(a):
    try:
        lo = Decimal(a.min) if a.min is not None else None
        hi = Decimal(a.max) if a.max is not None else None
        st = Decimal(a.step)
    except InvalidOperation:
        die("min/max/step must be numbers")
    for v in (lo, hi, st):
        if v is not None and (not v.is_finite() or abs(v) > Decimal("1e15")):
            die("min/max/step must be finite numbers with magnitude <= 1e15")
    if lo is None and hi is None:
        die("give --min and/or --max")
    if st <= 0:
        die("--step must be > 0 (the smallest meaningful increment: 1 for integers, 0.01 for money)")
    if lo is not None and hi is not None and lo > hi:
        die("min > max: the requirement itself is contradictory; report it as a requirement defect")
    lo_x, hi_x = bool(a.min_exclusive), bool(a.max_exclusive)  # "greater than" / "less than" requirements
    if lo is not None and lo_x:
        lo = lo + st  # first VALID value of an exclusive lower bound
    if hi is not None and hi_x:
        hi = hi - st
    if lo is not None and hi is not None and lo > hi:
        die("the (exclusive) bounds leave no valid value at this step: the requirement is contradictory or the step is too coarse")
    pts = []

    def add(v, label, valid):
        pts.append({"value": str(v), "label": label, "class": "valid" if valid else "invalid"})

    if lo is not None:
        add(lo - st, "min-1step", False); add(lo, "min", True)
        if a.three_point:
            add(lo + st, "min+1step", hi is None or lo + st <= hi)
    if hi is not None:
        if a.three_point:
            add(hi - st, "max-1step", lo is None or hi - st >= lo)
        add(hi, "max", True); add(hi + st, "max+1step", False)
    seen, out = set(), []
    for p in pts:  # drop duplicates when the range is tiny
        k = p["value"]
        if k in seen:
            continue
        seen.add(k)
        out.append(p)
    print(json.dumps({"range": {"min": a.min, "max": a.max, "step": a.step, "min_exclusive": lo_x, "max_exclusive": hi_x},
                      "points": out, "mode": "3-point" if a.three_point else "2-point",
                      "notes": ["Bounds are INCLUSIVE unless --min-exclusive/--max-exclusive is given; confirm which applies in the requirement (a '<' vs '<=' ambiguity is itself a finding).",
                                "Also test: equivalence-class representative inside the range, empty/null, wrong type, and the next-larger magnitude (overflow) if relevant.",
                                "Step = smallest meaningful increment of the field; UNKNOWN precision (e.g. money) must be confirmed."]}, indent=1))


# ---------------------------------------------------------------- pairwise
def parse_params(s):
    params = []
    for chunk in s.split(";"):
        if not chunk.strip():
            continue
        if "=" not in chunk:
            die(f"bad parameter '{chunk}' (use Name=v1,v2)")
        n, vs = chunk.split("=", 1)
        vals = [v.strip() for v in vs.split(",") if v.strip()]
        if len(vals) < 1:
            die(f"parameter {n} has no values")
        if len(set(vals)) != len(vals):
            die(f"parameter {n} has duplicate values")
        params.append((n.strip(), vals))
    if len(params) < 2:
        die("need at least 2 parameters")
    if len({n for n, _ in params}) != len(params):
        die("duplicate parameter names")
    return params


def parse_exclusions(items, params):
    names = dict(params)
    ex = []
    for it in items or []:
        d = {}
        for part in it.split("&"):
            if "=" not in part:
                die(f"bad exclusion '{it}'")
            k, v = [x.strip() for x in part.split("=", 1)]
            if k not in names or v not in names[k]:
                die(f"exclusion '{it}' references unknown parameter/value {k}={v}")
            if k in d:
                die(f"exclusion '{it}' repeats parameter {k}: use one value per parameter (add a second --exclude for the other value)")
            d[k] = v
        ex.append(d)
    return ex


def cmd_pairwise(a):
    params = parse_params(a.params)
    ex = parse_exclusions(a.exclude, params)
    names = [n for n, _ in params]
    vals = [v for _, v in params]
    k = len(params)
    total = 1
    for v in vals:
        total *= len(v)
    if k > 40 or sum(len(x) for x in vals) > 400:
        die("too large for this tool (max 40 parameters / 400 values in total): split the model or group parameters")
    t0 = time.time()
    valid = lambda combo: not any(all(combo[names.index(n)] == v for n, v in e.items()) for e in ex)
    pairs_of = lambda combo: [(i, combo[i], j, combo[j]) for i in range(k) for j in range(i + 1, k)]
    all_pairs = {(i, vi, j, vj) for i in range(k) for j in range(i + 1, k) for vi in vals[i] for vj in vals[j]}
    rng = random.Random(a.seed)
    exhaustive = total <= 50000
    if exhaustive:
        cands = [c for c in itertools.product(*vals) if valid(c)]
        feasible = {p for c in cands for p in pairs_of(c)}
        cand_pairs = [frozenset(pairs_of(c)) for c in cands]
    else:
        feasible = {p for p in all_pairs if not any(
            all((names.index(n) == p[0] and v == p[1]) or (names.index(n) == p[2] and v == p[3]) for n, v in e.items()) for e in ex)}
    infeasible = all_pairs - feasible
    uncovered = set(feasible)
    tests = []
    while uncovered:
        if time.time() - t0 > a.max_seconds:
            die(f"time budget of {a.max_seconds}s exceeded: reduce parameters/values or raise --max-seconds")
        if exhaustive:
            best, bi = -1, None
            for i, cp in enumerate(cand_pairs):
                s = len(cp & uncovered)
                if s > best:
                    best, bi = s, i
            chosen, newp = cands[bi], cand_pairs[bi]
        else:
            target = min(uncovered)
            chosen = None
            for _ in range(2000):
                c = [rng.choice(v) for v in vals]
                c[target[0]], c[target[2]] = target[1], target[3]
                if valid(c):
                    if chosen is None or len(set(pairs_of(c)) & uncovered) > len(set(pairs_of(chosen)) & uncovered):
                        chosen = tuple(c)
                        if len(set(pairs_of(c)) & uncovered) >= max(2, k):
                            break
            if chosen is None:
                uncovered.discard(target)
                infeasible.add(target)
                continue
            newp = frozenset(pairs_of(chosen))
        tests.append(chosen)
        uncovered -= newp
    feasible = feasible - infeasible  # pairs discovered infeasible while sampling are no longer required
    # verification recomputed from the raw tests only (does not reuse generator state)
    got = {(i, c[i], j, c[j]) for c in tests for i, j in itertools.combinations(range(k), 2)}
    bad_rows = [c for c in tests if any(all(c[names.index(n)] == v for n, v in e.items()) for e in ex)]
    if not tests:
        die("the exclusions leave NO valid combination: nothing to test (check --exclude)")
    never = sorted(f"{n}={v}" for i, (n, vals) in enumerate(params) for v in vals if not any(c[i] == v for c in tests))
    ok = feasible <= got and not bad_rows
    print(json.dumps({
        "values_never_tested_due_to_exclusions": never,
        "parameters": {n: v for n, v in params}, "exclusions": ex,
        "exhaustive_combinations": total, "generated_tests": len(tests),
        "required_pairs": len(feasible), "covered_pairs": len(feasible & got), "infeasible_pairs_due_to_exclusions": len(infeasible),
        "values_with_special_chars_note": "values must not contain = & , ;",
        "verified_all_feasible_pairs_covered": ok, "mode": "exact-candidates" if exhaustive else "seeded-sampling (feasibility only checked per pair)",
        "tests": [{"id": f"PW-{i+1:02d}", **{n: c[j] for j, n in enumerate(names)}} for i, c in enumerate(tests)],
        "notes": ["2-way (pairwise) only: three-way interaction defects can be missed (empirical finding: most failures involve few factors, not a guarantee).",
                  "Values should be equivalence-class representatives chosen BEFORE running this; add boundary values and negative cases separately.",
                  "Expected results are NOT generated; derive them from the requirement for each row.",
                  "Exclusions must come from a documented rule; an invented constraint hides coverage."]}, indent=1))


# ---------------------------------------------------------------- decision table
def cmd_dt(a):
    conds = [c.strip() for c in a.conditions.split(",") if c.strip()]
    if len(set(conds)) != len(conds):
        die("duplicate condition names")
    n = len(conds)
    if n < 1 or n > 14:
        die("1..14 conditions supported")
    rules = []
    for r in a.rule:
        if "=" not in r:
            die(f"bad rule '{r}' (use T,F,-=action)")
        lhs, act = r.split("=", 1)  # first '=' separates the pattern; the action may itself contain '='
        if not act.strip():
            die(f"rule '{r}' has an empty action: an undefined outcome is a gap, not a rule")
        pat = ["-" if x.strip() == "*" else x.strip().upper() for x in lhs.split(",")]
        if len(pat) != n or any(x not in ("T", "F", "-") for x in pat):
            die(f"rule '{r}': need {n} entries of T/F/* ")
        rules.append((pat, act.strip()))
    rows, summ = [], {"covered": 0, "uncovered": 0, "conflict": 0}
    for combo in itertools.product("TF", repeat=n):
        m = [i for i, (p, _) in enumerate(rules) if all(x == "-" or x == y for x, y in zip(p, combo))]
        acts = sorted({rules[i][1].strip().lower() for i in m})
        state = "UNCOVERED" if not m else ("CONFLICT" if len(acts) > 1 else "COVERED")
        summ[state.lower()] += 1
        rows.append({"conditions": dict(zip(conds, combo)), "rules": [i + 1 for i in m], "actions": acts, "state": state,
                     **({"redundant_overlap": True} if state == "COVERED" and len(m) > 1 else {})})
    print(json.dumps({"conditions": conds, "rules": [{"n": i + 1, "pattern": p, "action": s} for i, (p, s) in enumerate(rules)],
                      "combinations": 2 ** n, "summary": summ, "table": rows,
                      "notes": ["UNCOVERED = the requirement does not define the outcome: raise it as a requirement gap, do not guess.",
                                "CONFLICT = two rules give different actions for the same situation: raise it as a requirement contradiction.",
                                "Boolean conditions only; split multi-valued inputs with equivalence partitioning first."]}, indent=1))


# ---------------------------------------------------------------- state transitions
def cmd_st(a):
    states = [s.strip() for s in a.states.split(",") if s.strip()]
    if a.initial not in states:
        die("--initial must be one of --states")
    terminal = [s.strip() for s in (a.terminal or "").split(",") if s.strip()]
    for t in terminal:
        if t not in states:
            die(f"terminal state {t} not in --states")
    trans = []
    for t in a.transition:
        try:
            lhs, ev = t.replace("\u2192", "->").split(":", 1)
            s, d = [x.strip() for x in lhs.split("->")]
        except ValueError:
            die(f"bad transition '{t}' (use A->B:event)")
        if s not in states or d not in states:
            die(f"transition '{t}' uses unknown state")
        trans.append((s, ev.strip(), d))
    if len(set(states)) != len(states):
        die("duplicate state names in --states")
    if len(set(trans)) != len(trans):
        die("duplicate --transition entries")
    events = sorted({e for _, e, _ in trans})
    defined = {}
    for s, e, d in trans:
        defined.setdefault((s, e), []).append(d)
    nondet = [{"state": s, "event": e, "targets": v} for (s, e), v in defined.items() if len(set(v)) > 1]
    invalid = [{"state": s, "event": e, "expected": "rejected / no state change (confirm in requirement)"} for s in states for e in events if (s, e) not in defined]
    # reachability + shortest paths
    adj = {}
    for s, e, d in trans:
        adj.setdefault(s, []).append((e, d))
    prev, q = {a.initial: None}, deque([a.initial])
    while q:
        x = q.popleft()
        for e, d in adj.get(x, []):
            if d not in prev:
                prev[d] = (x, e)
                q.append(d)

    def path_to(s):
        p = []
        while prev[s] is not None:
            x, e = prev[s]
            p.append((x, e, s))
            s = x
        return list(reversed(p))

    seqs = []
    for s, e, d in trans:
        if s in prev:
            seqs.append(path_to(s) + [(s, e, d)])
    seqs = [sq for sq in seqs if not any(o is not sq and len(o) > len(sq) and o[:len(sq)] == sq for o in seqs)]
    uniq = []
    for sq in seqs:
        if sq not in uniq:
            uniq.append(sq)
    print(json.dumps({
        "states": states, "initial": a.initial, "terminal": terminal, "events": events,
        "unreachable_states": [s for s in states if s not in prev],
        "dead_end_states_not_declared_terminal": [s for s in states if not adj.get(s) and s not in terminal],
        "terminal_states_with_outgoing": [s for s in terminal if adj.get(s)],
        "nondeterministic_transitions": nondet,
        "valid_transitions": len(trans),
        "transitions_from_unreachable_states_not_covered": [f"{s} --{e}--> {d}" for s, e, d in trans if s not in prev],
        "valid_path_tests": [{"id": f"ST-{i+1:02d}", "steps": [f"{s} --{e}--> {d}" for s, e, d in sq]} for i, sq in enumerate(uniq)],
        "invalid_event_in_state_tests": [{"id": f"STN-{i+1:02d}", **x} for i, x in enumerate(invalid)],
        "notes": ["Valid-path tests achieve all-transitions (0-switch) coverage of the REACHABLE part of the DECLARED model only (see transitions_from_unreachable_states_not_covered); 1-switch (sequence) defects need extra sequences.",
                  "Guards/conditions on transitions are not modelled here; add them as separate decision-table cases.",
                  "Each invalid (state,event) pair needs the requirement's expected behaviour; absence of a statement is a requirement gap."]}, indent=1))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("bva"); b.add_argument("--min"); b.add_argument("--max"); b.add_argument("--step", default="1"); b.add_argument("--three-point", action="store_true"); b.add_argument("--min-exclusive", action="store_true"); b.add_argument("--max-exclusive", action="store_true")
    w = sp.add_parser("pairwise"); w.add_argument("--params", required=True); w.add_argument("--exclude", action="append"); w.add_argument("--seed", type=int, default=1); w.add_argument("--max-seconds", type=float, default=30)
    d = sp.add_parser("decision-table"); d.add_argument("--conditions", required=True); d.add_argument("--rule", action="append", default=[])
    s = sp.add_parser("state-transitions"); s.add_argument("--states", required=True); s.add_argument("--initial", required=True); s.add_argument("--terminal"); s.add_argument("--transition", action="append", default=[])
    a = p.parse_args()
    {"bva": cmd_bva, "pairwise": cmd_pairwise, "decision-table": cmd_dt, "state-transitions": cmd_st}[a.cmd](a)


if __name__ == "__main__":
    main()
