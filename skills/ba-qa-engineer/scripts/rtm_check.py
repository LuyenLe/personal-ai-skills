#!/usr/bin/env python3
"""Requirement traceability checks (stdlib only). Screening aid: it counts LINKS, not test adequacy.

Subcommands (all print JSON to stdout, exit 2 on input errors):
  coverage --reqs R.csv --tests T.csv [--results X.csv]
  impact   --reqs R.csv --tests T.csv --changed ID[,ID...] [--results X.csv]
  diff     --old R_old.csv --new R_new.csv --tests T.csv

CSV columns (header names are case-insensitive; delimiter auto-detected: , ; tab):
  reqs:    req_id (required); title, text, priority, version, parent, depends_on (; or , separated), impact, likelihood
  tests:   test_id (required); req_ids (; or , separated; also accepted: req_id, requirements)
  results: test_id (required); status (PASS|FAIL|BLOCKED|NOT_RUN|SKIPPED; blank = NOT_RUN)
"""
import argparse, csv, io, json, sys

STATUSES = {"PASS", "FAIL", "BLOCKED", "NOT_RUN", "SKIPPED"}
SYN = {"PASS": "PASS", "PASSED": "PASS", "OK": "PASS", "SUCCESS": "PASS", "SUCCEEDED": "PASS", "FAIL": "FAIL", "FAILED": "FAIL", "FAILURE": "FAIL",
       "ERROR": "FAIL", "BLOCKED": "BLOCKED", "NOT_RUN": "NOT_RUN", "NOTRUN": "NOT_RUN", "UNTESTED": "NOT_RUN", "NOT_EXECUTED": "NOT_RUN",
       "NO_RUN": "NOT_RUN", "PENDING": "NOT_RUN", "TO_DO": "NOT_RUN", "TODO": "NOT_RUN", "": "NOT_RUN", "SKIPPED": "SKIPPED", "SKIP": "SKIPPED"}


def norm_status(s):
    """Map common tracker vocabularies (TestRail/Xray/Azure style) to the 5 canonical states; None = unrecognised."""
    k = (s or "").strip().upper().replace("-", "_").replace(" ", "_")
    return SYN.get(k)


def die(msg):
    print(json.dumps({"error": msg}), file=sys.stdout)
    sys.exit(2)


def load_csv(path, id_col, aliases=()):
    try:
        raw = open(path, "rb").read()
    except OSError as e:
        die(f"cannot read {path}: {e}")
    try:
        text = raw.decode("utf-8-sig")
    except UnicodeDecodeError:
        die(f"{path}: not valid UTF-8 (re-save as UTF-8 CSV)")
    sample = text[:4096]
    delim = ","
    try:
        delim = csv.Sniffer().sniff(sample, delimiters=",;\t").delimiter
    except csv.Error:
        pass
    rd = csv.reader(io.StringIO(text), delimiter=delim)
    rows = list(rd)
    if not rows:
        die(f"{path}: empty file")
    header = [h.strip().lower() for h in rows[0]]
    names = [id_col, *aliases]
    idx = next((header.index(n) for n in names if n in header), None)
    if idx is None:
        die(f"{path}: missing required column '{id_col}' (found: {header})")
    out, rejected = [], []
    for n, r in enumerate(rows[1:], start=2):
        if not any(c.strip() for c in r):
            continue
        if len(r) > len(header) and any(c.strip() for c in r[len(header):]):
            rejected.append({"line": n, "reason": "more fields than header (unquoted multi-value cell? quote it or use ';' inside the cell); row skipped"})
            continue
        rec = {header[i]: (r[i].strip() if i < len(r) else "") for i in range(len(header))}
        rec["_id"] = rec.get(header[idx], "")
        rec["_line"] = n
        if not rec["_id"]:
            rejected.append({"line": n, "reason": f"empty {id_col}"})
            continue
        out.append(rec)
    return out, rejected


