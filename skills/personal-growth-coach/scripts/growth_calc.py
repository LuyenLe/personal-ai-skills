#!/usr/bin/env python3
"""growth_calc.py - arithmetic for the personal-growth-coach skill.

Subcommands (all read a JSON file, print plain-text lines, exit 0 or 2 on E_ lines):
  habits <log.json> [--today YYYY-MM-DD]   weekly counts per habit from a check-in log
  time <alloc.json>                        weekly time/energy allocation vs availability and priorities
  purchases <log.json>                     purchase-reflection tallies
  dates --from D (--add-days N | --add-weeks N | --to D2)   review dates and day differences

Design rules: unlogged days are UNKNOWN, never "missed"; wording is neutral; nothing is
inferred beyond counts and date differences; E_ lines stop the run (exit 2), W_ lines warn.
"""
import argparse
import json
import sys
from datetime import date, datetime, timedelta

STATUSES = ("done", "minimum", "missed")
MIN_DAYS_FOR_TREND = 14      # logged days needed before a week-over-week comparison is printed
MIN_DAYS_PER_WEEK_TREND = 5  # logged days needed in each of two weeks to compare them


def _load(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"E_FILE: {path} not found")
        sys.exit(2)
    except json.JSONDecodeError as e:
        print(f"E_JSON: {path} is not valid JSON ({e.msg} at line {e.lineno})")
        sys.exit(2)


def _parse_date(s):
    try:
        return datetime.strptime(str(s), "%Y-%m-%d").date()
    except ValueError:
        return None


def _m(x):
    """Plain number with thousands separators, no scientific notation."""
    if float(x).is_integer():
        return f"{int(x):,}"
    return f"{x:,.2f}"


def _monday(d):
    return d - timedelta(days=d.weekday())


