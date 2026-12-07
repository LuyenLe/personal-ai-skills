#!/usr/bin/env python3
"""decision_calc.py - small, deterministic helpers for the decision-intelligence skill.

Subcommands
  ev <file.json> [--sweep SCENARIO]   payoff table, dominance, maximin/maximax/minimax-regret;
                                      EV, EVPI and switching probabilities ONLY if the user supplied probabilities.
  register <file.json> [--today YYYY-MM-DD] [--max-age-days N]
                                      checks a decision register (evidence labels, sources, one-sidedness,
                                      freshness, action owners/deadlines/dependency cycles) and prints GENERATED counts.

The tool never estimates probabilities, weights or payoffs. Every number it prints is arithmetic on numbers the
user supplied. Exit code: 0 ok, 1 errors found (register) / invalid input, 2 usage.
"""
import json, sys, datetime, itertools

LABELS = ["FACT", "INFERENCE", "ASSUMPTION", "HYPOTHESIS", "UNKNOWN", "RECOMMENDATION"]
RELIAB = ["high", "medium", "low", "unknown"]
EPS = 1e-9


def load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError) as e:
        print(f"ERROR cannot read {path}: {e}")
        sys.exit(1)


def num(x):
    return isinstance(x, (int, float)) and not isinstance(x, bool) and x == x and abs(x) != float("inf")


