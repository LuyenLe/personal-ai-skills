#!/usr/bin/env python3
"""Screen an OHLC(V) CSV for data-quality problems. Standard library only.

Usage: python3 audit_data.py data.csv [--ts-col timestamp] [--gap-mult 3] [--outlier-mad 10] [--json]

Findings are SCREENING signals for a human/auditor to classify. Thresholds are
tunable screening parameters, NOT acceptance criteria. Nothing is deleted or
modified; outliers are reported as REVIEW, never as errors.
Expected columns (case-insensitive): timestamp, open, high, low, close; optional volume, spread.
"""
import argparse, csv, hashlib, json, math, statistics, sys
from datetime import datetime, timedelta, timezone
from collections import Counter

def parse_ts(s):
    s = s.strip()
    if s.isdigit() and len(s) in (10, 13):  # epoch seconds / ms
        v = int(s) / (1000 if len(s) == 13 else 1)
        return datetime.fromtimestamp(v, tz=timezone.utc), True
    for fmt in ("%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y.%m.%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d"):
        try:
            return datetime.strptime(s, fmt), False
        except ValueError:
            pass
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        return d, d.tzinfo is not None
    except ValueError:
        return None, False

def num(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError):
        return None

def audit(path, ts_col="timestamp", gap_mult=3.0, outlier_mad=10.0):
    with open(path, "rb") as fh:
        raw = fh.read()
    out = {"file": path, "sha256": hashlib.sha256(raw).hexdigest(), "findings": [], "stats": {}}
    F = out["findings"]
    def add(code, severity, msg, rows=None, klass="Data problem"):
        F.append({"code": code, "severity": severity, "class": klass, "message": msg,
                  "row_numbers": (rows or [])[:20], "count": len(rows) if rows is not None else None})
    rdr = csv.DictReader(raw.decode("utf-8-sig").splitlines())
    cols = {c.lower().strip(): c for c in (rdr.fieldnames or [])}
    need = [ts_col, "open", "high", "low", "close"]
    missing = [c for c in need if c not in cols]
    if missing:
        add("SCHEMA_MISSING_COLUMNS", "critical", f"Missing required columns: {missing}; found {list(cols)}")
        return out
    rows = []
    for i, r in enumerate(rdr, start=2):  # row 1 = header
        rows.append((i, {k: r[v] for k, v in cols.items()}))
    out["stats"]["rows"] = len(rows)
    if not rows:
        add("EMPTY_FILE", "critical", "No data rows"); return out
    bad_ts, ts_list, tz_aware_flags = [], [], []
    bad_num, nonpos, ohlc_bad = [], [], []
    O = []
    for i, r in rows:
        t, aware = parse_ts(r[ts_col])
        if t is None: bad_ts.append(i)
        else: tz_aware_flags.append(aware)
        ts_list.append((i, t))
        vals = [num(r[c]) for c in ("open", "high", "low", "close")]
        if any(v is None for v in vals):
            bad_num.append(i); continue
        o, h, l, c = vals
        if min(vals) <= 0: nonpos.append(i)
        if h < l or h < max(o, c) or l > min(o, c): ohlc_bad.append(i)
        O.append((i, o, h, l, c, num(r.get("volume", "")), num(r.get("spread", ""))))
    if bad_ts: add("TIMESTAMP_UNPARSEABLE", "high", "Unparseable timestamps", bad_ts)
    if bad_num: add("MISSING_OR_NONNUMERIC_PRICE", "high", "Missing/non-numeric/non-finite OHLC values", bad_num)
    if nonpos: add("NONPOSITIVE_PRICE", "high", "Price <= 0 (valid only for instruments that can go negative; verify)", nonpos)
    if ohlc_bad: add("OHLC_INCONSISTENT", "high", "High < max(open,close) or Low > min(open,close) or High < Low", ohlc_bad)
    if tz_aware_flags and len(set(tz_aware_flags)) > 1:
        add("TIMEZONE_MIXED", "high", "Mix of timezone-aware and naive timestamps")
    elif tz_aware_flags and not tz_aware_flags[0]:
        add("TIMEZONE_UNKNOWN", "medium", "Timestamps are timezone-naive; timezone/DST/broker server time is UNKNOWN until provided", klass="Lack of evidence")
    valid = [(i, t) for i, t in ts_list if t is not None]
    # Normalize to naive for comparisons
    def nv(t): return t.replace(tzinfo=None) if t.tzinfo else t
    cnt = Counter(nv(t) for _, t in valid)
    dups = [i for i, t in valid if cnt[nv(t)] > 1]
    if dups: add("DUPLICATE_TIMESTAMPS", "high", "Duplicate timestamps (could be duplicate records OR conflicting versions)", dups)
    back = [valid[k][0] for k in range(1, len(valid)) if nv(valid[k][1]) < nv(valid[k - 1][1])]
    if back: add("NOT_CHRONOLOGICAL", "high", "Timestamps go backwards (sort order / merge error)", back)
    uniq = sorted(set(nv(t) for _, t in valid))
    if len(uniq) > 2:
        deltas = [(uniq[k] - uniq[k - 1]).total_seconds() for k in range(1, len(uniq))]
        step = Counter(deltas).most_common(1)[0][0]
        out["stats"]["inferred_bar_seconds"] = step
        share = Counter(deltas)[step] / len(deltas)
        out["stats"]["share_of_deltas_equal_to_modal_step"] = round(share, 4)
        gaps = [(uniq[k - 1], uniq[k]) for k, d in enumerate(deltas, start=1) if d > gap_mult * step]
        if gaps:
            sizes = Counter(round((b - a).total_seconds() / 3600, 1) for a, b in gaps)
            out["stats"]["gap_hours_histogram_top"] = sizes.most_common(8)
            wk = sum(1 for a, b in gaps if (a.weekday() == 4 and b.weekday() in (6, 0)) or (a.weekday() == 5) or (b - a) >= timedelta(hours=40))
            add("GAPS_PRESENT", "medium",
                f"{len(gaps)} gaps > {gap_mult}x modal step ({step:.0f}s); {wk} look like weekend-length closures (likely market closed, VERIFY against the instrument's calendar). First: {gaps[0][0]} -> {gaps[0][1]}",
                klass="Data problem or market closure - classify")
        small = [(a, b) for k, (a, b) in enumerate(zip(uniq, uniq[1:])) if (b - a).total_seconds() < step]
        if small: add("IRREGULAR_SUBSTEP_BARS", "low", f"{len(small)} bars closer than the modal step", klass="Data problem or resampling artifact")
    # Price-level screens (REVIEW only)
    rets = []
    for k in range(1, len(O)):
        if O[k - 1][4] > 0 and O[k][4] > 0:
            rets.append((O[k][0], math.log(O[k][4] / O[k - 1][4])))
    if len(rets) > 20:
        vals = [r for _, r in rets]
        med = statistics.median(vals); mad = statistics.median(abs(v - med) for v in vals) or 1e-12
        out_rows = [i for i, r in rets if abs(r - med) / (1.4826 * mad) > outlier_mad]
        if out_rows:
            add("RETURN_OUTLIERS_REVIEW", "medium",
                f"{len(out_rows)} close-to-close returns beyond {outlier_mad} robust-sigma (MAD). REVIEW ONLY: could be real events (news/gap) or bad ticks; do not delete without justification",
                out_rows, klass="Review - undetermined")
    frozen = [O[k][0] for k in range(len(O)) if O[k][1] == O[k][2] == O[k][3] == O[k][4]]
    if frozen: add("FLAT_BARS", "low", "Bars with O=H=L=C (no range): illiquid period, fill-forward, or feed freeze", frozen, klass="Data problem or market closure - classify")
    stale = 0; run = 1; stale_rows = []
    for k in range(1, len(O)):
        if O[k][4] == O[k - 1][4] and O[k][1] == O[k][4] == O[k][2] == O[k][3]:
            run += 1
            if run == 5: stale_rows.append(O[k][0])
        else: run = 1
    if stale_rows: add("STALE_REPEATED_BARS", "medium", "5+ consecutive identical flat bars (possible forward-filled data)", stale_rows)
    vol = [o[5] for o in O if o[5] is not None]
    if "volume" in cols:
        neg = [o[0] for o in O if o[5] is not None and o[5] < 0]
        zero = [o[0] for o in O if o[5] == 0]
        if neg: add("NEGATIVE_VOLUME", "high", "Negative volume", neg)
        if zero: add("ZERO_VOLUME", "low", "Zero-volume bars (may be tick-volume feed or no trades)", zero, klass="Review - undetermined")
    if "spread" in cols:
        sp = [o[6] for o in O if o[6] is not None]
        negsp = [o[0] for o in O if o[6] is not None and o[6] < 0]
        if negsp: add("NEGATIVE_SPREAD", "high", "Negative spread", negsp)
        if len(sp) > 20:
            med = statistics.median(sp); mad = statistics.median(abs(s - med) for s in sp)
            if mad > 0:
                hi = [o[0] for o in O if o[6] is not None and (o[6] - med) / (1.4826 * mad) > outlier_mad]
                basis = f"> {outlier_mad} robust-sigma above median"
            else:  # MAD == 0 (constant/near-constant spread): robust sigma undefined, fall back to ratio vs median
                hi = [o[0] for o in O if o[6] is not None and med > 0 and o[6] > 5 * med]
                basis = "> 5x the median spread (MAD is 0, spread is near-constant)"
            if hi: add("SPREAD_SPIKES_REVIEW", "medium", f"{len(hi)} spread values {basis}; backtests using a constant spread overstate executability", hi, klass="Review - undetermined")
            out["stats"]["spread_min_med_max"] = [min(sp), med, max(sp)]
        else:
            add("SPREAD_COLUMN_SPARSE", "low", "Spread column present but mostly empty", klass="Lack of evidence")
    else:
        add("NO_SPREAD_DATA", "medium", "No spread column: spread/cost realism cannot be checked from this file", klass="Lack of evidence")
    out["stats"]["first_ts"] = str(nv(valid[0][1])) if valid else None
    out["stats"]["last_ts"] = str(nv(valid[-1][1])) if valid else None
    out["stats"]["finding_count"] = len(F)
    return out

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--ts-col", default="timestamp")
    ap.add_argument("--gap-mult", type=float, default=3.0); ap.add_argument("--outlier-mad", type=float, default=10.0)
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    res = audit(a.csv, a.ts_col.lower(), a.gap_mult, a.outlier_mad)
    if a.json: print(json.dumps(res, indent=2, default=str)); return
    print(f"File: {res['file']}\nSHA256: {res['sha256']}")
    for k, v in res["stats"].items(): print(f"  {k}: {v}")
    print(f"Findings: {len(res['findings'])}")
    for f in res["findings"]:
        print(f"[{f['severity'].upper()}] {f['code']} ({f['class']}): {f['message']}" + (f" | count={f['count']} rows={f['row_numbers']}" if f['count'] else ""))
if __name__ == "__main__": main()