# ----------------------------------------------------------------------------- habits
def cmd_habits(args):
    data = _load(args.file)
    errs, warns, out = [], [], []
    today = _parse_date(args.today) if args.today else date.today()
    if today is None:
        print("E_TODAY: --today must be YYYY-MM-DD")
        return 2
    habits = data.get("habits") if isinstance(data, dict) else None
    if not habits or not isinstance(habits, list):
        print("E_NO_HABITS: file needs a non-empty list under key 'habits'")
        return 2

    seen_ids = set()
    parsed = []
    for h in habits:
        hid = str(h.get("id", "")).strip()
        if not hid:
            errs.append("E_NO_ID: a habit has no id")
            continue
        if hid in seen_ids:
            errs.append(f"E_DUP_HABIT: habit id {hid} appears twice")
            continue
        seen_ids.add(hid)
        tgt = h.get("target_per_week")
        if not isinstance(tgt, int) or isinstance(tgt, bool) or not 1 <= tgt <= 7:
            errs.append(f"E_TARGET: {hid}: target_per_week must be an integer 1-7, got {tgt!r}")
            continue
        by_date = {}
        for e in h.get("entries", []):
            d = _parse_date(e.get("date"))
            st = e.get("status")
            if d is None:
                errs.append(f"E_BAD_DATE: {hid}: {e.get('date')!r} is not YYYY-MM-DD")
                continue
            if st not in STATUSES:
                errs.append(f"E_BAD_STATUS: {hid} {d}: status {st!r} not one of {', '.join(STATUSES)}")
                continue
            if d > today:
                errs.append(f"E_FUTURE_DATE: {hid}: {d} is after today ({today})")
                continue
            if d in by_date:
                if by_date[d] != st:
                    errs.append(f"E_DUP_DATE: {hid} {d}: logged as both {by_date[d]} and {st}")
                else:
                    warns.append(f"W_DUP_ENTRY: {hid} {d}: same status logged twice, counted once")
                continue
            by_date[d] = st
        parsed.append((hid, h.get("name", hid), tgt, by_date))

    if errs:
        for e in errs:
            print(e)
        print("STOP: fix the entries above with the user; no counts or trend are reported.")
        return 2

    out.append(f"TODAY: {today}  (weeks run Monday-Sunday)")
    for hid, name, tgt, by_date in parsed:
        out.append(f"HABIT {hid}: {name}; target {tgt} per week (done or minimum version both count)")
        if not by_date:
            out.append(f"  NO ENTRIES: nothing logged yet; no count, no trend")
            continue
        first, last = min(by_date), max(by_date)
        weeks = {}
        d = _monday(first)
        while d <= _monday(last):
            weeks[d] = {"done": 0, "minimum": 0, "missed": 0}
            d += timedelta(days=7)
        for dd, st in by_date.items():
            weeks[_monday(dd)][st] += 1
        for wk, c in weeks.items():
            logged = c["done"] + c["minimum"] + c["missed"]
            reached = c["done"] + c["minimum"]
            span_end = wk + timedelta(days=6)
            partial = " (week not finished)" if span_end >= today else ""
            out.append(f"  WEEK {wk}: done {c['done']}, minimum {c['minimum']}, missed {c['missed']}; "
                       f"logged {logged} of 7 days; reached {reached} of {tgt}{partial}")
        total_logged = len(by_date)
        span_days = (last - first).days + 1
        unlogged = span_days - total_logged
        out.append(f"  RANGE: {first} to {last}; logged {total_logged} days; "
                   f"{unlogged} unlogged days in range (UNKNOWN, not counted as missed)")
        # runs
        best = cur = 0
        prev_reach = None
        for dd in sorted(by_date):
            if by_date[dd] in ("done", "minimum"):
                cur = cur + 1 if prev_reach is not None and (dd - prev_reach).days == 1 else 1
                prev_reach = dd
            else:
                cur = 0
                prev_reach = None
            best = max(best, cur)
        out.append(f"  LONGEST RUN of consecutive logged days with done/minimum: {best} day(s)")
        # trailing misses
        trailing = 0
        for dd in sorted(by_date, reverse=True):
            if by_date[dd] == "missed":
                trailing += 1
            else:
                break
        if trailing:
            last_miss = max(dd for dd, st in by_date.items() if st == "missed")
            out.append(f"  TRAILING MISSES: last {trailing} logged entries in a row are missed; "
                       f"latest miss {last_miss} ({(today - last_miss).days} day(s) before today)")
        else:
            last_reach = max(dd for dd, st in by_date.items() if st in ("done", "minimum"))
            out.append(f"  LATEST ENTRY: {last} is {by_date[last]}; last done/minimum {last_reach} "
                       f"({(today - last_reach).days} day(s) before today)")
        # trend
        if total_logged < MIN_DAYS_FOR_TREND:
            out.append(f"  NO TREND: only {total_logged} logged days (needs {MIN_DAYS_FOR_TREND}); "
                       f"treat the counts as a first look")
            warns.append(f"W_FEW_DAYS: {hid}: {total_logged} logged days")
        else:
            full = [(wk, c) for wk, c in weeks.items()
                    if c["done"] + c["minimum"] + c["missed"] >= MIN_DAYS_PER_WEEK_TREND]
            if len(full) < 2:
                out.append(f"  NO TREND: fewer than two weeks with {MIN_DAYS_PER_WEEK_TREND}+ logged days")
            else:
                (w1, c1), (w2, c2) = full[-2], full[-1]
                r1, r2 = c1["done"] + c1["minimum"], c2["done"] + c2["minimum"]
                sign = "+" if r2 - r1 > 0 else ""
                out.append(f"  TREND (last two weeks with {MIN_DAYS_PER_WEEK_TREND}+ logged days): "
                           f"week {w1} reached {r1}, week {w2} reached {r2} ({sign}{r2 - r1}); "
                           f"two weeks are not a pattern")
    out.extend(sorted(set(warns)))
    out.append("NOTE: counts describe what was logged; they say nothing about effort or worth. "
               "A missed day is data for adjusting the plan.")
    print("\n".join(out))
    return 0


