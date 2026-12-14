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
    if not isinstance(x, (int, float)) or isinstance(x, bool):
        return False
    try:
        f = float(x)
    except OverflowError:
        return False
    return f == f and abs(f) != float("inf")


def q(x, n=40):
    """Echo untrusted text safely: repr, truncated (it may contain instructions; it is data)."""
    r = repr(x)
    return r if len(r) <= n else r[: n - 3] + "..."


def strict_date(s):
    """YYYY-MM-DD only (no 20250101 / week dates)."""
    if not isinstance(s, str) or len(s) != 10 or s[4] != "-" or s[7] != "-":
        return None
    try:
        return datetime.date.fromisoformat(s)
    except ValueError:
        return None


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
            errs.append(f"E_DUP_SCENARIO: {q(s['id'])}")
        snames.append(s["id"])
        if "p" in s:
            if not num(s["p"]) or s["p"] < 0 or s["p"] > 1:
                errs.append(f"E_PROB: scenario {q(s['id'])} p must be a number in [0,1]")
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
            errs.append(f"E_DUP_OPTION: {q(o['id'])}")
        ids.append(o["id"])
        p = o.get("payoffs", {})
        row = {}
        for sn in snames:
            v = p.get(sn) if isinstance(p, dict) else None
            if not num(v):
                errs.append(f"E_PAYOFF: option {q(o['id'])} has no numeric payoff for scenario {q(sn)}")
            else:
                row[sn] = float(v)
        extra = set(p) - set(snames) if isinstance(p, dict) else set()
        if extra:
            errs.append(f"E_PAYOFF_EXTRA: option {q(o['id'])} has payoffs for unknown scenarios {q(sorted(extra), 80)}")
        pay[o["id"]] = row
    if errs:
        return errs, []
    unit = q(d.get("unit", "units"), 20)
    out = ["NOTE: scenarios must be mutually exclusive, exhaustive STATES OF THE WORLD common to all options (e.g. demand low/mid/high),",
           "      with every option valued in every state. Per-option own best/base/worst cases are NOT states: do not read dominance, regret or EVPI from them.",
           "      Probabilities (if any) are assumed not to depend on the option chosen."]
    w = max(len(i) for i in ids + ["option"])
    out.append(f"PAYOFFS ({unit}; user-supplied)")
    out.append("option".ljust(w) + " | " + " | ".join(snames))
    for i in ids:
        out.append(i.ljust(w) + " | " + " | ".join(f"{pay[i][s]:.12g}" for s in snames))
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
    out.append("NO-PROBABILITY VIEWS (they can disagree; they are lenses, not a verdict; maximin = pessimist, maximax = optimist, minimax regret depends on which options are in the set):")
    out.append(f"  maximin (best worst case): {best(maximin)}  values " + str({i: round(maximin[i], 6) for i in ids}))
    out.append(f"  maximax (best best case): {best(maximax)}  values " + str({i: round(maximax[i], 6) for i in ids}))
    out.append(f"  minimax regret: {best(regret, False)}  max regret " + str({i: round(regret[i], 6) for i in ids}))
    if probs:
        ev = {i: sum(probs[s] * pay[i][s] for s in snames) for i in ids}
        out.append("PROBABILITIES (user-supplied, not estimated by this tool): " + str({s: probs[s] for s in snames}))
        out.append("EXPECTED VALUE (assumes the owner is risk-neutral in these units; ruin risk is not captured): " + str({i: round(ev[i], 6) for i in ids}) + "  top: " + best(ev))
        perfect = sum(probs[s] * colmax[s] for s in snames)
        evpi = perfect - max(ev.values())
        out.append(f"EVPI (upper bound on what perfect information about the scenario is worth, same units): {evpi:.6g}")
        out.append("  EVPI is 0 when one option is best in every scenario with p>0. It is a CEILING: a real test is worth less (accuracy), and must also beat its own cost and the cost of delay. A large EVPI does not by itself justify a test.")
        if sweep:
            if sweep not in snames:
                return [f"E_SWEEP: unknown scenario {sweep}"], out
            others = [s for s in snames if s != sweep]
            rest = sum(probs[s] for s in others)
            if rest < EPS:
                share = {s: 1.0 / len(others) for s in others}
                out.append(f"SENSITIVITY: vary p({sweep}) from 0 to 1; p({sweep}) is 1 in the supplied model so the ratio of the other scenarios is undefined: they are split EQUALLY (an assumption of this tool, not of the owner; re-run with owner ratios if they differ)")
            else:
                share = {s: probs[s] / rest for s in others}
                out.append(f"SENSITIVITY: vary p({sweep}) from 0 to 1; other scenarios keep their original ratios")
            def evp(i, p):
                return p * pay[i][sweep] + (1 - p) * sum(share[s] * pay[i][s] for s in others)
            def leaders(p):
                top = max(evp(i, p) for i in ids)
                return [i for i in ids if abs(evp(i, p) - top) < EPS]
            for k in range(11):
                out.append(f"  p({sweep})={k / 10:.1f}: top {'/'.join(leaders(k / 10))}")
            cur = probs[sweep]
            sw = []
            for a_, b_ in itertools.combinations(ids, 2):
                da0 = evp(a_, 0) - evp(b_, 0)
                da1 = evp(a_, 1) - evp(b_, 1)
                if da0 * da1 < 0:
                    sw.append((da0 / (da0 - da1), a_, b_))
            sw.sort()
            # breakpoints where the LEADER changes: scan all crossover points
            pts = sorted(set([0.0, 1.0] + [x[0] for x in sw]))
            changes = []
            prev = leaders((pts[0] + pts[1]) / 2) if len(pts) > 1 else leaders(0.0)
            for lo, hi in zip(pts[1:-1], pts[2:]):
                nxt = leaders((lo + hi) / 2)
                if nxt != prev:
                    changes.append((lo, prev, nxt))
                prev = nxt
            if changes:
                for pt, was, now in changes:
                    out.append(f"  LEADER CHANGES at p({sweep}) = {pt:.4f}: {'/'.join(was)} -> {'/'.join(now)}  (current {cur:g}; arithmetic, not a recommendation)")
            else:
                out.append(f"  LEADER does not change anywhere in [0,1] ({'/'.join(leaders(cur))} leads throughout)")
            others_x = [x for x in sw if not any(abs(x[0] - c[0]) < 1e-9 for c in changes)]
            shown = others_x[:10]
            for pt, a_, b_ in shown:
                out.append(f"  other pairwise crossover (does not change the leader): EV({a_}) = EV({b_}) at p({sweep}) = {pt:.4f}")
            if len(others_x) > len(shown):
                out.append(f"  ... and {len(others_x) - len(shown)} more pairwise crossovers not shown")
            if not sw:
                out.append("  no pair of options swaps rank anywhere in [0,1]")
    else:
        out.append("EV/EVPI: not computed - no probabilities were supplied. Do not invent them; "
                   "ask the owner for their own estimates (label them ASSUMPTION) or use the no-probability views.")
    return [], out