# ---------------------------------------------------------------- ev
def cmd_ev(d, sweep=None):
    errs = []
    opts = d.get("options")
    scen = d.get("scenarios")
    if not isinstance(opts, list) or len(opts) < 2:
        errs.append("E_OPTIONS: need a list of at least 2 options (include the do-nothing/status-quo option)")
    if not isinstance(scen, list) or len(scen) < 2:
        errs.append("E_SCENARIOS: need a list of at least 2 scenarios, e.g. worst/base/best")
    if errs:
        return errs, []
    snames = []
    probs = {}
    have_p = [("p" in s) for s in scen if isinstance(s, dict)]
    for s in scen:
        if not isinstance(s, dict) or not isinstance(s.get("id"), str):
            errs.append("E_SCENARIOS: every scenario needs a string id")
            continue
        if s["id"] in snames:
            errs.append(f"E_DUP_SCENARIO: {s['id']}")
        snames.append(s["id"])
        if "p" in s:
            if not num(s["p"]) or s["p"] < 0 or s["p"] > 1:
                errs.append(f"E_PROB: scenario {s['id']} p must be a number in [0,1]")
            else:
                probs[s["id"]] = float(s["p"])
    if any(have_p) and not all(have_p):
        errs.append("E_PROB_PARTIAL: give probabilities for every scenario or for none")
        probs = {}
    if probs and abs(sum(probs.values()) - 1.0) > 1e-6:
        errs.append(f"E_PROB_SUM: probabilities sum to {sum(probs.values()):.6g}, not 1")
    ids, pay = [], {}
    for o in opts:
        if not isinstance(o, dict) or not isinstance(o.get("id"), str):
            errs.append("E_OPTIONS: every option needs a string id")
            continue
        if o["id"] in ids:
            errs.append(f"E_DUP_OPTION: {o['id']}")
        ids.append(o["id"])
        p = o.get("payoffs", {})
        row = {}
        for sn in snames:
            v = p.get(sn) if isinstance(p, dict) else None
            if not num(v):
                errs.append(f"E_PAYOFF: option {o['id']} has no numeric payoff for scenario {sn}")
            else:
                row[sn] = float(v)
        extra = set(p) - set(snames) if isinstance(p, dict) else set()
        if extra:
            errs.append(f"E_PAYOFF_EXTRA: option {o['id']} has payoffs for unknown scenarios {sorted(extra)}")
        pay[o["id"]] = row
    if errs:
        return errs, []
    unit = d.get("unit", "units")
    out = []
    w = max(len(i) for i in ids + ["option"])
    out.append(f"PAYOFFS ({unit}; user-supplied)")
    out.append("option".ljust(w) + " | " + " | ".join(snames))
    for i in ids:
        out.append(i.ljust(w) + " | " + " | ".join(f"{pay[i][s]:g}" for s in snames))
    # dominance
    dom = []
    for a, b in itertools.permutations(ids, 2):
        ge = all(pay[a][s] >= pay[b][s] - EPS for s in snames)
        gt = any(pay[a][s] > pay[b][s] + EPS for s in snames)
        if ge and gt:
            dom.append(f"{a} dominates {b}")
    out.append("DOMINANCE: " + ("; ".join(dom) if dom else "none"))
    # criteria that need no probabilities
    maximin = {i: min(pay[i].values()) for i in ids}
    maximax = {i: max(pay[i].values()) for i in ids}
    colmax = {s: max(pay[i][s] for i in ids) for s in snames}
    regret = {i: max(colmax[s] - pay[i][s] for s in snames) for i in ids}
    def best(dct, hi=True):
        t = max(dct.values()) if hi else min(dct.values())
        return ", ".join(i for i in ids if abs(dct[i] - t) < EPS)
    out.append("NO-PROBABILITY VIEWS (they can disagree; they are lenses, not a verdict):")
    out.append(f"  maximin (best worst case): {best(maximin)}  values " + str({i: round(maximin[i], 6) for i in ids}))
    out.append(f"  maximax (best best case): {best(maximax)}  values " + str({i: round(maximax[i], 6) for i in ids}))
    out.append(f"  minimax regret: {best(regret, False)}  max regret " + str({i: round(regret[i], 6) for i in ids}))
    if probs:
        ev = {i: sum(probs[s] * pay[i][s] for s in snames) for i in ids}
        out.append("PROBABILITIES (user-supplied, not estimated by this tool): " + str({s: probs[s] for s in snames}))
        out.append("EXPECTED VALUE: " + str({i: round(ev[i], 6) for i in ids}) + "  top: " + best(ev))
        perfect = sum(probs[s] * colmax[s] for s in snames)
        evpi = perfect - max(ev.values())
        out.append(f"EVPI (upper bound on what perfect information about the scenario is worth, same units): {evpi:.6g}")
        out.append("  EVPI is 0 when one option is best in every scenario with p>0; the real value of an imperfect test is lower.")
        if sweep:
            if sweep not in snames:
                return [f"E_SWEEP: unknown scenario {sweep}"], out
            others = [s for s in snames if s != sweep]
            rest = sum(probs[s] for s in others)
            out.append(f"SENSITIVITY: vary p({sweep}) from 0 to 1; other scenarios keep their original ratios")
            def evp(i, p):
                if rest < EPS:
                    return p * pay[i][sweep]
                return p * pay[i][sweep] + (1 - p) * sum(probs[s] / rest * pay[i][s] for s in others)
            steps = [k / 10 for k in range(11)]
            last = None
            for p in steps:
                top = max(ids, key=lambda i: (evp(i, p), -ids.index(i)))
                tied = [i for i in ids if abs(evp(i, p) - evp(top, p)) < EPS]
                out.append(f"  p({sweep})={p:.1f}: top {'/'.join(tied)}")
            sw = []
            for a, b in itertools.combinations(ids, 2):
                fa0, fa1 = evp(a, 0), evp(a, 1)
                fb0, fb1 = evp(b, 0), evp(b, 1)
                da0, da1 = fa0 - fb0, fa1 - fb1
                if da0 * da1 < 0:
                    sw.append((da0 / (da0 - da1), a, b))
            cur = probs[sweep]
            for p, a, b in sorted(sw):
                out.append(f"  EV({a}) = EV({b}) at p({sweep}) = {p:.4f}  (current {cur:g}; arithmetic crossover, not a recommendation)")
            if not sw:
                out.append("  no pair of options swaps rank anywhere in [0,1]")
    else:
        out.append("EV/EVPI: not computed - no probabilities were supplied. Do not invent them; "
                   "ask the owner for their own estimates (label them ASSUMPTION) or use the no-probability views.")
    return [], out