# ----------------------------------------------------------------------------- time
def cmd_time(args):
    data = _load(args.file)
    errs, out = [], []
    if not isinstance(data, dict):
        print("E_FORMAT: top level must be an object")
        return 2
    sleep = data.get("sleep_hours_per_day")
    fixed = data.get("fixed_hours_per_week", {})
    domains = data.get("domains")
    if not isinstance(sleep, (int, float)) or isinstance(sleep, bool) or not 0 <= sleep <= 24:
        errs.append(f"E_SLEEP: sleep_hours_per_day must be a number 0-24, got {sleep!r}")
    if not isinstance(fixed, dict) or any(not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0
                                          for v in fixed.values()):
        errs.append("E_FIXED: fixed_hours_per_week must map names to non-negative numbers")
    if not domains or not isinstance(domains, list):
        errs.append("E_NO_DOMAINS: file needs a non-empty list under key 'domains'")
        domains = []
    names, prios = set(), {}
    for d in domains:
        n = d.get("name")
        if not n or n in names:
            errs.append(f"E_DOMAIN_NAME: missing or duplicate domain name {n!r}")
            continue
        names.add(n)
        for key in ("actual_hours", "desired_hours"):
            v = d.get(key)
            if v is None and key == "desired_hours":
                continue
            if not isinstance(v, (int, float)) or isinstance(v, bool) or v < 0:
                errs.append(f"E_HOURS: {n}: {key} must be a non-negative number, got {v!r}")
        p = d.get("priority")
        if not isinstance(p, int) or isinstance(p, bool) or p < 1:
            errs.append(f"E_PRIORITY: {n}: priority must be an integer >= 1 (1 = most important), got {p!r}")
        elif p in prios:
            errs.append(f"E_PRIORITY_TIE: {n} and {prios[p]} share priority {p}; the user must rank them")
        else:
            prios[p] = n
        if d.get("energy") not in (None, "gives", "drains", "neutral"):
            errs.append(f"E_ENERGY: {n}: energy must be gives, drains or neutral")
    if errs:
        print("\n".join(errs))
        print("STOP: fix the input with the user; no allocation figures are reported.")
        return 2

    fixed_total = sum(fixed.values())
    waking = 168 - sleep * 7
    available = waking - fixed_total
    actual = sum(d["actual_hours"] for d in domains)
    out.append(f"WEEK: 168 h; sleep {sleep * 7:g} h; fixed commitments {fixed_total:g} h "
               f"({', '.join(f'{k} {v:g}' for k, v in fixed.items()) or 'none'}); "
               f"AVAILABLE for domains {available:g} h")
    if available < 0:
        out.append(f"W_NEGATIVE_AVAILABLE: fixed commitments and sleep exceed the week by {-available:g} h; "
                   f"ask the user which input is wrong")
    out.append(f"ACTUAL: {actual:g} h across {len(domains)} domains")
    if actual > available >= 0:
        out.append(f"FIT ACTUAL NO: actual {actual:g} h > available {available:g} h (over by {actual - available:g} h); "
                   f"the hours were probably estimated; recheck")
    elif available >= 0:
        out.append(f"FIT ACTUAL YES: unallocated {available - actual:g} h")
    out.append("DOMAINS (by priority, 1 = most important to the user):")
    for d in sorted(domains, key=lambda x: x["priority"]):
        share = (d["actual_hours"] / actual * 100) if actual else 0.0
        line = f"  P{d['priority']} {d['name']}: actual {d['actual_hours']:g} h ({share:.0f}% of actual)"
        if d.get("desired_hours") is not None:
            gap = d["desired_hours"] - d["actual_hours"]
            line += f"; desired {d['desired_hours']:g} h; gap {gap:+g} h"
        if d.get("energy"):
            line += f"; energy {d['energy']}"
        out.append(line)
    gaps = [(d["name"], d["desired_hours"] - d["actual_hours"]) for d in domains if d.get("desired_hours") is not None]
    if gaps:
        out.append(f"GAP TOTAL (desired minus actual, domains with a desired value): {sum(g for _, g in gaps):+g} h")
        top = max(g for _, g in gaps)
        if top > 0:
            out.append("LARGEST GAP: " + ", ".join(f"{n} {g:+g} h" for n, g in gaps if g == top))
        else:
            out.append("LARGEST GAP: none (no domain wants more than it has)")
    # priority vs hours mismatch (pairs)
    ordered = sorted(domains, key=lambda x: x["priority"])
    mism = []
    for i, hi in enumerate(ordered):
        for lo in ordered[i + 1:]:
            if hi["actual_hours"] < lo["actual_hours"]:
                mism.append(f"MISMATCH: P{hi['priority']} {hi['name']} gets {hi['actual_hours']:g} h, "
                            f"less than P{lo['priority']} {lo['name']} ({lo['actual_hours']:g} h)")
    out.extend(mism if mism else ["MISMATCH: none (hours never fall below those of a lower-priority domain)"])
    des = [d for d in domains if d.get("desired_hours") is not None]
    if des:
        des_total = sum(d["desired_hours"] for d in des) + sum(d["actual_hours"] for d in domains if d.get("desired_hours") is None)
        out.append(f"DESIRED: {des_total:g} h (domains without a desired value keep their actual hours)")
        if available >= 0:
            if des_total > available:
                out.append(f"FIT DESIRED NO: desired {des_total:g} h > available {available:g} h "
                           f"(over by {des_total - available:g} h): something must shrink or the target must change")
            else:
                out.append(f"FIT DESIRED YES: desired {des_total:g} h <= available {available:g} h "
                           f"(slack {available - des_total:g} h)")
    en = {}
    for d in domains:
        if d.get("energy"):
            en[d["energy"]] = en.get(d["energy"], 0) + d["actual_hours"]
    if en:
        tagged = sum(en.values())
        out.append("HOURS BY ENERGY (tagged domains only): " +
                   ", ".join(f"{k} {en.get(k, 0):g}" for k in ("gives", "drains", "neutral")) +
                   f" of {tagged:g} h tagged")
    out.append("NOTE: hours are the user's own estimates; a mismatch is a question to explore, not a verdict. "
               "Priorities are the user's ranking, not yours.")
    print("\n".join(out))
    return 0