def split_ids(s):
    return [x.strip() for x in s.replace(",", ";").split(";") if x.strip()]


def dups(recs):
    seen, d = {}, []
    for r in recs:
        seen.setdefault(r["_id"], []).append(r["_line"])
    for k, v in seen.items():
        if len(v) > 1:
            d.append({"id": k, "lines": v})
    return d


def tests_links(tests):
    links = {}
    for t in tests:  # duplicate test_id rows (one row per link) are MERGED, never overwritten
        raw = t.get("req_ids") or t.get("req_id") or t.get("requirements") or ""
        cur = links.setdefault(t["_id"], [])
        for q in split_ids(raw):
            if q not in cur:
                cur.append(q)
    return links


WORST = ["FAIL", "BLOCKED", "NOT_RUN", "SKIPPED", "PASS"]  # earlier = worse; a conflicting duplicate resolves to the worst, never to row order
WORST_RULE = "FAIL > BLOCKED > NOT_RUN > SKIPPED > PASS"


def results_map(path):
    if not path:
        return {}, []
    recs, rej = load_csv(path, "test_id")
    m, bad = {}, []
    for r in recs:
        s = norm_status(r.get("status"))
        if s is None:
            bad.append({"line": r["_line"], "test_id": r["_id"], "status": r.get("status"), "reason": "unrecognised status; treated as NOT_RUN"})
            continue
        if r["_id"] in m and m[r["_id"]] != s:
            bad.append({"line": r["_line"], "test_id": r["_id"], "reason": "duplicate result with different status (resolved to the WORST status: " + WORST_RULE + ")"})
            if WORST.index(s) < WORST.index(m[r["_id"]]):
                m[r["_id"]] = s
            continue
        m[r["_id"]] = s
    return m, rej + bad


