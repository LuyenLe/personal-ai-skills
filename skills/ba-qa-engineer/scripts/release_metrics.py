#!/usr/bin/env python3
"""QA metrics and release-readiness evidence from CSV files (stdlib only). Prints JSON; exit 2 on input errors.

  release_metrics.py summary --results R.csv [--defects D.csv] [--reqs Q.csv --tests T.csv]
                             [--size N --size-unit KLOC] [--planned-tests N] [--criteria C.json]
                             [--severity-map S.json]

results  : test_id, status (PASS|FAIL|BLOCKED|NOT_RUN|SKIPPED; synonyms such as Passed/Failed/Untested are mapped)
defects  : defect_id, severity, status [, priority, found_in, reopened (Y/N or count), req_id, component]
reqs/tests: see rtm_check.py (reqs may carry priority, impact, likelihood as 1-5 ordinal scores).
           With --tests, every listed test WITHOUT a result row is counted NOT_RUN (a results export often lists only executed tests).
criteria : JSON of exit criteria DECLARED BY THE USER, e.g.
           {"max_open_critical":0,"max_open_high":0,"min_executed_pct":100,"max_blocked":0,
            "min_pass_rate_of_executed_pct":95,"max_leakage_pct":10,"max_reopen_rate_pct":15,"min_verified_req_pct":90,
            "all_high_priority_reqs_verified":true,"high_priority_values":["high","critical"]}
severity-map: JSON {"raw label": "Critical|High|Medium|Low"} for tracker vocabularies the tool does not know (e.g. {"P1":"Critical"}).
No built-in thresholds exist: with no criteria the output states NO_CRITERIA_DECLARED and reports facts/flags only.
A criterion whose input data could not be interpreted (unmapped severity/priority, unrecognised status, unknown found_in) evaluates to
UNKNOWN, never to met=true.
"""
import argparse, json, math, os, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rtm_check as rc  # noqa: E402

SEV = {"critical": "Critical", "blocker": "Critical", "showstopper": "Critical", "sev1": "Critical", "s1": "Critical", "1": "Critical",
       "high": "High", "major": "High", "sev2": "High", "s2": "High", "2": "High",
       "medium": "Medium", "normal": "Medium", "moderate": "Medium", "sev3": "Medium", "s3": "Medium", "3": "Medium",
       "low": "Low", "minor": "Low", "trivial": "Low", "sev4": "Low", "s4": "Low", "4": "Low"}
CANON = {"Critical", "High", "Medium", "Low"}
NOT_DEFECT = {"rejected", "duplicate", "invalid", "not_a_defect", "cannot_reproduce", "works_as_designed"}
CLOSED = {"closed", "verified", "done", "resolved_verified", "fixed_verified"}
PENDING_VERIFY = {"fixed", "resolved", "ready_for_retest", "ready_for_test"}
DEFERRED = {"deferred", "wontfix", "wont_fix", "accepted_risk", "waived", "postponed"}
OPENISH = {"new", "open", "assigned", "in_progress", "in_review", "reopened", "triaged", "confirmed", "blocked"}
PROD = {"production", "prod", "live", "customer", "field"}
PRE = {"test", "testing", "qa", "uat", "staging", "stage", "dev", "development", "review", "system_test", "integration", "regression", "sit",
       "pre_release", "prerelease", "internal", "unit", "code_review", "ci"}
LOW_PRIO = {"medium", "low", "normal", "minor", "trivial", "p3", "p4", "should", "could", "wont", "nice_to_have"}


def norm(s):
    return (s or "").strip().lower().replace(" ", "_").replace("'", "").replace("-", "_")


def pct(a, b):
    return round(100.0 * a / b, 1) if b else None


def load_json(path, what):
    try:
        return json.load(open(path, encoding="utf-8-sig"))
    except (OSError, ValueError) as e:
        rc.die(f"cannot read {what} {path}: {e}")


def sev_of(raw, custom):
    k = norm(raw)
    if raw in custom:
        return custom[raw]
    if k in custom:
        return custom[k]
    if k in SEV:
        return SEV[k]
    toks = [t for t in k.replace("_", " ").split() if t]
    hits = {SEV[t] for t in toks if t in SEV and not t.isdigit()}  # "1 - Critical" -> Critical; bare digits only when alone
    return hits.pop() if len(hits) == 1 else None


