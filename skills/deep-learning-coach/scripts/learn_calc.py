#!/usr/bin/env python3
"""learn_calc.py - deterministic arithmetic and checks for the deep-learning-coach skill.

Subcommands (all read JSON; stdout lines are meant to be quoted verbatim):
  graph FILE                       validate a prerequisite graph, print learning order, hours per tier
  plan FILE --hours-per-week H --weeks W [--include MUST,SHOULD] [--buffer 0.2]
                                   check the plan against the time budget, week each lesson finishes
  schedule FILE --today YYYY-MM-DD spaced-repetition due dates from a review history (default ladder 1,3,7,14,30 days)
  mastery FILE [--min-items 3] [--retention-days 7]
                                   mastery evidence from an attempt log, misconception tally, next difficulty
  rubric FILE [--pass PCT]         weighted rubric score

Exit code 2 on any E_ line (invalid input); 0 otherwise. Standard library only.
Line prefixes: NOTE, ASSUMPTION, UNKNOWN, W_ (warning), E_ (error).
"""
import argparse
import json
import math
import sys
from datetime import date, timedelta

TIERS = ("MUST", "SHOULD", "COULD")
LEVELS = ("know", "understand", "apply", "master")
KINDS = ("recall", "apply", "transfer")
errors = []


def out(line):
    print(line)


def err(code, msg):
    errors.append(code)
    out("E_%s %s" % (code, msg))


def fmt(x):
    if isinstance(x, float) and x == int(x):
        return "%d" % int(x)
    if isinstance(x, float):
        return ("%.2f" % x).rstrip("0").rstrip(".")
    return str(x)


def load(path):
    try:
        with open(path, "r", encoding="utf-8-sig") as f:
            return json.load(f)
    except FileNotFoundError:
        err("NO_FILE", "file not found: %s" % path)
    except json.JSONDecodeError as e:
        err("BAD_JSON", "%s: %s" % (path, e))
    return None