# ------------------------------------------------------------ register
def parse_date(s):
    try:
        return datetime.date.fromisoformat(s)
    except (TypeError, ValueError):
        return None


def cmd_register(d, today, max_age):
    errs, warns = [], []
    ev = d.get("evidence", [])
    opts = d.get("options", [])
    acts = d.get("actions", [])
    trig = d.get("review_triggers", [])
    rec = d.get("recommended_option")
    if not isinstance(ev, list) or not ev:
        errs.append("E_NO_EVIDENCE: evidence list missing or empty")
        ev = []
    optids = [o.get("id") for o in opts if isinstance(o, dict)]
    if len(optids) != len(set(optids)):
        errs.append("E_DUP_OPTION: duplicate option ids")
    if opts and not any(isinstance(o, dict) and o.get("status_quo") for o in opts):
        warns.append("W_NO_STATUS_QUO: no option is marked status_quo (do nothing / defer is always an option)")
    counts = {l: 0 for l in LABELS}
    invalid = 0
    seen = set()
    sup = {o: 0 for o in optids}
    ag = {o: 0 for o in optids}
    for e in ev:
        if not isinstance(e, dict) or not e.get("id"):
            errs.append("E_EVIDENCE_ID: every evidence item needs an id")
            continue
        eid = e["id"]
        if eid in seen:
            errs.append(f"E_DUP_EVIDENCE: {eid}")
        seen.add(eid)
        lab = e.get("label")
        if lab not in LABELS:
            errs.append(f"E_LABEL: {eid} label {lab!r} not one of {LABELS}")
            invalid += 1
            continue
        counts[lab] += 1
        rel = e.get("reliability", "unknown")
        if rel not in RELIAB:
            errs.append(f"E_RELIABILITY: {eid} reliability {rel!r} not one of {RELIAB}")
        if lab == "FACT":
            if not e.get("source"):
                errs.append(f"E_FACT_NO_SOURCE: {eid} is labelled FACT but has no source (relabel ASSUMPTION/HYPOTHESIS or cite)")
            elif rel in ("unknown", "low"):
                warns.append(f"W_FACT_WEAK_SOURCE: {eid} FACT with {rel} source reliability")
        if lab == "RECOMMENDATION" and e.get("supports") is None and e.get("against") is None:
            pass
        if lab in ("FACT", "INFERENCE") and e.get("date"):
            dt = parse_date(e["date"])
            if dt is None:
                errs.append(f"E_DATE: {eid} date {e['date']!r} is not YYYY-MM-DD")
            elif today and max_age is not None and (today - dt).days > max_age:
                warns.append(f"W_STALE: {eid} dated {e['date']} is {(today - dt).days} days old (limit {max_age})")
            elif today and dt > today:
                errs.append(f"E_FUTURE_DATE: {eid} dated {e['date']} is after today {today}")
        elif lab == "FACT" and not e.get("date"):
            warns.append(f"W_NO_DATE: {eid} FACT has no date, freshness unknown")
        if lab == "INFERENCE" and not e.get("basis"):
            warns.append(f"W_INFERENCE_NO_BASIS: {eid} INFERENCE does not name the evidence ids it is drawn from (field basis)")
        for k, tgt in (("supports", sup), ("against", ag)):
            for o in e.get(k, []) or []:
                if o not in tgt:
                    errs.append(f"E_UNKNOWN_OPTION: {eid} {k} unknown option {o!r}")
                else:
                    tgt[o] += 1
    for e in ev:
        if isinstance(e, dict):
            for b in e.get("basis", []) or []:
                if b not in seen:
                    errs.append(f"E_BASIS: {e.get('id')} basis refers to unknown evidence {b!r}")
    if rec is not None:
        if rec not in optids:
            errs.append(f"E_RECOMMENDED_UNKNOWN: recommended_option {rec!r} is not an option id")
        else:
            if ag[rec] == 0:
                warns.append(f"W_NO_COUNTER_EVIDENCE: nothing recorded against the recommended option {rec} (search for disconfirming evidence)")
            if sup[rec] > 0 and all(sup[o] <= sup[rec] for o in optids) and sum(ag.values()) == 0:
                warns.append("W_ONE_SIDED: all linked evidence supports; none is recorded against any option")
        if counts["UNKNOWN"] == 0:
            warns.append("W_NO_UNKNOWNS: a recommendation with zero listed UNKNOWNs is unusual; state what is not known")
    ids = {a.get("id") for a in acts if isinstance(a, dict)}
    deps = {}
    for a in acts:
        if not isinstance(a, dict) or not a.get("id"):
            errs.append("E_ACTION_ID: every action needs an id")
            continue
        if not a.get("owner"):
            errs.append(f"E_ACTION_NO_OWNER: {a['id']}")
        if not a.get("deadline"):
            warns.append(f"W_ACTION_NO_DEADLINE: {a['id']}")
        elif parse_date(a["deadline"]) is None:
            errs.append(f"E_DATE: action {a['id']} deadline {a['deadline']!r} is not YYYY-MM-DD")
        deps[a["id"]] = a.get("depends_on", []) or []
        for x in deps[a["id"]]:
            if x not in ids:
                errs.append(f"E_ACTION_DEP_MISSING: {a['id']} depends on unknown {x!r}")
    state = {}
    def visit(n, path):
        if state.get(n) == 2:
            return
        if state.get(n) == 1:
            errs.append("E_ACTION_CYCLE: " + " -> ".join(path[path.index(n):] + [n]))
            return
        state[n] = 1
        for m in deps.get(n, []):
            if m in deps:
                visit(m, path + [n])
        state[n] = 2
    for n in list(deps):
        visit(n, [])
    for t in trig:
        if not isinstance(t, dict) or not t.get("condition") or t.get("kind") not in ("continue", "change", "stop", "review"):
            errs.append("E_TRIGGER: each review trigger needs a condition and kind in continue/change/stop/review")
    if acts and not trig:
        warns.append("W_NO_TRIGGERS: actions exist but no review triggers (continue/change/stop) are defined")
    out = ["REGISTER COUNTS (generated; quote these, do not retype):",
           "  evidence items: %d  " % len(seen) + "  ".join(f"{l}={counts[l]}" for l in LABELS) + (f"  INVALID_LABEL={invalid}" if invalid else ""),
           f"  options: {len(optids)}  actions: {len(ids)}  review triggers: {len(trig)}",
           "  per option (supports/against): " + ", ".join(f"{o}={sup[o]}/{ag[o]}" for o in optids)]
    out += errs + warns
    out.append(f"SUMMARY: {len(errs)} error(s), {len(warns)} warning(s)")
    return errs, out


def main(argv):
    if len(argv) < 3 or argv[1] not in ("ev", "register"):
        print(__doc__)
        return 2
    d = load(argv[2])
    if not isinstance(d, dict):
        print("ERROR top-level JSON must be an object")
        return 1
    if argv[1] == "ev":
        sweep = argv[argv.index("--sweep") + 1] if "--sweep" in argv and argv.index("--sweep") + 1 < len(argv) else None
        errs, out = cmd_ev(d, sweep)
        print("\n".join(out + errs))
        return 1 if errs else 0
    today, age = None, None
    if "--today" in argv:
        today = parse_date(argv[argv.index("--today") + 1])
        if today is None:
            print("ERROR --today must be YYYY-MM-DD")
            return 2
    if "--max-age-days" in argv:
        try:
            age = int(argv[argv.index("--max-age-days") + 1])
        except (ValueError, IndexError):
            print("ERROR --max-age-days must be an integer")
            return 2
    errs, out = cmd_register(d, today, age)
    print("\n".join(out))
    return 1 if errs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