def cmd_coverage(a):
    reqs_all, rrej = load_csv(a.reqs, "req_id", ("id",))
    tests, trej = load_csv(a.tests, "test_id", ("id",))
    res, xrej = results_map(a.results)
    links = tests_links(tests)
    reqs, seen_r = [], set()
    for r in reqs_all:  # duplicate requirement IDs: first row wins, duplicates reported (denominator = distinct IDs)
        if r["_id"] not in seen_r:
            seen_r.add(r["_id"]); reqs.append(r)
    req_ids = {r["_id"] for r in reqs}
    lower = {x.lower(): x for x in req_ids}
    per_req = {r["_id"]: [] for r in reqs}
    orphans, unknown_refs = [], []
    for tid, rl in links.items():
        if not rl:
            orphans.append(tid)
        for q in rl:
            if q in per_req:
                per_req[q].append(tid)
            else:
                u = {"test_id": tid, "unknown_req_id": q}
                if q.lower() in lower:
                    u["did_you_mean"] = lower[q.lower()]
                unknown_refs.append(u)
    detail, untested, one_test = [], [], []
    cnt = {"with_test": 0, "executed": 0, "verified": 0, "has_fail": 0, "blocked_or_not_run_only": 0, "partial_pass": 0}
    for r in reqs:
        ts = per_req[r["_id"]]
        st = [res.get(t, "NOT_RUN") if a.results else None for t in ts]
        d = {"req_id": r["_id"], "priority": r.get("priority", ""), "tests": ts}
        if a.results:
            d["statuses"] = dict(zip(ts, st))
        if not ts:
            untested.append(r["_id"])
            d["state"] = "NO_TEST"
        else:
            cnt["with_test"] += 1
            if len(ts) == 1:
                one_test.append(r["_id"])
            if a.results:
                if any(s == "FAIL" for s in st):
                    cnt["has_fail"] += 1
                    d["state"] = "HAS_FAIL"
                elif all(s == "PASS" for s in st):
                    cnt["verified"] += 1
                    d["state"] = "VERIFIED"
                elif any(s == "PASS" for s in st):
                    cnt["partial_pass"] += 1
                    d["state"] = "PARTIAL_PASS"
                else:
                    cnt["blocked_or_not_run_only"] += 1
                    d["state"] = "NOT_EXECUTED_OR_BLOCKED"
                if any(s in ("PASS", "FAIL") for s in st):
                    cnt["executed"] += 1
            else:
                d["state"] = "LINKED"
        detail.append(d)
    n = len(reqs)
    pct = lambda x: round(100.0 * x / n, 1) if n else None
    byp = {}
    for d in detail:
        b = byp.setdefault(d["priority"] or "(none)", {"total": 0, "no_test": 0})
        b["total"] += 1
        b["no_test"] += d["state"] == "NO_TEST"
    out = {
        "input": {"reqs": n, "tests": len(links), "rejected_rows": rrej + trej + xrej,
                  "duplicate_req_ids": dups(reqs_all), "duplicate_test_ids": dups(tests)},
        "summary": {"requirements": n, "with_linked_test": cnt["with_test"], "link_coverage_pct": pct(cnt["with_test"]),
                    "without_test": untested, "by_priority": byp, "requirements_with_only_one_test": one_test},
        "orphan_tests_without_req": orphans, "tests_citing_unknown_req": unknown_refs,
        "requirements": detail,
        "data_quality_warnings": [w for w in (
            f"{len(rrej) + len(trej) + len(xrej)} rejected/unrecognised input row(s): see input.rejected_rows" if (rrej or trej or xrej) else None,
            f"duplicate requirement IDs {[d['id'] for d in dups(reqs_all)]}: first row used" if dups(reqs_all) else None,
            f"duplicate test IDs {[d['id'] for d in dups(tests)]}: their requirement links were merged" if dups(tests) else None,
            f"{len(unknown_refs)} test link(s) cite unknown requirement IDs" if unknown_refs else None) if w],
        "warnings": ["Link coverage counts traceability links, NOT test adequacy or defect-finding power.",
                     "A requirement with one linked test may still lack negative/boundary cases."],
    }
    if a.results:
        missing = [t for t in links if t not in res]
        stale = [t for t in res if t not in links]
        out["summary"].update({"executed_pct": pct(cnt["executed"]), "verified_all_linked_pass": cnt["verified"],
                               "verified_pct": pct(cnt["verified"]), "with_failing_test": cnt["has_fail"],
                               "not_executed_or_blocked_only": cnt["blocked_or_not_run_only"], "partial_pass_some_linked_not_passed": cnt["partial_pass"]})
        out["tests_without_result_row_treated_as_NOT_RUN"] = missing
        out["results_for_unknown_tests"] = stale
    print(json.dumps(out, indent=1))


def adj(reqs):
    rev, ch = {}, {}
    for r in reqs:
        for d in split_ids(r.get("depends_on", "")):
            rev.setdefault(d, set()).add(r["_id"])  # who depends on d
        if r.get("parent"):
            ch.setdefault(r["parent"], set()).add(r["_id"])
    return rev, ch


def cmd_impact(a):
    reqs, _ = load_csv(a.reqs, "req_id", ("id",))
    tests, _ = load_csv(a.tests, "test_id", ("id",))
    res, _ = results_map(a.results)
    ids = {r["_id"] for r in reqs}
    changed = split_ids(a.changed)
    unknown = [c for c in changed if c not in ids]
    rev, ch = adj(reqs)
    depth = {c: 0 for c in changed if c in ids}
    frontier = list(depth)
    while frontier:
        nxt = []
        for x in frontier:
            for y in sorted(rev.get(x, set()) | ch.get(x, set())):
                if y not in depth:
                    depth[y] = depth[x] + 1
                    nxt.append(y)
        frontier = nxt
    links = tests_links(tests)
    rerun = {}
    for tid, rl in links.items():
        hit = [q for q in rl if q in depth]
        if hit:
            rerun[tid] = {"reasons": hit, "direct": any(depth[q] == 0 for q in hit), "last_status": res.get(tid) if a.results else None}
    untested_impacted = [q for q in depth if not any(q in rl for rl in links.values())]
    print(json.dumps({
        "changed": changed, "unknown_changed_ids": unknown,
        "impacted_requirements": {k: {"depth": v, "kind": "changed" if v == 0 else ("direct dependent/child" if v == 1 else "indirect")} for k, v in depth.items()},
        "tests_to_rerun_or_review": rerun,
        "impacted_requirements_without_tests": untested_impacted,
        "warnings": ["Impact is computed ONLY from depends_on/parent columns and test links in the files; undeclared dependencies are invisible.",
                     "Tests linked to changed requirements may need REWRITING, not just re-running."]}, indent=1))


