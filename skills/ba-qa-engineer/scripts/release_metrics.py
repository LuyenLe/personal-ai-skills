#!/usr/bin/env python3
"""QA metrics and release-readiness evidence from CSV files (stdlib only). Prints JSON.

  release_metrics.py summary --results R.csv [--defects D.csv] [--reqs Q.csv --tests T.csv]
                             [--size N --size-unit KLOC] [--criteria C.json]

results  : test_id, status (PASS|FAIL|BLOCKED|NOT_RUN|SKIPPED)            (blank status = NOT_RUN)
defects  : defect_id, severity, status [, priority, found_in, reopened (Y/N or count), req_id, component]
reqs/tests: see rtm_check.py (reqs may carry priority, impact, likelihood as 1-5 ordinal scores)
criteria : JSON of exit criteria DECLARED BY THE USER, e.g.
           {"max_open_critical":0,"max_open_high":0,"min_executed_pct":100,"max_blocked":0,
            "min_pass_rate_of_executed_pct":95,"max_leakage_pct":10,"max_reopen_rate_pct":15,
            "all_high_priority_reqs_verified":true,"high_priority_values":["high","critical"]}
No built-in thresholds exist: with no criteria the output states NO_CRITERIA_DECLARED and reports facts/flags only.
"""
import argparse, json, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rtm_check as rc  # noqa: E402

SEV = {"critical": "Critical", "blocker": "Critical", "sev1": "Critical", "s1": "Critical", "1": "Critical",
       "high": "High", "major": "High", "sev2": "High", "s2": "High", "2": "High",
       "medium": "Medium", "normal": "Medium", "moderate": "Medium", "sev3": "Medium", "s3": "Medium", "3": "Medium",
       "low": "Low", "minor": "Low", "trivial": "Low", "sev4": "Low", "s4": "Low", "4": "Low"}
NOT_DEFECT = {"rejected", "duplicate", "invalid", "not_a_defect", "cannot_reproduce", "works_as_designed"}
CLOSED = {"closed", "verified", "done", "resolved_verified", "fixed_verified"}
PENDING_VERIFY = {"fixed", "resolved", "ready_for_retest", "ready_for_test"}
DEFERRED = {"deferred", "wontfix", "wont_fix", "accepted_risk", "waived", "postponed"}
OPENISH = {"new", "open", "assigned", "in_progress", "in_review", "reopened", "triaged", "confirmed", "blocked"}
PROD = {"production", "prod", "live", "customer", "field"}


def norm(s):
    return (s or "").strip().lower().replace(" ", "_").replace("'", "").replace("-", "_")


def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