def defect_block(path, size, unit, custom):
    recs, rej = rc.load_csv(path, "defect_id", ("id",))
    ids = rc.dups(recs)
    sev_open, status_ct, unmapped, unknown_status, unknown_found = {}, {}, [], [], []
    label_map = {}  # raw severity label -> {"mapped_to", "how", "defects"}
    valid = escaped = prerel = reopened = ever_fixed = 0
    open_list, open_by_req = [], {}
    for r in recs:
        st = norm(r.get("status"))
        status_ct[st or "(blank)"] = status_ct.get(st or "(blank)", 0) + 1
        if st in NOT_DEFECT:
            continue
        valid += 1
        sv = sev_of(r.get("severity"), custom)
        raw_lab = (r.get("severity") or "").strip()
        how = "custom --severity-map" if (raw_lab in custom or norm(raw_lab) in custom) else ("exact built-in label" if norm(raw_lab) in SEV else ("token rule (label contains a known word)" if sv else "unmapped"))
        ent = label_map.setdefault(raw_lab or "(blank)", {"mapped_to": sv or "UNMAPPED", "how": how, "defects": []})
        ent["defects"].append(r["_id"])
        if sv is None:
            unmapped.append({"defect_id": r["_id"], "severity": r.get("severity")})
            sv = "UNMAPPED"
        known = st in CLOSED | PENDING_VERIFY | DEFERRED | OPENISH
        if not known:
            unknown_status.append({"defect_id": r["_id"], "status": r.get("status")})
        fi = norm(r.get("found_in"))
        if fi in PROD:
            escaped += 1
        elif fi in PRE:
            prerel += 1
        elif fi:
            unknown_found.append({"defect_id": r["_id"], "found_in": r.get("found_in")})
        ro = (r.get("reopened") or r.get("reopen_count") or "").strip().lower()
        was_reopened = ro in ("y", "yes", "true", "1") or (ro.isdigit() and int(ro) > 0) or st == "reopened"
        reopened += was_reopened
        if st in CLOSED | PENDING_VERIFY or was_reopened:
            ever_fixed += 1
        if st not in CLOSED:  # conservative: unknown, pending-verify and deferred still count as not closed
            kind = "deferred_or_waived" if st in DEFERRED else ("fixed_awaiting_retest" if st in PENDING_VERIFY else "open")
            b = sev_open.setdefault(sv, {"open": 0, "fixed_awaiting_retest": 0, "deferred_or_waived": 0, "unknown_status": 0})
            b["unknown_status" if not known else kind] += 1
            open_list.append({"defect_id": r["_id"], "severity": sv, "status": r.get("status"), "priority": r.get("priority", "")})
            if sv in ("Critical", "High", "UNMAPPED") and r.get("req_id"):
                for q in rc.split_ids(r["req_id"]):
                    open_by_req.setdefault(q, []).append(f"{r['_id']}({sv})")
    dens = {"value": None, "basis": "UNKNOWN: no --size given; defect density needs a size denominator (KLOC, function points, story points, pages...) of the SAME release the defects belong to, and a comparable baseline"}
    if size:
        dens = {"value": round(valid / size, 3), "unit": f"valid defects per {unit or 'size unit'}", "defects": valid, "size": size,
                "caveat": "assumes ALL listed defects belong to the release/size measured; defects of other releases inflate it"}
    known_found = escaped + prerel
    leak = ({"escaped_to_production": escaped, "found_before_release": prerel, "pct": pct(escaped, known_found),
             "basis": "escaped / (escaped + found before release), only rows whose found_in is recognised",
             "caveat": "Counts only defects that belong to the release being assessed (a production defect from an OLDER release is not leakage of this one); immature if production exposure is short.",
             "reliable": not unknown_found}
            if known_found else {"pct": None, "basis": "UNKNOWN: no recognised found_in values (needs production vs pre-release origin per defect)", "reliable": False})
    if unknown_found:
        leak["unrecognised_found_in"] = unknown_found
    return {
        "input": {"rows": len(recs), "rejected_rows": rej, "duplicate_defect_ids": ids, "status_counts": status_ct},
        "valid_defects_excluding_rejected_duplicate": valid,
        "not_closed_by_severity": sev_open, "not_closed_list": open_list,
        "unmapped_severity": unmapped, "severity_label_mapping": label_map,
        "unknown_status_treated_as_not_closed": unknown_status,
        "defect_density": dens, "leakage": leak,
        "reopen": {"reopened": reopened, "ever_fixed_or_closed": ever_fixed, "rate_pct": pct(reopened, ever_fixed),
                   "basis": "reopened / defects that reached fixed/resolved/closed at least once"},
        "_open_by_req": open_by_req,
    }