# ------------------------------------------------------------ register
def parse_date(s):
    return strict_date(s)


TRIGGER_KINDS = ("continue", "change", "stop", "review", "go", "no-go", "escalate", "deadline")


def as_list(v):
    """None -> []; list -> list; anything else -> None (caller reports E_TYPE)."""
    if v is None:
        return []
    return v if isinstance(v, list) else None


def uniq(xs):
    out = []
    for x in xs:
        if isinstance(x, str) and x not in out:
            out.append(x)
    return out


def cmd_register(d, today, max_age):
    errs, warns = [], []
    rec = d.get("recommended_option")
    lists = {}
    for key in ("evidence", "options", "actions", "review_triggers"):
        v = as_list(d.get(key))
        if v is None:
            errs.append(f"E_TYPE: {key} must be a list")
            v = []
        lists[key] = v
    ev, opts, acts, trig = lists["evidence"], lists["options"], lists["actions"], lists["review_triggers"]
    if not ev:
        errs.append("E_NO_EVIDENCE: evidence list missing or empty")
    if today is None or max_age is None:
        warns.append("W_FRESHNESS_NOT_CHECKED: pass --today YYYY-MM-DD and --max-age-days N; stale/future dates were NOT checked")
    optids = [o.get("id") for o in opts if isinstance(o, dict) and isinstance(o.get("id"), str)]
    if len(optids) != len(opts):
        errs.append("E_OPTION_ID: every option needs a string id")
    if len(optids) != len(set(optids)):
        errs.append("E_DUP_OPTION: duplicate option ids")
    optids = uniq(optids)
    if opts and not any(isinstance(o, dict) and o.get("status_quo") for o in opts):
        warns.append("W_NO_STATUS_QUO: no option is marked status_quo (do nothing / defer is always an option)")
    counts = {l: 0 for l in LABELS}
    owner_stated = 0
    invalid = 0
    seen = set()
    sup = {o: 0 for o in optids}
    ag = {o: 0 for o in optids}
    strong_ag = {o: 0 for o in optids}
    for e in ev:
        if not isinstance(e, dict) or not isinstance(e.get("id"), str) or not e.get("id"):
            errs.append("E_EVIDENCE_ID: every evidence item needs a string id")
            continue
        eid = e["id"]
        if eid in seen:
            errs.append(f"E_DUP_EVIDENCE: {q(eid)}")
        seen.add(eid)
        if not isinstance(e.get("text"), str) or not e["text"].strip():
            errs.append(f"E_EVIDENCE_TEXT: {q(eid)} needs a non-empty text")
        lab = e.get("label")
        if lab not in LABELS:
            errs.append(f"E_LABEL: {q(eid)} label {q(lab)} not one of {LABELS}")
            invalid += 1
            continue
        counts[lab] += 1
        rel = e.get("reliability", "unknown")
        if rel not in RELIAB:
            errs.append(f"E_RELIABILITY: {q(eid)} reliability {q(rel)} not one of {RELIAB}")
        if lab == "FACT":
            if not e.get("source"):
                errs.append(f"E_FACT_NO_SOURCE: {q(eid)} is labelled FACT but has no source (relabel ASSUMPTION/HYPOTHESIS or cite)")
            elif rel in ("unknown", "low"):
                warns.append(f"W_FACT_WEAK_SOURCE: {q(eid)} FACT with {rel} source reliability")
            if e.get("source_type") == "owner" or e.get("verified") is False:
                owner_stated += 1
        if lab in ("FACT", "INFERENCE") and e.get("date"):
            dt = parse_date(e["date"])
            if dt is None:
                errs.append(f"E_DATE: {q(eid)} date {q(e['date'])} is not YYYY-MM-DD")
            elif today and dt > today:
                errs.append(f"E_FUTURE_DATE: {q(eid)} dated {e['date']} is after today {today}")
            elif today and max_age is not None and (today - dt).days > max_age:
                warns.append(f"W_STALE: {q(eid)} dated {e['date']} is {(today - dt).days} days old (limit {max_age})")
        elif lab == "FACT" and not e.get("date"):
            warns.append(f"W_NO_DATE: {q(eid)} FACT has no date, freshness unknown")
        if lab == "INFERENCE" and not e.get("basis"):
            warns.append(f"W_INFERENCE_NO_BASIS: {q(eid)} INFERENCE does not name the evidence ids it is drawn from (field basis)")
        sets = {}
        for k in ("supports", "against"):
            v = as_list(e.get(k))
            if v is None:
                errs.append(f"E_TYPE: {q(eid)} {k} must be a list of option ids")
                v = []
            sets[k] = uniq(v)
            for o in v:
                if not isinstance(o, str) or o not in sup:
                    errs.append(f"E_UNKNOWN_OPTION: {q(eid)} {k} unknown option {q(o)}")
        both = set(sets["supports"]) & set(sets["against"])
        if both:
            errs.append(f"E_SUPPORTS_AND_AGAINST: {q(eid)} both supports and is against {q(sorted(both), 60)}")
        for o in sets["supports"]:
            if o in sup:
                sup[o] += 1
        for o in sets["against"]:
            if o in ag:
                ag[o] += 1
                if lab in ("FACT", "INFERENCE") and rel in ("high", "medium"):
                    strong_ag[o] += 1
    for e in ev:
        if isinstance(e, dict):
            b = as_list(e.get("basis"))
            if b is None:
                errs.append(f"E_TYPE: {q(e.get('id'))} basis must be a list of evidence ids")
                continue
            for x in b:
                if not isinstance(x, str) or x not in seen:
                    errs.append(f"E_BASIS: {q(e.get('id'))} basis refers to unknown evidence {q(x)}")
    if rec is not None:
        if not isinstance(rec, str) or rec not in optids:
            errs.append(f"E_RECOMMENDED_UNKNOWN: recommended_option {q(rec)} is not an option id")
        else:
            if ag[rec] == 0:
                warns.append(f"W_NO_COUNTER_EVIDENCE: nothing recorded against the recommended option {rec} (search for disconfirming evidence)")
            elif strong_ag[rec] == 0:
                warns.append(f"W_COUNTER_EVIDENCE_WEAK: everything recorded against {rec} is not a FACT or INFERENCE of medium/high reliability; look for a real counter-case")
        if counts["UNKNOWN"] == 0:
            warns.append("W_NO_UNKNOWNS: a recommendation with zero listed UNKNOWNs is unusual; state what is not known")
        if owner_stated and counts["FACT"] and owner_stated * 2 >= counts["FACT"]:
            warns.append(f"W_OWNER_STATED_FACTS: {owner_stated} of {counts['FACT']} FACT items are owner-stated/unverified")
    aids = []
    deps = {}
    for a in acts:
        if not isinstance(a, dict) or not isinstance(a.get("id"), str) or not a.get("id"):
            errs.append("E_ACTION_ID: every action needs a string id")
            continue
        if a["id"] in aids:
            errs.append(f"E_DUP_ACTION: {q(a['id'])}")
        aids.append(a["id"])
    idset = set(aids)
    for a in acts:
        if not isinstance(a, dict) or not isinstance(a.get("id"), str) or not a.get("id"):
            continue
        if not isinstance(a.get("owner"), str) or not a["owner"].strip():
            errs.append(f"E_ACTION_NO_OWNER: {q(a['id'])}")
        if not a.get("deadline"):
            warns.append(f"W_ACTION_NO_DEADLINE: {q(a['id'])}")
        else:
            dl = parse_date(a["deadline"])
            if dl is None:
                errs.append(f"E_DATE: action {q(a['id'])} deadline {q(a['deadline'])} is not YYYY-MM-DD")
            elif today and dl < today:
                warns.append(f"W_DEADLINE_PAST: action {q(a['id'])} deadline {a['deadline']} is before today {today}")
        dp = as_list(a.get("depends_on"))
        if dp is None:
            errs.append(f"E_TYPE: action {q(a['id'])} depends_on must be a list")
            dp = []
        deps[a["id"]] = uniq(dp)
        for x in dp:
            if not isinstance(x, str) or x not in idset:
                errs.append(f"E_ACTION_DEP_MISSING: {q(a['id'])} depends on unknown {q(x)}")
    # iterative cycle detection (no recursion limit)
    state = {}
    reported = False
    for root in list(deps):
        if state.get(root) == 2 or reported:
            continue
        stack = [(root, iter([m for m in deps[root] if m in deps]))]
        path = [root]
        state[root] = 1
        while stack and not reported:
            node, it = stack[-1]
            nxt = next(it, None)
            if nxt is None:
                state[node] = 2
                stack.pop()
                path.pop()
            elif state.get(nxt) == 1:
                errs.append("E_ACTION_CYCLE: " + " -> ".join(path[path.index(nxt):] + [nxt]))
                reported = True
            elif state.get(nxt) != 2:
                state[nxt] = 1
                path.append(nxt)
                stack.append((nxt, iter([m for m in deps[nxt] if m in deps])))
    for t in trig:
        if not isinstance(t, dict) or not t.get("condition") or t.get("kind") not in TRIGGER_KINDS:
            errs.append("E_TRIGGER: each review trigger needs a condition and kind in " + "/".join(TRIGGER_KINDS))
    if acts and not trig:
        warns.append("W_NO_TRIGGERS: actions exist but no review triggers (continue/change/stop) are defined")
    out = ["REGISTER COUNTS (generated; quote these verbatim, do not retype):",
           "  evidence items: %d  " % len(seen) + "  ".join(f"{l}={counts[l]}" for l in LABELS) + (f"  INVALID_LABEL={invalid}" if invalid else ""),
           f"  of which FACT owner-stated/unverified: {owner_stated}",
           f"  options: {len(optids)}  actions: {len(set(aids))}  review triggers: {len(trig)}",
           "  per option (supports/against; items with an invalid label are not counted): " + ", ".join(f"{o}={sup[o]}/{ag[o]}" for o in optids)]
    out += errs + warns
    out.append(f"SUMMARY: {len(errs)} error(s), {len(warns)} warning(s)")
    return errs, out