# ----------------------------------------------------------------------------- purchases
def cmd_purchases(args):
    data = _load(args.file)
    errs = []
    items = data.get("purchases") if isinstance(data, dict) else None
    cur = data.get("currency", "") if isinstance(data, dict) else ""
    if not items or not isinstance(items, list):
        print("E_NO_PURCHASES: file needs a non-empty list under key 'purchases'")
        return 2
    rows = []
    for i, p in enumerate(items, 1):
        amt = p.get("amount")
        d = _parse_date(p.get("date"))
        if not isinstance(amt, (int, float)) or isinstance(amt, bool) or amt < 0:
            errs.append(f"E_AMOUNT: purchase #{i}: amount must be a non-negative number, got {amt!r}")
        if d is None:
            errs.append(f"E_BAD_DATE: purchase #{i}: {p.get('date')!r} is not YYYY-MM-DD")
        if not isinstance(p.get("planned"), bool):
            errs.append(f"E_PLANNED: purchase #{i}: planned must be true or false")
        again = p.get("would_buy_again", "unsure")
        if again not in ("yes", "no", "unsure"):
            errs.append(f"E_AGAIN: purchase #{i}: would_buy_again must be yes, no or unsure")
        rows.append((p, amt, again))
    if errs:
        print("\n".join(errs))
        print("STOP: fix the entries with the user; no tallies are reported.")
        return 2
    n = len(rows)
    total = sum(a for _, a, _ in rows)
    pl = [(p, a) for p, a, _ in rows if p["planned"]]
    un = [(p, a) for p, a, _ in rows if not p["planned"]]
    pl_t, un_t = sum(a for _, a in pl), sum(a for _, a in un)
    out = [f"PURCHASES: {n} entries; total {_m(total)} {cur}".rstrip()]
    out.append(f"PLANNED: {len(pl)} entries, {_m(pl_t)} {cur}".rstrip())
    out.append(f"UNPLANNED: {len(un)} entries, {_m(un_t)} {cur}".rstrip())
    if total > 0:
        out.append(f"UNPLANNED SHARE of amount: {un_t / total * 100:.0f}%")
    else:
        out.append("UNPLANNED SHARE of amount: not defined (total is 0)")
    moods = {}
    for p, a in un:
        m = p.get("mood_before") or "not recorded"
        moods.setdefault(m, [0, 0.0])
        moods[m][0] += 1
        moods[m][1] += a
    if moods:
        out.append("UNPLANNED BY MOOD BEFORE: " +
                   "; ".join(f"{m} {c} entries, {_m(s)} {cur}".rstrip() for m, (c, s) in sorted(moods.items())))
    ag = {"yes": 0, "no": 0, "unsure": 0}
    for _, _, again in rows:
        ag[again] += 1
    out.append(f"WOULD BUY AGAIN: yes {ag['yes']}, no {ag['no']}, unsure {ag['unsure']}")
    un_no = [(p, a) for p, a, ag_ in rows if not p["planned"] and ag_ == "no"]
    out.append(f"UNPLANNED AND WOULD NOT BUY AGAIN: {len(un_no)} entries, {_m(sum(a for _, a in un_no))} {cur}".rstrip())
    if n < 8:
        out.append(f"W_FEW_ENTRIES: {n} entries; treat the tallies as a first look, not a pattern")
    out.append("NOTE: tallies describe the log only. Budgeting, debt or investment questions belong to a "
               "finance analysis (skill personal-finance-analyst), not to this coaching skill.")
    print("\n".join(out))
    return 0