def cmd_diff(a):
    old, orej = load_csv(a.old, "req_id", ("id",))
    new, nrej = load_csv(a.new, "req_id", ("id",))
    tests, _ = load_csv(a.tests, "test_id", ("id",))
    o = {r["_id"]: r for r in old}
    n = {r["_id"]: r for r in new}
    skip = {"_id", "_line"}
    cols = lambda recs: {k for r in recs for k in r if k not in skip and not k.startswith("_")}
    fields = sorted(cols(old) | cols(new), key=lambda f: (f not in ("title", "text", "priority", "version", "parent", "depends_on", "status", "acceptance_criteria"), f))
    changed, no_bump = {}, []
    for k in o.keys() & n.keys():
        d = {f: {"old": o[k].get(f, ""), "new": n[k].get(f, "")} for f in fields if o[k].get(f, "") != n[k].get(f, "")}
        if d:
            changed[k] = d
            if "version" in (cols(old) | cols(new)) and "version" not in d:
                no_bump.append(k)  # content changed but the version value did not
    links = tests_links(tests)
    touched = set(changed) | set(o.keys() - n.keys())
    suspect = {t: [q for q in rl if q in touched] for t, rl in links.items() if any(q in touched for q in rl)}
    warns = ["Every column present in either file is compared by exact string difference, so a cosmetic edit is also reported; a human decides whether the meaning changed."]
    dup_old, dup_new = dups(old), dups(new)
    if dup_old or dup_new:
        warns.append(f"duplicate requirement ids (last row compared): old {[d['id'] for d in dup_old]}, new {[d['id'] for d in dup_new]}")
    if orej or nrej:
        warns.append(f"rejected rows: old {len(orej)}, new {len(nrej)} (see load errors); the diff may be incomplete")
    if no_bump:
        warns.append(f"requirements changed WITHOUT a version change: {sorted(no_bump)} (change control gap)")
    dangling = sorted({q for r in n.values() for q in split_ids(r.get("depends_on", "")) if q not in n})
    if dangling:
        warns.append(f"depends_on references to requirements not in the new file: {dangling}")
    print(json.dumps({"added": sorted(n.keys() - o.keys()), "removed": sorted(o.keys() - n.keys()),
                      "changed": changed, "changed_without_version_bump": sorted(no_bump), "suspect_tests": suspect,
                      "tests_for_removed_reqs_now_orphaned": sorted(t for t, rl in links.items() if rl and all(q in (o.keys() - n.keys()) for q in rl)),
                      "warnings": warns}, indent=1))


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sp = p.add_subparsers(dest="cmd", required=True)
    c = sp.add_parser("coverage"); c.add_argument("--reqs", required=True); c.add_argument("--tests", required=True); c.add_argument("--results")
    i = sp.add_parser("impact"); i.add_argument("--reqs", required=True); i.add_argument("--tests", required=True); i.add_argument("--changed", required=True); i.add_argument("--results")
    d = sp.add_parser("diff"); d.add_argument("--old", required=True); d.add_argument("--new", required=True); d.add_argument("--tests", required=True)
    a = p.parse_args()
    {"coverage": cmd_coverage, "impact": cmd_impact, "diff": cmd_diff}[a.cmd](a)


if __name__ == "__main__":
    main()