def num(v, name):
    if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
        rc.die(f"criterion {name} must be a finite number, got {v!r}")
    return v


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cmd", choices=["summary"])
    p.add_argument("--results", required=True); p.add_argument("--defects")
    p.add_argument("--reqs"); p.add_argument("--tests")
    p.add_argument("--size", type=float); p.add_argument("--size-unit"); p.add_argument("--planned-tests", type=int)
    p.add_argument("--criteria"); p.add_argument("--severity-map")
    a = p.parse_args()
    if bool(a.reqs) != bool(a.tests):
        rc.die("--reqs and --tests must be given together")
    if a.size is not None and (not math.isfinite(a.size) or a.size <= 0):
        rc.die("--size must be a finite number > 0")
    crit = load_json(a.criteria, "criteria") if a.criteria else None
    if crit is not None and not isinstance(crit, dict):
        rc.die("criteria JSON must be an object")
    custom = load_json(a.severity_map, "severity map") if a.severity_map else {}
    if custom and (not isinstance(custom, dict) or any(v not in CANON for v in custom.values())):
        rc.die("severity map values must be one of Critical/High/Medium/Low")

    res, rejected_status = rc.results_map(a.results)
    res_recs, rej = rc.load_csv(a.results, "test_id", ("id",))
    dupe = [d["id"] for d in rc.dups(res_recs)]
    universe = dict(res)
    conflicts = sorted({r["test_id"] for r in rejected_status if str(r.get("reason", "")).startswith("duplicate result with different status")})
    for r in rejected_status:  # unrecognised-status rows are NOT_RUN in every mode (never dropped from the denominator)
        if str(r.get("reason", "")).startswith("unrecognised") and r.get("test_id") and r["test_id"] not in universe:
            universe[r["test_id"]] = "NOT_RUN"
    no_row = []
    links = {}
    if a.tests:
        tests, _ = rc.load_csv(a.tests, "test_id", ("id",))
        links = rc.tests_links(tests)
        for t in links:
            if t not in universe:
                universe[t] = "NOT_RUN"; no_row.append(t)
    counts = {"PASS": 0, "FAIL": 0, "BLOCKED": 0, "NOT_RUN": 0, "SKIPPED": 0}
    for s in universe.values():
        counts[s] += 1
    bad_rows = [r for r in rejected_status if "status" in r or "reason" in r]
    unrec = [r for r in rejected_status if r.get("reason", "").startswith("unrecognised")]
    total = len(universe)
    executed = counts["PASS"] + counts["FAIL"]
    out = {"execution": {
        "tests_counted": total, "counts": counts, "distribution_pct": {k: pct(v, total) for k, v in counts.items()},
        "executed": executed, "executed_pct_of_total": pct(executed, total),
        "pass_rate_of_executed_pct": None if unrec else pct(counts["PASS"], executed),
        "failed_tests": sorted(t for t, s in universe.items() if s == "FAIL"), "blocked_tests": sorted(t for t, s in universe.items() if s == "BLOCKED"),
        "tests_without_result_row_counted_NOT_RUN": sorted(no_row),
        "results_for_tests_not_in_tests_file": sorted(t for t in res if links and t not in links),
        "input": {"rejected_rows": rej + bad_rows, "duplicate_test_ids": sorted(set(dupe))}}}
    if unrec:
        out["execution"]["pass_rate_note"] = f"UNKNOWN: {len(unrec)} result row(s) have an unrecognised status and are counted as NOT_RUN; fix the vocabulary first"
    flags, actual, blockers = [], {}, {}
    if unrec:
        flags.append(f"{len(unrec)} result row(s) with unrecognised status: pass rate withheld (UNKNOWN); map the vocabulary and rerun")
        for k in ("pass_rate_of_executed_pct",):
            blockers[k] = "unrecognised result statuses"
    if bad_rows and not unrec:
        flags.append("some result rows were rejected (see execution.input.rejected_rows)")
    if dupe:
        flags.append(f"duplicate test ids in results {sorted(set(dupe))}: conflicting statuses resolve to the WORST ({rc.WORST_RULE}), never by row order")
    if conflicts:
        flags.append(f"{len(conflicts)} test(s) have conflicting duplicate results {conflicts}: every criterion that depends on results is UNKNOWN until the vendor states which row is valid")
        per_t = {}
        for r in res_recs:
            st_ = rc.norm_status(r.get("status"))
            if st_:
                per_t.setdefault(r["_id"], set()).add(st_)
        spans = lambda sts: len({x in ("PASS", "FAIL") for x in sts}) > 1  # conflict between executed and not-executed
        exec_conflict = any(spans(per_t[t]) for t in conflicts if t in per_t)
        for k in ("pass_rate_of_executed_pct", "verified_pct", "all_high_priority_reqs_verified") + (("executed_pct", "blocked") if exec_conflict else ()):
            blockers[k] = "conflicting duplicate result rows"
    if no_row:
        flags.append(f"{len(no_row)} test(s) in the tests file have no result row: counted NOT_RUN")
    actual["executed_pct"] = pct(executed, total)
    actual["blocked"] = counts["BLOCKED"]
    actual["pass_rate_of_executed_pct"] = None if unrec else pct(counts["PASS"], executed)
    if counts["FAIL"]:
        flags.append(f"{counts['FAIL']} failed test(s) (list in execution.failed_tests)")
    if counts["BLOCKED"]:
        flags.append(f"{counts['BLOCKED']} blocked test(s): their risk is unmeasured, not zero")
    if counts["NOT_RUN"] + counts["SKIPPED"]:
        flags.append(f"{counts['NOT_RUN'] + counts['SKIPPED']} test(s) not run/skipped: the pass rate does not describe them")
    if a.planned_tests:
        designed = len(links) if links else len(res)
        out["test_design_progress"] = {"designed": designed, "planned": a.planned_tests, "pct": pct(designed, a.planned_tests),
                                       "basis": "distinct tests present in the supplied files / planned count given by the user (design progress, not code coverage)"}
    open_by_req = {}
    if a.defects:
        d = defect_block(a.defects, a.size, a.size_unit, custom)
        open_by_req = d.pop("_open_by_req")
        out["defects"] = d
        nc = d["not_closed_by_severity"]
        cnt = lambda sv: sum(nc.get(sv, {}).values())
        actual.update({"open_critical": cnt("Critical"), "open_high": cnt("High"), "leakage_pct": d["leakage"].get("pct"), "reopen_rate_pct": d["reopen"]["rate_pct"]})
        for sv in ("Critical", "High"):
            if cnt(sv):
                flags.append(f"{cnt(sv)} {sv} defect(s) not closed (open, awaiting retest, deferred or unknown status)")
        if d["input"]["rows"] == 0:
            flags.append("defects file has no rows: an empty export is not evidence of zero defects")
            for k in ("open_critical", "open_high", "leakage_pct", "reopen_rate_pct"):
                blockers[k] = "defects file has no rows"
        if d["input"]["duplicate_defect_ids"]:
            flags.append(f"duplicate defect ids {[x['id'] for x in d['input']['duplicate_defect_ids']]}: both rows are counted; confirm which is current")
        lm = d.get("severity_label_mapping", {})
        mixed = [k for k, v in lm.items() if k.strip().lower() not in ("critical", "high", "medium", "low")]
        if len(lm) > 1 and mixed:
            flags.append("severity labels are not uniform; the tool mapped " + "; ".join(f"{k!r} -> {lm[k]['mapped_to']} ({lm[k]['how']})" for k in mixed) + ". Report this mapping as a data-quality finding and have the owner confirm it (or supply --severity-map)")
        if d["unmapped_severity"]:
            flags.append(f"{len(d['unmapped_severity'])} defect(s) with unmapped severity {sorted({u['severity'] for u in d['unmapped_severity']})}: Critical/High counts are NOT reliable; supply --severity-map")
            for k in ("open_critical", "open_high"):
                blockers[k] = "unmapped defect severities"
        if d["unknown_status_treated_as_not_closed"]:
            flags.append("some defects have an unknown status: treated as not closed; confirm the tracker's vocabulary")
        if not d["leakage"].get("reliable", False):
            blockers["leakage_pct"] = "found_in missing or contains unrecognised values"
            if d["leakage"].get("unrecognised_found_in"):
                flags.append("some defects have an unrecognised found_in value: leakage is NOT reliable")
    unver_high = None
    if a.reqs:
        reqs_all, _ = rc.load_csv(a.reqs, "req_id", ("id",))
        reqs, seenr, dup_req = [], set(), {}
        for r in reqs_all:
            if r["_id"] not in seenr:
                seenr.add(r["_id"]); reqs.append(r)
            else:
                dup_req.setdefault(r["_id"], []).append(r)
        if dup_req:
            flags.append(f"duplicate requirement ids {sorted(dup_req)}: first row used for counts; high-priority verification is UNKNOWN until duplicates are resolved")
            blockers["all_high_priority_reqs_verified"] = "duplicate requirement ids"
        explicit_hp = isinstance(crit, dict) and "high_priority_values" in crit
        hp_raw = crit.get("high_priority_values") if explicit_hp else ["high", "critical"]
        if not isinstance(hp_raw, list) or not all(isinstance(x, str) for x in hp_raw):
            rc.die("high_priority_values must be a list of strings")
        hp = {norm(x) for x in hp_raw}
        lp_raw = crit.get("low_priority_values", []) if isinstance(crit, dict) else []
        if not isinstance(lp_raw, list) or not all(isinstance(x, str) for x in lp_raw):
            rc.die("low_priority_values must be a list of strings")
        low = LOW_PRIO | {norm(x) for x in lp_raw}
        pr_vals = {norm(r.get("priority")) for r in reqs}
        matched = [r for r in reqs if norm(r.get("priority")) in hp]
        # every priority value (including blank) must be classified as high (declared) or low (default list / declared); otherwise UNKNOWN
        unclassified = sorted(("(blank)" if not v else v) for v in pr_vals if v not in hp and v not in low)
        prio_ok = bool(matched) and not unclassified
        per = {r["_id"]: [] for r in reqs}
        for tid, rl in links.items():
            for q in rl:
                if q in per:
                    per[q].append(tid)
        verified, tot_exp, unv_exp, rows, unver_high = 0, 0, 0, [], []
        scored = bool(reqs) and all(r.get("impact", "").isdigit() and r.get("likelihood", "").isdigit() for r in reqs)
        for r in reqs:
            ts = per[r["_id"]]
            st = [universe.get(t, "NOT_RUN") for t in ts]
            tests_ok = bool(ts) and all(s == "PASS" for s in st)
            od = open_by_req.get(r["_id"], [])
            ok = tests_ok and not od
            verified += ok
            exp = int(r["impact"]) * int(r["likelihood"]) if scored else None
            if scored:
                tot_exp += exp
                unv_exp += 0 if ok else exp
            if not ok:
                why = "no linked test" if not ts else ("linked tests not all PASS: " + ",".join(f"{t}={s}" for t, s in zip(ts, st)) if not tests_ok else "")
                if od:
                    why = (why + "; " if why else "") + "open/unverified Critical-High defect(s): " + ",".join(od)
                rows.append({"req_id": r["_id"], "priority": r.get("priority", ""), "state": "VERIFIED_WITH_OPEN_DEFECT" if tests_ok else "NOT_VERIFIED", "why": why})
                if norm(r.get("priority")) in hp:
                    unver_high.append(r["_id"])
        out["requirements"] = {"total": len(reqs), "verified": verified, "verified_pct": pct(verified, len(reqs)),
                               "definition": "verified = at least one linked test, ALL linked tests PASS, and no open/unverified Critical or High defect linked via defects.req_id",
                               "not_verified": rows, "unverified_high_priority": unver_high,
                               "high_priority_values_used": sorted(hp), "high_priority_requirements_matched": len(matched),
                               "note": "Link existence and a pass are NOT proof of adequate testing."}
        if not matched:
            flags.append(f"no requirement matched high_priority_values {sorted(hp)} (priorities present: {sorted(pr_vals)}): high-priority verification UNKNOWN; list your vocabulary in criteria.high_priority_values")
        if unclassified:
            flags.append(f"requirement priorities {unclassified} are neither declared high nor known/declared low: high-priority verification UNKNOWN; list them in criteria.high_priority_values or criteria.low_priority_values")
        if not prio_ok:
            blockers["all_high_priority_reqs_verified"] = "priority vocabulary not matched/unclassified"
        if scored:
            out["risk_exposure"] = {"total_score": tot_exp, "unverified_score": unv_exp, "unverified_share_pct": pct(unv_exp, tot_exp),
                                    "basis": "sum of impact x likelihood (user-supplied ordinal 1-5 scores); a relative indicator, not a probability or money value"}
        actual["verified_pct"] = pct(verified, len(reqs))
        if unver_high:
            flags.append(f"{len(unver_high)} high-priority requirement(s) not verified: {unver_high}")
    if crit is not None:
        known = {"max_open_critical": ("open_critical", "<="), "max_open_high": ("open_high", "<="), "min_executed_pct": ("executed_pct", ">="),
                 "max_blocked": ("blocked", "<="), "min_pass_rate_of_executed_pct": ("pass_rate_of_executed_pct", ">="),
                 "max_leakage_pct": ("leakage_pct", "<="), "max_reopen_rate_pct": ("reopen_rate_pct", "<="), "min_verified_req_pct": ("verified_pct", ">=")}
        ev = []
        for k, v in crit.items():
            if k in ("high_priority_values", "low_priority_values"):
                continue
            if k == "all_high_priority_reqs_verified":
                if not isinstance(v, bool):
                    rc.die("all_high_priority_reqs_verified must be true/false")
                if unver_high is None:
                    met = "UNKNOWN (needs --reqs/--tests)"
                elif "all_high_priority_reqs_verified" in blockers:
                    met = "UNKNOWN (" + blockers["all_high_priority_reqs_verified"] + ")"
                else:
                    met = (len(unver_high) == 0) if v else True
                ev.append({"criterion": k, "declared": v, "actual": None if unver_high is None else len(unver_high), "met": met})
            elif k in known:
                key, op = known[k]
                num(v, k)
                val = actual.get(key)
                if key in blockers:
                    met = f"UNKNOWN ({blockers[key]})"
                    if op == "<=" and key in ("open_critical", "open_high") and val is not None and val > v and blockers[key] == "unmapped defect severities":
                        # unmapped rows can only ADD to the count: the criterion is already violated on the mapped rows alone
                        ev.append({"criterion": k, "declared": v, "actual": val, "met": met + "; already VIOLATED on mapped rows (lower bound)", "violated_on_known_rows": True})
                        continue
                elif val is None:
                    met = "UNKNOWN (input missing)"
                else:
                    met = (val <= v) if op == "<=" else (val >= v)
                ev.append({"criterion": k, "declared": v, "actual": val, "met": met})
            else:
                ev.append({"criterion": k, "declared": v, "met": "UNRECOGNISED criterion (not evaluated)"})
        out["criteria_evaluation"] = {"declared_by": "user", "results": ev, "all_met": all(e["met"] is True for e in ev) if ev else None,
                                      "unmet_or_unknown": [e["criterion"] for e in ev if e["met"] is not True]}
    else:
        out["criteria_evaluation"] = {"status": "NO_CRITERIA_DECLARED", "note": "Facts and flags only; propose exit criteria to the user for approval rather than assuming thresholds."}
    out["flags"] = flags
    out["warnings"] = ["Pass rate is computed over EXECUTED tests only and says nothing about untested requirements, test quality or defect severity.",
                       "Counts come from the supplied files; a missing row is invisible unless --tests lists the planned tests."]
    print(json.dumps(out, indent=1, allow_nan=False))


if __name__ == "__main__":
    main()