def defect_block(path, size, unit):
    recs, rej = rc.load_csv(path, "defect_id", ("id",))
    ids = rc.dups(recs)
    sev_open, status_ct, unmapped, unknown_status = {}, {}, [], []
    valid, escaped, prerel, reopened, ever_fixed, open_list = 0, 0, 0, 0, 0, []
    for r in recs:
        st = norm(r.get("status"))
        status_ct[st or "(blank)"] = status_ct.get(st or "(blank)", 0) + 1
        if st in NOT_DEFECT:
            continue
        valid += 1
        sv = SEV.get(norm(r.get("severity")))
        if sv is None:
            unmapped.append({"defect_id": r["_id"], "severity": r.get("severity")})
            sv = "UNMAPPED"
        known = st in CLOSED | PENDING_VERIFY | DEFERRED | OPENISH
        if not known:
            unknown_status.append({"defect_id": r["_id"], "status": r.get("status")})
        is_open = st not in CLOSED  # conservative: unknown, pending-verify and deferred still count as not closed
        fi = norm(r.get("found_in"))
        if fi:
            if fi in PROD:
                escaped += 1
            else:
                prerel += 1
        ro = (r.get("reopened") or r.get("reopen_count") or "").strip().lower()
        was_reopened = ro in ("y", "yes", "true", "1") or (ro.isdigit() and int(ro) > 0) or st == "reopened"
        reopened += was_reopened
        if st in CLOSED | PENDING_VERIFY or was_reopened:
            ever_fixed += 1
        if is_open:
            kind = "deferred_or_waived" if st in DEFERRED else ("fixed_awaiting_retest" if st in PENDING_VERIFY else "open")
            b = sev_open.setdefault(sv, {"open": 0, "fixed_awaiting_retest": 0, "deferred_or_waived": 0, "unknown_status": 0})
            b["unknown_status" if not known else kind] += 1
            open_list.append({"defect_id": r["_id"], "severity": sv, "status": r.get("status"), "priority": r.get("priority", "")})
    dens = {"value": None, "basis": "UNKNOWN: no --size given; defect density needs a size denominator (KLOC, function points, story points, pages...) AND the same measure across releases to compare"}
    if size:
        dens = {"value": round(valid / size, 3), "unit": f"valid defects per {unit or 'size unit'}", "defects": valid, "size": size}
    return {
        "input": {"rows": len(recs), "rejected_rows": rej, "duplicate_defect_ids": ids, "status_counts": status_ct},
        "valid_defects_excluding_rejected_duplicate": valid,
        "not_closed_by_severity": sev_open, "not_closed_list": open_list,
        "unmapped_severity": unmapped, "unknown_status_treated_as_not_closed": unknown_status,
        "defect_density": dens,
        "leakage": {"escaped_to_production": escaped, "found_before_release": prerel, "pct": pct(escaped, escaped + prerel),
                    "basis": "escaped / (escaped + found before release), only rows with a found_in value",
                    "caveat": "Immature if production exposure is short; counts defects only as reported."} if (escaped + prerel) else
                   {"pct": None, "basis": "UNKNOWN: no found_in column/values (needs production vs pre-release origin per defect)"},
        "reopen": {"reopened": reopened, "ever_fixed_or_closed": ever_fixed, "rate_pct": pct(reopened, ever_fixed),
                   "basis": "reopened / defects that reached fixed/resolved/closed at least once"},
    }


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["summary"])
    p.add_argument("--results", required=True); p.add_argument("--defects")
    p.add_argument("--reqs"); p.add_argument("--tests")
    p.add_argument("--size", type=float); p.add_argument("--size-unit")
    p.add_argument("--criteria")
    a = p.parse_args()
    if bool(a.reqs) != bool(a.tests):
        rc.die("--reqs and --tests must be given together")
    res_recs, rej = rc.load_csv(a.results, "test_id", ("id",))
    counts = {"PASS": 0, "FAIL": 0, "BLOCKED": 0, "NOT_RUN": 0, "SKIPPED": 0}
    badstat, seen, dupe = [], {}, []
    for r in res_recs:
        s = (r.get("status") or "NOT_RUN").upper().replace(" ", "_")
        if s not in counts:
            badstat.append({"line": r["_line"], "test_id": r["_id"], "status": r.get("status")})
            continue
        if r["_id"] in seen:
            dupe.append(r["_id"])
        seen[r["_id"]] = s
    for s in seen.values():
        counts[s] += 1
    total = len(seen)
    executed = counts["PASS"] + counts["FAIL"]
    out = {"execution": {
        "tests_in_results": total, "counts": counts, "distribution_pct": {k: pct(v, total) for k, v in counts.items()},
        "executed": executed, "executed_pct_of_total": pct(executed, total),
        "pass_rate_of_executed_pct": pct(counts["PASS"], executed),
        "failed_tests": sorted(t for t, s in seen.items() if s == "FAIL"), "blocked_tests": sorted(t for t, s in seen.items() if s == "BLOCKED"),
        "input": {"rejected_rows": rej + badstat, "duplicate_test_ids": sorted(set(dupe))}}}
    flags, actual = [], {}
    actual["executed_pct"] = pct(executed, total); actual["blocked"] = counts["BLOCKED"]
    actual["pass_rate_of_executed_pct"] = pct(counts["PASS"], executed)
    if counts["FAIL"]:
        flags.append(f"{counts['FAIL']} failed test(s) (list in execution.failed_tests)")
    if counts["BLOCKED"]:
        flags.append(f"{counts['BLOCKED']} blocked test(s): their risk is unmeasured, not zero")
    if counts["NOT_RUN"] + counts["SKIPPED"]:
        flags.append(f"{counts['NOT_RUN'] + counts['SKIPPED']} test(s) not run/skipped: the pass rate does not describe them")
    if a.defects:
        d = defect_block(a.defects, a.size, a.size_unit)
        out["defects"] = d
        nc = d["not_closed_by_severity"]
        cnt = lambda sv: sum(nc.get(sv, {}).values())
        actual.update({"open_critical": cnt("Critical"), "open_high": cnt("High"), "leakage_pct": d["leakage"].get("pct"), "reopen_rate_pct": d["reopen"]["rate_pct"]})
        for sv in ("Critical", "High"):
            if cnt(sv):
                flags.append(f"{cnt(sv)} {sv} defect(s) not closed (open, awaiting retest, deferred or unknown status)")
        if d["unmapped_severity"] or d["unknown_status_treated_as_not_closed"]:
            flags.append("some defects have unmapped severity or unknown status: mapped conservatively, confirm the tracker's vocabulary")
    unver_high = None
    if a.reqs:
        reqs, _ = rc.load_csv(a.reqs, "req_id", ("id",))
        tests, _ = rc.load_csv(a.tests, "test_id", ("id",))
        links = rc.tests_links(tests)
        hp = set(norm(x) for x in (json.load(open(a.criteria)).get("high_priority_values", ["high", "critical"]) if a.criteria else ["high", "critical"]))
        per = {r["_id"]: [] for r in reqs}
        for tid, rl in links.items():
            for q in rl:
                if q in per:
                    per[q].append(tid)
        verified, noexec, tot_exp, unv_exp, rows = 0, [], 0, 0, []
        scored = all(r.get("impact", "").isdigit() and r.get("likelihood", "").isdigit() for r in reqs) and bool(reqs)
        unver_high = []
        for r in reqs:
            ts = per[r["_id"]]
            st = [seen.get(t, "NOT_RUN") for t in ts]
            ok = bool(ts) and all(s == "PASS" for s in st)
            verified += ok
            exp = int(r["impact"]) * int(r["likelihood"]) if scored else None
            if scored:
                tot_exp += exp
                unv_exp += 0 if ok else exp
            if not ok:
                rows.append({"req_id": r["_id"], "priority": r.get("priority", ""), "why": "no linked test" if not ts else "linked tests not all PASS: " + ",".join(f"{t}={s}" for t, s in zip(ts, st))})
                if norm(r.get("priority")) in hp:
                    unver_high.append(r["_id"])
        out["requirements"] = {"total": len(reqs), "verified_all_linked_tests_pass": verified, "verified_pct": pct(verified, len(reqs)),
                               "not_verified": rows, "unverified_high_priority": unver_high,
                               "note": "Verified = at least one linked test and all linked tests PASS. Link existence and a pass are NOT proof of adequate testing."}
        if scored:
            out["risk_exposure"] = {"total_score": tot_exp, "unverified_score": unv_exp, "unverified_share_pct": pct(unv_exp, tot_exp),
                                    "basis": "sum of impact x likelihood (user-supplied ordinal 1-5 scores); a relative indicator, not a probability or money value"}
        actual["verified_pct"] = pct(verified, len(reqs))
        if unver_high:
            flags.append(f"{len(unver_high)} high-priority requirement(s) not verified: {unver_high}")
    # criteria
    if a.criteria:
        crit = json.load(open(a.criteria))
        ev, known = [], {
            "max_open_critical": ("open_critical", "<="), "max_open_high": ("open_high", "<="), "min_executed_pct": ("executed_pct", ">="),
            "max_blocked": ("blocked", "<="), "min_pass_rate_of_executed_pct": ("pass_rate_of_executed_pct", ">="),
            "max_leakage_pct": ("leakage_pct", "<="), "max_reopen_rate_pct": ("reopen_rate_pct", "<="), "min_verified_req_pct": ("verified_pct", ">=")}
        for k, v in crit.items():
            if k in ("high_priority_values",):
                continue
            if k == "all_high_priority_reqs_verified":
                met = None if unver_high is None else (len(unver_high) == 0) if v else True
                ev.append({"criterion": k, "declared": v, "actual": None if unver_high is None else len(unver_high), "met": met if met is not None else "UNKNOWN (needs --reqs/--tests)"})
            elif k in known:
                key, op = known[k]
                val = actual.get(key)
                met = "UNKNOWN (input missing)" if val is None else (val <= v if op == "<=" else val >= v)
                ev.append({"criterion": k, "declared": v, "actual": val, "met": met})
            else:
                ev.append({"criterion": k, "declared": v, "met": "UNRECOGNISED criterion (not evaluated)"})
        out["criteria_evaluation"] = {"declared_by": "user", "results": ev,
                                      "all_met": all(e["met"] is True for e in ev) if ev else None,
                                      "unmet_or_unknown": [e["criterion"] for e in ev if e["met"] is not True]}
    else:
        out["criteria_evaluation"] = {"status": "NO_CRITERIA_DECLARED", "note": "Facts and flags only; propose exit criteria to the user for approval rather than assuming thresholds."}
    out["flags"] = flags
    out["warnings"] = ["Pass rate is computed over EXECUTED tests only and says nothing about untested requirements, test quality or defect severity.",
                       "Counts come from the supplied files; a missing row is invisible."]
    print(json.dumps(out, indent=1))


if __name__ == "__main__":
    main()