def is_num(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and math.isfinite(v)


def parse_date(s, ctx):
    try:
        return date.fromisoformat(s)
    except (TypeError, ValueError):
        err("BAD_DATE", "%s: %r is not YYYY-MM-DD" % (ctx, s))
        return None


# ---------------------------------------------------------------- graph
def read_graph(data):
    """Return (nodes list, by_id) or (None, None) after printing E_ lines."""
    if not isinstance(data, dict) or not isinstance(data.get("nodes"), list) or not data["nodes"]:
        err("BAD_TYPE", "top level must be an object with a non-empty 'nodes' list")
        return None, None
    nodes, by_id, seen = [], {}, set()
    for i, n in enumerate(data["nodes"]):
        if not isinstance(n, dict) or not isinstance(n.get("id"), str) or not n["id"]:
            err("BAD_NODE", "node #%d has no string id" % (i + 1))
            continue
        nid = n["id"]
        if nid in seen:
            err("DUP_ID", "id %s appears more than once" % nid)
            continue
        seen.add(nid)
        tier = n.get("tier")
        if tier not in TIERS:
            err("BAD_TIER", "%s: tier must be one of MUST, SHOULD, COULD (got %r)" % (nid, tier))
        lvl = n.get("level")
        if lvl is not None and lvl not in LEVELS:
            err("BAD_LEVEL", "%s: level must be one of know, understand, apply, master (got %r)" % (nid, lvl))
        h = n.get("hours")
        if h is not None and (not is_num(h) or h < 0):
            err("BAD_HOURS", "%s: hours must be a non-negative number or omitted (got %r)" % (nid, h))
        pre = n.get("prereqs", [])
        if not isinstance(pre, list) or not all(isinstance(p, str) for p in pre):
            err("BAD_PREREQS", "%s: prereqs must be a list of ids" % nid)
            pre = []
        node = {"id": nid, "title": n.get("title", ""), "tier": tier, "level": lvl,
                "hours": h if is_num(h) else None, "prereqs": list(pre)}
        nodes.append(node)
        by_id[nid] = node
    for n in nodes:
        for p in n["prereqs"]:
            if p == n["id"]:
                err("SELF_PREREQ", "%s lists itself as a prerequisite" % n["id"])
            elif p not in by_id:
                err("UNKNOWN_PREREQ", "%s requires %s, which is not a node id" % (n["id"], p))
    return nodes, by_id


def find_cycle(nodes, by_id):
    color = {n["id"]: 0 for n in nodes}
    stack = []

    def dfs(u):
        color[u] = 1
        stack.append(u)
        for p in by_id[u]["prereqs"]:
            if p not in by_id or p == u:
                continue
            if color[p] == 1:
                return stack[stack.index(p):] + [p]
            if color[p] == 0:
                c = dfs(p)
                if c:
                    return c
        stack.pop()
        color[u] = 2
        return None

    for n in nodes:
        if color[n["id"]] == 0:
            c = dfs(n["id"])
            if c:
                return c
    return None


def topo(nodes, by_id):
    """Kahn's algorithm; among ready nodes MUST before SHOULD before COULD, then input order. Assumes no cycle / unknown ids."""
    indeg = {n["id"]: len([p for p in n["prereqs"] if p in by_id and p != n["id"]]) for n in nodes}
    done, order = set(), []
    while len(order) < len(nodes):
        ready = [n for n in nodes if n["id"] not in done and indeg[n["id"]] == 0]
        if not ready:
            return None
        rank = {"MUST": 0, "SHOULD": 1, "COULD": 2}
        pick = min(ready, key=lambda n: rank.get(n["tier"], 3))  # min() keeps the first of equals: input order breaks ties
        order.append(pick["id"])
        done.add(pick["id"])
        for n in nodes:
            if pick["id"] in n["prereqs"] and n["id"] not in done:
                indeg[n["id"]] -= 1
    return order


def depths(order, by_id):
    d = {}
    for nid in order:
        d[nid] = 1 + max([d[p] for p in by_id[nid]["prereqs"]] or [-1])
        d[nid] = max(d[nid], 0)
    return d


def cmd_graph(a):
    data = load(a.file)
    if data is None:
        return
    nodes, by_id = read_graph(data)
    if nodes is None:
        return
    cyc = find_cycle(nodes, by_id)
    if cyc:
        err("CYCLE", " -> ".join(cyc))
    counts = {t: len([n for n in nodes if n["tier"] == t]) for t in TIERS}
    out("NODES %d (MUST %d, SHOULD %d, COULD %d)" % (len(nodes), counts["MUST"], counts["SHOULD"], counts["COULD"]))
    unknown_h = [n["id"] for n in nodes if n["hours"] is None]
    hrs = {t: sum(n["hours"] or 0 for n in nodes if n["tier"] == t) for t in TIERS}
    out("HOURS MUST %s | SHOULD %s | COULD %s | ALL %s" % (
        fmt(float(hrs["MUST"])), fmt(float(hrs["SHOULD"])), fmt(float(hrs["COULD"])), fmt(float(sum(hrs.values())))))
    if unknown_h:
        out("UNKNOWN hours for %d node(s): %s (totals above exclude them)" % (len(unknown_h), ", ".join(unknown_h)))
    for n in nodes:
        for p in n["prereqs"]:
            if p in by_id and p != n["id"]:
                rank = {"MUST": 0, "SHOULD": 1, "COULD": 2}
                if n["tier"] in rank and by_id[p]["tier"] in rank and rank[by_id[p]["tier"]] > rank[n["tier"]]:
                    out("W_TIER_INVERSION %s (%s) requires %s (%s): the lower tier cannot be skipped without breaking %s"
                        % (n["id"], n["tier"], p, by_id[p]["tier"], n["id"]))
    if errors:
        out("NOTE no learning order printed because the graph has E_ lines")
        return
    order = topo(nodes, by_id)
    d = depths(order, by_id)
    out("ORDER " + " > ".join(order))
    out("DEPTH " + " ".join("%s=%d" % (i, d[i]) for i in order))
    out("NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one")


# ---------------------------------------------------------------- plan
def cmd_plan(a):
    data = load(a.file)
    if data is None:
        return
    nodes, by_id = read_graph(data)
    if nodes is None:
        return
    if find_cycle(nodes, by_id):
        err("CYCLE", " -> ".join(find_cycle(nodes, by_id)))
    if not (is_num(a.hours_per_week) and a.hours_per_week > 0):
        err("BAD_HOURS", "--hours-per-week must be a positive number")
    if not (is_num(a.weeks) and a.weeks > 0):
        err("BAD_WEEKS", "--weeks must be a positive number")
    if not (is_num(a.buffer) and 0 <= a.buffer < 1):
        err("BAD_BUFFER", "--buffer must be in [0, 1)")
    if not (isinstance(a.retention_days, int) and a.retention_days >= 0):
        err("BAD_LIMIT", "--retention-days must be an integer >= 0")
    inc = [t.strip().upper() for t in a.include.split(",") if t.strip()]
    if not inc or any(t not in TIERS for t in inc):
        err("BAD_TIER", "--include must be a comma list of MUST, SHOULD, COULD")
    if errors:
        out("NOTE no plan printed because of E_ lines")
        return
    order = topo(nodes, by_id)
    chosen = [by_id[i] for i in order if by_id[i]["tier"] in inc]
    for n in chosen:
        for p in n["prereqs"]:
            if by_id[p]["tier"] not in inc:
                out("W_PREREQ_EXCLUDED %s requires %s (%s), which is not in --include %s"
                    % (n["id"], p, by_id[p]["tier"], ",".join(inc)))
    cap = a.hours_per_week * a.weeks * (1 - a.buffer)
    out("ASSUMPTION capacity = %s h/week x %s weeks x (1 - buffer %s) = %s h; every planned hour is actually studied"
        % (fmt(float(a.hours_per_week)), fmt(float(a.weeks)), fmt(float(a.buffer)), fmt(round(cap, 4))))
    unk = [n["id"] for n in chosen if n["hours"] is None]
    need = sum(n["hours"] or 0 for n in chosen)
    out("INCLUDED %s: %d lessons, %s h required" % (",".join(inc), len(chosen), fmt(float(need))))
    if unk:
        out("UNKNOWN hours for %s: the requirement above excludes them" % ", ".join(unk))
    eff_week = a.hours_per_week * (1 - a.buffer)
    cum = 0.0
    ret_weeks = int(math.ceil(a.retention_days / 7.0 - 1e-9))
    last_check = 0
    for n in chosen:
        if n["hours"] is None:
            out("  %s (%s) hours UNKNOWN" % (n["id"], n["tier"]))
            continue
        cum += n["hours"]
        wk = int(math.ceil(cum / eff_week - 1e-9)) if cum > 0 else 0
        out("  %s (%s) %s h, cumulative %s h, finishes in week %d, earliest retention check week %d"
            % (n["id"], n["tier"], fmt(float(n["hours"])), fmt(float(cum)), wk, wk + ret_weeks))
        last_check = max(last_check, wk + ret_weeks)
    if need <= cap + 1e-9:
        out("FIT YES: %s h required <= %s h capacity (slack %s h)" % (fmt(float(need)), fmt(round(cap, 4)), fmt(round(cap - need, 4))))
    else:
        out("FIT NO: %s h required > %s h capacity (shortfall %s h; %s weeks needed at %s h/week usable)"
            % (fmt(float(need)), fmt(round(cap, 4)), fmt(round(need - cap, 4)),
               fmt(round(need / eff_week, 2)), fmt(round(eff_week, 4))))
    must = sum(n["hours"] or 0 for n in nodes if n["tier"] == "MUST")
    if must > cap + 1e-9:
        out("W_MUST_DOES_NOT_FIT MUST lessons alone need %s h > %s h capacity: cutting SHOULD/COULD cannot fix this"
            % (fmt(float(must)), fmt(round(cap, 4))))
    if chosen and not unk:
        out("RETENTION LAST EARLIEST CHECK week %d (a mastery milestone for these lessons cannot be earlier)" % last_check)
    out("NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + %d week(s) for a %d-day delay, assuming the lesson ends at the end of its finish week" % (ret_weeks, a.retention_days))


# ---------------------------------------------------------------- schedule
def cmd_schedule(a):
    data = load(a.file)
    if data is None:
        return
    today = parse_date(a.today, "--today")
    if not isinstance(data, dict) or not isinstance(data.get("items"), list) or not data["items"]:
        err("BAD_TYPE", "top level must be an object with a non-empty 'items' list")
        return
    ladder = data.get("ladder", [1, 3, 7, 14, 30])
    if not isinstance(ladder, list) or not ladder or not all(isinstance(x, int) and not isinstance(x, bool) and x > 0 for x in ladder):
        err("BAD_LADDER", "ladder must be a non-empty list of positive integer days")
        return
    if any(ladder[i] >= ladder[i + 1] for i in range(len(ladder) - 1)):
        out("W_LADDER_NOT_INCREASING ladder %s is not strictly increasing" % ladder)
    res = []
    for it in data["items"]:
        iid = it.get("id") if isinstance(it, dict) else None
        if not isinstance(iid, str):
            err("BAD_ITEM", "item without a string id")
            continue
        taught = parse_date(it.get("taught"), iid + ".taught")
        reviews = it.get("reviews", [])
        if taught is None or not isinstance(reviews, list):
            continue
        if today and taught > today:
            err("FUTURE_DATE", "%s taught %s is after --today" % (iid, it["taught"]))
            continue
        step, last, bad = 0, taught, False
        for r in reviews:
            rd = parse_date(r.get("date") if isinstance(r, dict) else None, iid + ".review")
            if rd is None or not isinstance(r.get("ok"), bool):
                err("BAD_REVIEW", "%s: review needs date and boolean ok" % iid)
                bad = True
                break
            if rd < last:
                err("ORDER_DATE", "%s: review %s is before %s" % (iid, r["date"], last.isoformat()))
                bad = True
                break
            if today and rd > today:
                err("FUTURE_DATE", "%s: review %s is after --today" % (iid, r["date"]))
                bad = True
                break
            step = min(step + 1, len(ladder)) if r["ok"] else 0
            last = rd
        if bad:
            continue
        res.append((iid, step, last, len(reviews)))
    if errors:
        out("NOTE no schedule printed because of E_ lines")
        return
    out("ASSUMPTION ladder %s days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic" % ladder)
    overdue = due = notyet = complete = 0
    for iid, step, last, nrev in res:
        if step >= len(ladder):
            out("%s: LADDER COMPLETE after %d reviews (last %s); no further review scheduled by this ladder" % (iid, nrev, last.isoformat()))
            complete += 1
            continue
        nd = last + timedelta(days=ladder[step])
        delta = (today - nd).days
        if delta > 0:
            out("%s: OVERDUE by %d day(s), was due %s (step %d, %d reviews)" % (iid, delta, nd.isoformat(), step + 1, nrev))
            overdue += 1
        elif delta == 0:
            out("%s: DUE TODAY %s (step %d, %d reviews)" % (iid, nd.isoformat(), step + 1, nrev))
            due += 1
        else:
            out("%s: NOT YET, due %s in %d day(s) (step %d, %d reviews)" % (iid, nd.isoformat(), -delta, step + 1, nrev))
            notyet += 1
    out("SUMMARY %d items: OVERDUE %d, DUE TODAY %d, NOT YET %d, LADDER COMPLETE %d" % (len(res), overdue, due, notyet, complete))
    out("ACTION NEEDED NOW %d of %d items (OVERDUE %d + DUE TODAY %d)" % (overdue + due, len(res), overdue, due))


# ---------------------------------------------------------------- mastery
def cmd_mastery(a):
    data = load(a.file)
    if data is None:
        return
    if not isinstance(data, dict) or not isinstance(data.get("skills"), list) or not data["skills"]:
        err("BAD_TYPE", "top level must be an object with a non-empty 'skills' list")
        return
    if not (isinstance(a.min_items, int) and a.min_items >= 1) or not (isinstance(a.retention_days, int) and a.retention_days >= 0):
        err("BAD_LIMIT", "--min-items must be an integer >= 1 and --retention-days an integer >= 0")
        return
    out("RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= %d distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= %d days after the skill was last taught (re-teaching restarts the delay: field retaught); (4) the latest attempt is correct. This is a conservative checklist, not a validated test" % (a.min_items, a.retention_days))
    for sk in data["skills"]:
        sid = sk.get("id") if isinstance(sk, dict) else None
        if not isinstance(sid, str):
            err("BAD_SKILL", "skill without a string id")
            continue
        taught = parse_date(sk.get("taught"), sid + ".taught")
        atts = sk.get("attempts", [])
        if taught is None or not isinstance(atts, list):
            continue
        retaught = sk.get("retaught", [])
        if isinstance(retaught, str):
            retaught = [retaught]
        if not isinstance(retaught, list):
            err("BAD_RETAUGHT", "%s: retaught must be a date or a list of dates" % sid)
            continue
        rt = [parse_date(x, sid + ".retaught") for x in retaught]
        if None in rt:
            continue
        ret_from = max([taught] + rt)
        rows = []
        for t in atts:
            if not isinstance(t, dict):
                err("BAD_ATTEMPT", "%s: attempt is not an object" % sid)
                continue
            d = parse_date(t.get("date"), sid + ".attempt")
            if d is None:
                continue
            if d < taught:
                err("ORDER_DATE", "%s: attempt %s before taught %s" % (sid, t["date"], taught.isoformat()))
                continue
            if t.get("kind") not in KINDS:
                err("BAD_KIND", "%s: kind must be one of recall, apply, transfer (got %r)" % (sid, t.get("kind")))
                continue
            if not isinstance(t.get("correct"), bool) or not isinstance(t.get("item"), str):
                err("BAD_ATTEMPT", "%s: attempt needs string item and boolean correct" % sid)
                continue
            rows.append((d, t))
        if errors:
            continue
        rows.sort(key=lambda r: r[0])
        att = [t for _, t in rows]
        good = [(d, t) for d, t in rows if t["correct"] and not t.get("hint", False)]
        items = {t["item"] for _, t in good}
        applied = {t["item"] for _, t in good if t["kind"] in ("apply", "transfer")}
        retained = [t for d, t in good if (d - ret_from).days >= a.retention_days]
        wrong = [t for t in att if not t["correct"]]
        if not att:
            out("%s: NO EVIDENCE (0 attempts); mastery UNKNOWN" % sid)
            continue
        missing = []
        if len(items) < a.min_items:
            missing.append("distinct correct no-hint items %d < %d (needs %d more)" % (len(items), a.min_items, a.min_items - len(items)))
        if not applied:
            missing.append("no correct apply/transfer item")
        if not retained:
            missing.append("no correct no-hint answer >= %d days after teaching (counts from %s)" % (a.retention_days, (ret_from + timedelta(days=a.retention_days)).isoformat()))
        if not att[-1]["correct"]:
            missing.append("latest attempt is wrong")
        status = "MASTERED by the rule above" if not missing else "NOT YET"
        out("%s: %s | attempts %d (correct %d, wrong %d, hinted-correct %d) | distinct correct no-hint items %d | apply/transfer items %d | retained correct %d"
            % (sid, status, len(att), len([t for t in att if t["correct"]]), len(wrong),
               len([t for t in att if t["correct"] and t.get("hint", False)]), len(items), len(applied), len(retained)))
        for m in missing:
            out("  MISSING %s" % m)
        tags = {}
        for t in wrong:
            if t.get("tag"):
                tags[t["tag"]] = tags.get(t["tag"], 0) + 1
        if tags:
            ranked = sorted(tags.items(), key=lambda kv: (-kv[1], kv[0]))
            out("  MISCONCEPTIONS " + ", ".join("%s x%d" % kv for kv in ranked))
        untagged = len([t for t in wrong if not t.get("tag")])
        if untagged:
            out("  W_UNTAGGED %d wrong attempt(s) have no misconception tag: error analysis incomplete" % untagged)
        last2 = att[-2:]
        if len(last2) == 2 and all(t["correct"] for t in last2):
            nxt = "HARDER (last 2 attempts correct)"
        elif len(last2) == 2 and not any(t["correct"] for t in last2):
            nxt = "EASIER or re-teach (last 2 attempts wrong)"
        else:
            nxt = "SAME level (no 2-in-a-row pattern in the last 2 attempts)"
        out("  NEXT DIFFICULTY %s" % nxt)
        out("  RETENTION ANSWERS COUNT FROM %s (last teaching %s + %d days)" % ((ret_from + timedelta(days=a.retention_days)).isoformat(), ret_from.isoformat(), a.retention_days))


# ---------------------------------------------------------------- rubric
def cmd_rubric(a):
    data = load(a.file)
    if data is None:
        return
    crit = data.get("criteria") if isinstance(data, dict) else None
    scores = data.get("scores") if isinstance(data, dict) else None
    if not isinstance(crit, list) or not crit or not isinstance(scores, dict):
        err("BAD_TYPE", "need 'criteria' (non-empty list) and 'scores' (object id -> value)")
        return
    ids, tw = set(), 0.0
    for c in crit:
        if not isinstance(c, dict) or not isinstance(c.get("id"), str) or not is_num(c.get("max")) or c["max"] <= 0 \
                or not is_num(c.get("weight")) or c["weight"] < 0:
            err("BAD_CRITERION", "each criterion needs id, max > 0, weight >= 0")
            continue
        if c["id"] in ids:
            err("DUP_ID", "criterion %s appears more than once" % c["id"])
            continue
        ids.add(c["id"])
        tw += c["weight"]
    for k in scores:
        if k not in ids:
            err("UNKNOWN_CRITERION", "score given for %s, which is not a criterion" % k)
    if a.pass_pct is not None and not (is_num(a.pass_pct) and 0 <= a.pass_pct <= 100):
        err("BAD_LIMIT", "--pass must be 0..100")
    if errors:
        out("NOTE no score printed because of E_ lines")
        return
    if abs(tw - 100) > 1e-9:
        out("W_WEIGHTS_SUM weights sum to %s, not 100; the percentage below is normalised to the weights present" % fmt(float(tw)))
    got = tot = 0.0
    scored_w = 0.0
    unknown = []
    for c in crit:
        s = scores.get(c["id"])
        if s is None:
            unknown.append(c["id"])
            out("  %s %s: UNKNOWN (not scored), weight %s" % (c["id"], c.get("name", ""), fmt(float(c["weight"]))))
            continue
        if not is_num(s) or s < 0 or s > c["max"]:
            err("BAD_SCORE", "%s: score %r outside 0..%s" % (c["id"], s, fmt(float(c["max"]))))
            continue
        pts = c["weight"] * s / c["max"]
        got += pts
        scored_w += c["weight"]
        out("  %s %s: %s/%s, weight %s -> %s points" % (c["id"], c.get("name", ""), fmt(float(s)), fmt(float(c["max"])),
                                                       fmt(float(c["weight"])), fmt(round(pts, 2))))
    if errors:
        return
    if scored_w == 0:
        out("TOTAL UNKNOWN: no criterion scored")
        return
    pct = got / scored_w * 100
    if unknown:
        out("TOTAL PARTIAL %s%% of the %s weight scored (unscored: %s); not a final grade" % (fmt(round(pct, 1)), fmt(float(scored_w)), ", ".join(unknown)))
    else:
        out("TOTAL %s%%" % fmt(round(pct, 1)))
    if a.pass_pct is not None and not unknown:
        out("VERDICT %s against owner threshold %s%%" % ("MEETS" if pct + 1e-9 >= a.pass_pct else "BELOW", fmt(float(a.pass_pct))))
    elif a.pass_pct is None:
        out("NOTE no pass threshold supplied: set one before calling this a pass or a fail")


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    g = sp.add_parser("graph"); g.add_argument("file"); g.set_defaults(fn=cmd_graph)
    pl = sp.add_parser("plan"); pl.add_argument("file")
    pl.add_argument("--hours-per-week", type=float, required=True); pl.add_argument("--weeks", type=float, required=True)
    pl.add_argument("--include", default="MUST,SHOULD,COULD"); pl.add_argument("--buffer", type=float, default=0.0)
    pl.add_argument("--retention-days", type=int, default=7)
    pl.set_defaults(fn=cmd_plan)
    s = sp.add_parser("schedule"); s.add_argument("file"); s.add_argument("--today", required=True); s.set_defaults(fn=cmd_schedule)
    m = sp.add_parser("mastery"); m.add_argument("file")
    m.add_argument("--min-items", type=int, default=3); m.add_argument("--retention-days", type=int, default=7)
    m.set_defaults(fn=cmd_mastery)
    r = sp.add_parser("rubric"); r.add_argument("file"); r.add_argument("--pass", dest="pass_pct", type=float, default=None)
    r.set_defaults(fn=cmd_rubric)
    a = p.parse_args(argv)
    try:
        a.fn(a)
    except (AttributeError, TypeError, KeyError, ValueError) as e:  # malformed shapes: no tracebacks
        err("BAD_INPUT", "unexpected input shape (%s: %s)" % (type(e).__name__, e))
    return 2 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