# ----------------------------------------------------------------------------- dates
def cmd_dates(args):
    start = _parse_date(args.start)
    if start is None:
        print("E_DATE: --from must be YYYY-MM-DD")
        return 2
    given = [x for x in (args.add_days, args.add_weeks, args.to) if x is not None]
    if len(given) != 1:
        print("E_ARGS: give exactly one of --add-days, --add-weeks, --to")
        return 2
    if args.to is not None:
        end = _parse_date(args.to)
        if end is None:
            print("E_DATE: --to must be YYYY-MM-DD")
            return 2
        n = (end - start).days
        rel = "after" if n >= 0 else "before"
        print(f"DAYS BETWEEN {start} and {end}: {abs(n)} day(s); {end} is {rel} {start}")
        print(f"WEEKDAYS: {start} is {start.strftime('%A')}; {end} is {end.strftime('%A')}")
        return 0
    n = args.add_days if args.add_days is not None else args.add_weeks * 7
    end = start + timedelta(days=n)
    print(f"DATE: {end} ({end.strftime('%A')}) is {n} day(s) after {start} ({start.strftime('%A')})")
    return 0


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    h = sub.add_parser("habits")
    h.add_argument("file")
    h.add_argument("--today", help="YYYY-MM-DD (default: system date)")
    t = sub.add_parser("time")
    t.add_argument("file")
    p = sub.add_parser("purchases")
    p.add_argument("file")
    d = sub.add_parser("dates")
    d.add_argument("--from", dest="start", required=True, help="YYYY-MM-DD")
    d.add_argument("--add-days", type=int)
    d.add_argument("--add-weeks", type=int)
    d.add_argument("--to", help="YYYY-MM-DD: print days between --from and --to")
    args = ap.parse_args(argv)
    rc = {"habits": cmd_habits, "time": cmd_time, "purchases": cmd_purchases, "dates": cmd_dates}[args.cmd](args)
    sys.exit(rc)


if __name__ == "__main__":
    main()