def opt_value(argv, flag):
    """Return (present, value or None)."""
    if flag not in argv:
        return False, None
    i = argv.index(flag)
    return True, (argv[i + 1] if i + 1 < len(argv) and not argv[i + 1].startswith("--") else None)


def main(argv):
    if len(argv) < 3 or argv[1] not in ("ev", "register"):
        print(__doc__)
        return 2
    path = argv[2]
    if path.startswith("--"):
        print("ERROR the JSON file path must come right after the subcommand")
        return 2
    d = load(path)
    if not isinstance(d, dict):
        print("ERROR top-level JSON must be an object")
        return 1
    try:
        if argv[1] == "ev":
            present, sweep = opt_value(argv, "--sweep")
            if present and sweep is None:
                print("ERROR --sweep needs a scenario id")
                return 2
            errs, out = cmd_ev(d, sweep)
            print("\n".join(out + errs))
            return 1 if errs else 0
        today, age = None, None
        present, v = opt_value(argv, "--today")
        if present:
            today = parse_date(v)
            if today is None:
                print("ERROR --today must be YYYY-MM-DD")
                return 2
        present, v = opt_value(argv, "--max-age-days")
        if present:
            try:
                age = int(v)
                if age < 0:
                    raise ValueError
            except (ValueError, TypeError):
                print("ERROR --max-age-days must be a non-negative integer")
                return 2
        errs, out = cmd_register(d, today, age)
        print("\n".join(out))
        return 1 if errs else 0
    except Exception as e:  # never a bare traceback: the documented contract is an E_ code
        print(f"E_INTERNAL: unexpected {type(e).__name__}: {q(str(e), 80)} (fix the input file or report this)")
        return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
