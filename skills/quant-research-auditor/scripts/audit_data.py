#!/usr/bin/env python3
"""Screen an OHLC(V) CSV for data-quality problems. Standard library only.

Usage: python3 audit_data.py data.csv [--ts-col timestamp] [--delimiter ;] [--encoding utf-8-sig]
                             [--dayfirst] [--gap-mult 3] [--outlier-mad 10] [--json]

Findings are SCREENING signals for a human/auditor to classify (no data is deleted or modified).
Numeric settings are tunable screening parameters, NOT acceptance criteria. Fixed internal screens (documented
in each finding message): 5+ identical flat bars, spread > 5x median when spread MAD is 0, weekend-like gap = 40h+.
Expected columns (case-insensitive): timestamp (or separate date + time columns, as in MT4 exports), open, high, low,
close; optional volume, spread. Timestamps: ISO, 'YYYY.MM.DD HH:MM', d/m/Y or m/d/Y (use --dayfirst for d/m),
epoch seconds/milliseconds (float ok). Aware timestamps are converted to UTC before comparison.
NOT covered (needs other tools): tick-level bad ticks, multi-timeframe consistency (use `resample-check`), vendor adjustments.
"""
import argparse, csv, hashlib, io, json, math, statistics, sys
from datetime import datetime, timedelta, timezone
from collections import Counter

def parse_ts(s, dayfirst=False):
    """-> (naive_datetime (UTC if input was tz-aware), aware_flag, utc_offset_seconds|None) or (None, False, None)."""
    s = (s or "").strip()
    if not s: return None, False, None
    try:
        v = float(s)
        if v > 1e11: v /= 1000.0           # epoch ms
        if 1e8 < v < 4e9: return datetime.fromtimestamp(v, tz=timezone.utc).replace(tzinfo=None), True, 0
    except ValueError: pass
    fmts = ["%Y-%m-%d %H:%M:%S", "%Y-%m-%d %H:%M", "%Y.%m.%d %H:%M:%S", "%Y.%m.%d %H:%M", "%Y-%m-%dT%H:%M:%S", "%Y-%m-%d", "%Y.%m.%d"]
    dm = ["%d/%m/%Y %H:%M:%S", "%d/%m/%Y %H:%M", "%d/%m/%Y"]; md = ["%m/%d/%Y %H:%M:%S", "%m/%d/%Y %H:%M", "%m/%d/%Y"]
    for fmt in fmts + (dm + md if dayfirst else md + dm):
        try: return datetime.strptime(s, fmt), False, None
        except ValueError: pass
    try:
        d = datetime.fromisoformat(s.replace("Z", "+00:00"))
        if d.tzinfo is not None:
            off = int(d.utcoffset().total_seconds()); return d.astimezone(timezone.utc).replace(tzinfo=None), True, off
        return d, False, None
    except ValueError: return None, False, None

import re as _re
_SLASH = _re.compile(r"^\s*(\d{1,2})/(\d{1,2})/(\d{4})")
def detect_slash_convention(strings):
    """For d/m/Y vs m/d/Y strings: 'dayfirst' (some first field > 12), 'monthfirst' (some second field > 12),
    'ambiguous' (all fields <= 12: cannot tell), 'inconsistent' (both kinds present) or None (no slash dates)."""
    a = b = n = 0
    for x in strings:
        m = _SLASH.match(x or "")
        if m:
            n += 1; a += int(m.group(1)) > 12; b += int(m.group(2)) > 12
    if not n: return None
    if a and b: return "inconsistent"
    return "dayfirst" if a else ("monthfirst" if b else "ambiguous")

def num(x):
    try:
        v = float(x)
        return v if math.isfinite(v) else None
    except (TypeError, ValueError): return None

def audit(path, ts_col="timestamp", gap_mult=3.0, outlier_mad=10.0, delimiter=None, encoding="utf-8-sig", dayfirst=False):
    with open(path, "rb") as fh: raw = fh.read()
    out = {"file": path, "sha256": hashlib.sha256(raw).hexdigest(), "findings": [], "stats": {}}
    F = out["findings"]
    def add(code, severity, msg, rows=None, klass="Data problem"):
        F.append({"code": code, "severity": severity, "class": klass, "message": msg, "row_numbers": (rows or [])[:20], "count": len(rows) if rows is not None else None})
    try: text = raw.decode(encoding)
    except UnicodeDecodeError:
        text = raw.decode("latin-1"); add("ENCODING_NOT_" + encoding.upper().replace("-", "_"), "low", f"File is not valid {encoding}; decoded as latin-1 (check for corrupted characters)")
    if delimiter is None:
        try: delimiter = csv.Sniffer().sniff(text[:4096], delimiters=",;\t|").delimiter
        except csv.Error: delimiter = ","
    out["stats"]["delimiter"] = delimiter
    rd = list(csv.reader(io.StringIO(text, newline=""), delimiter=delimiter))
    if not rd: add("EMPTY_FILE", "critical", "No content"); return out
    hdr = [h.strip().lower() for h in rd[0]]
    if len(set(hdr)) != len(hdr):
        add("DUPLICATE_HEADERS", "critical", f"Duplicate column names {sorted({h for h in hdr if hdr.count(h) > 1})}: cannot tell which column is real"); return out
    ix = {h: i for i, h in enumerate(hdr)}
    combine = False
    if ts_col not in ix and "date" in ix and "time" in ix: combine = True
    need = ([ts_col] if not combine else ["date", "time"]) + ["open", "high", "low", "close"]
    missing = [c for c in need if c not in ix]
    if missing: add("SCHEMA_MISSING_COLUMNS", "critical", f"Missing required columns: {missing}; found {hdr} (delimiter {delimiter!r})"); return out
    rows = []; ragged = []
    for i, r in enumerate(rd[1:], start=2):
        if not any(c.strip() for c in r): continue
        if len(r) != len(hdr): ragged.append(i)
        g = lambda name: (r[ix[name]] if name in ix and ix[name] < len(r) else "")
        rows.append((i, {"_ts": (g("date") + " " + g("time")).strip() if combine else g(ts_col), "open": g("open"), "high": g("high"), "low": g("low"), "close": g("close"),
                         "volume": g("volume"), "spread": g("spread")}))
    if ragged: add("RAGGED_ROWS", "medium", "Rows whose field count differs from the header (extra/missing delimiters, unquoted decimal commas?)", ragged)
    out["stats"]["rows"] = len(rows)
    if not rows: add("EMPTY_FILE", "critical", "No data rows"); return out
    conv = detect_slash_convention([r["_ts"] for _, r in rows])
    if conv == "dayfirst": dayfirst = True
    elif conv == "monthfirst": dayfirst = False
    elif conv == "ambiguous" and not dayfirst: add("DATE_FORMAT_AMBIGUOUS", "high", "Slash dates where every field is <=12: day/month order cannot be determined from the data; confirm with the source and rerun with --dayfirst if d/m/Y (parsed as m/d/Y meanwhile)", klass="Lack of evidence")
    elif conv == "inconsistent": add("DATE_FORMAT_INCONSISTENT", "high", "Slash dates contain both first-field>12 and second-field>12 values: mixed or corrupted date formats")
    out["stats"]["slash_date_convention"] = conv
    bad_ts, valid, aware_flags, offsets = [], [], [], set()
    bad_num, nonpos, ohlc_bad, O = [], [], [], []
    for i, r in rows:
        t, aware, off = parse_ts(r["_ts"], dayfirst)
        if t is None: bad_ts.append(i)
        else: valid.append((i, t, r["_ts"])); aware_flags.append(aware); offsets.add(off) if aware else None
        vals = [num(r[c]) for c in ("open", "high", "low", "close")]
        if any(v is None for v in vals): bad_num.append(i); continue
        o, h, l, c = vals
        if min(vals) <= 0: nonpos.append(i)
        if h < l or h < max(o, c) or l > min(o, c): ohlc_bad.append(i)
        O.append((i, o, h, l, c, num(r["volume"]), num(r["spread"])))
    if bad_ts: add("TIMESTAMP_UNPARSEABLE", "high", "Unparseable timestamps (format? try --dayfirst / --delimiter / --ts-col)", bad_ts)
    if bad_num: add("MISSING_OR_NONNUMERIC_PRICE", "high", "Missing/non-numeric/non-finite OHLC values", bad_num)
    if nonpos: add("NONPOSITIVE_PRICE", "high", "Price <= 0 (valid only for instruments that can go negative; verify)", nonpos)
    if ohlc_bad: add("OHLC_INCONSISTENT", "high", "High < max(open,close) or Low > min(open,close) or High < Low", ohlc_bad)
    if aware_flags and len(set(aware_flags)) > 1: add("TIMEZONE_MIXED", "high", "Mix of timezone-aware and naive timestamps")
    elif aware_flags and not aware_flags[0]:
        add("TIMEZONE_UNKNOWN", "medium", "Timestamps are timezone-naive; timezone/DST/broker server time is UNKNOWN until provided", klass="Lack of evidence")
    if len(offsets) > 1: add("TIMEZONE_MULTIPLE_OFFSETS", "low", f"Multiple UTC offsets present {sorted(offsets)} (DST change?). Timestamps were converted to UTC before comparisons")
    cnt = Counter(t for _, t, _ in valid)
    dup_rows = [i for i, t, _ in valid if cnt[t] > 1]
    if dup_rows:
        by = {}
        for i, r in rows:
            t = parse_ts(r["_ts"], dayfirst)[0]
            if t is not None and cnt[t] > 1: by.setdefault(t, set()).add(tuple(r[c] for c in ("open", "high", "low", "close", "volume")))
        conflicting = sum(1 for v in by.values() if len(v) > 1)
        add("DUPLICATE_TIMESTAMPS", "high", f"Duplicate timestamps: {len(by)} distinct times, {conflicting} with CONFLICTING OHLCV values (the rest are identical copies)", dup_rows)
    back = [valid[k][0] for k in range(1, len(valid)) if valid[k][1] < valid[k - 1][1]]
    if back: add("NOT_CHRONOLOGICAL", "high", "Timestamps go backwards (sort order / merge error)", back)
    uniq = sorted(cnt)
    if len(uniq) > 2:
        deltas = [(uniq[k] - uniq[k - 1]).total_seconds() for k in range(1, len(uniq))]
        step = Counter(deltas).most_common(1)[0][0]
        out["stats"]["inferred_bar_seconds"] = step
        out["stats"]["share_of_deltas_equal_to_modal_step"] = round(Counter(deltas)[step] / len(deltas), 4)
        gaps = [(uniq[k - 1], uniq[k]) for k, d in enumerate(deltas, start=1) if d > gap_mult * step]
        if gaps:
            out["stats"]["gap_hours_histogram_top"] = Counter(round((b - a).total_seconds() / 3600, 1) for a, b in gaps).most_common(8)
            wk = sum(1 for a, b in gaps if (a.weekday() == 4 and b.weekday() in (6, 0)) or a.weekday() == 5 or (b - a) >= timedelta(hours=40))
            add("GAPS_PRESENT", "medium", f"{len(gaps)} gaps > {gap_mult}x modal step ({step:.0f}s); {wk} look like weekend-length closures (heuristic: Fri->Sun/Mon, starts Saturday, or >=40h; VERIFY against the instrument's calendar). First: {gaps[0][0]} -> {gaps[0][1]}",
                klass="Data problem or market closure - classify")
        small = [1 for a, b in zip(uniq, uniq[1:]) if (b - a).total_seconds() < step]
        if small: add("IRREGULAR_SUBSTEP_BARS", "low", f"{len(small)} bars closer than the modal step", klass="Data problem or resampling artifact")
    rets = [(O[k][0], math.log(O[k][4] / O[k - 1][4])) for k in range(1, len(O)) if O[k - 1][4] > 0 and O[k][4] > 0]
    def robust_flags(pairs, label, code, note):
        vals = [v for _, v in pairs]
        if len(vals) <= 20: return
        med = statistics.median(vals); mad = statistics.median(abs(v - med) for v in vals)
        if mad == 0:
            add(code + "_SKIPPED", "low", f"{label}: MAD is 0 (more than half of values identical, e.g. quantised/illiquid data), robust outlier screen not applicable", klass="Lack of evidence"); return
        rows_ = [i for i, v in pairs if abs(v - med) / (1.4826 * mad) > outlier_mad]
        if rows_: add(code, "medium", f"{len(rows_)} {label} beyond {outlier_mad} robust-sigma (MAD). REVIEW ONLY: {note}", rows_, klass="Review - undetermined")
    robust_flags(rets, "close-to-close returns", "RETURN_OUTLIERS_REVIEW", "could be real events (news/gap) or bad ticks; do not delete without justification")
    robust_flags([(o[0], math.log(o[2] / o[3])) for o in O if o[2] > 0 and o[3] > 0], "bar ranges log(High/Low)", "RANGE_OUTLIERS_REVIEW", "single-bar wick spikes can be real or bad ticks; compare with another feed")
    frozen = [o[0] for o in O if o[1] == o[2] == o[3] == o[4]]
    if frozen: add("FLAT_BARS", "low", "Bars with O=H=L=C (no range): illiquid period, fill-forward, or feed freeze", frozen, klass="Data problem or market closure - classify")
    run = 1; stale_rows = []
    for k in range(1, len(O)):
        if O[k][1] == O[k][2] == O[k][3] == O[k][4] == O[k - 1][4]:
            run += 1
            if run == 5: stale_rows.append(O[k][0])
        else: run = 1
    if stale_rows: add("STALE_REPEATED_BARS", "medium", "5+ consecutive identical flat bars (possible forward-filled data)", stale_rows)
    if "volume" in ix:
        neg = [o[0] for o in O if o[5] is not None and o[5] < 0]; zero = [o[0] for o in O if o[5] == 0]
        if neg: add("NEGATIVE_VOLUME", "high", "Negative volume", neg)
        if zero: add("ZERO_VOLUME", "low", "Zero-volume bars (may be tick-volume feed or no trades)", zero, klass="Review - undetermined")
    if "spread" in ix:
        sp = [o[6] for o in O if o[6] is not None]; share = len(sp) / len(O) if O else 0
        out["stats"]["spread_populated_share"] = round(share, 3)
        if share < 0.5: add("SPREAD_COLUMN_SPARSE", "low", f"Spread column populated in only {share:.0%} of bars", klass="Lack of evidence")
        negsp = [o[0] for o in O if o[6] is not None and o[6] < 0]
        if negsp: add("NEGATIVE_SPREAD", "high", "Negative spread", negsp)
        if len(sp) >= 2 and min(sp) == max(sp):
            add("CONSTANT_SPREAD", "medium", f"Spread is constant ({sp[0]}) in every populated bar: real spreads vary (rollover/news/illiquid sessions), so a backtest on this data understates cost risk", klass="Lack of evidence")
        if len(sp) > 20:
            med = statistics.median(sp); mad = statistics.median(abs(s - med) for s in sp)
            if mad > 0: hi = [o[0] for o in O if o[6] is not None and (o[6] - med) / (1.4826 * mad) > outlier_mad]; basis = f"> {outlier_mad} robust-sigma above median"
            else: hi = [o[0] for o in O if o[6] is not None and med > 0 and o[6] > 5 * med]; basis = "> 5x the median spread (MAD is 0, spread near-constant)"
            if hi: add("SPREAD_SPIKES_REVIEW", "medium", f"{len(hi)} spread values {basis}; backtests using a constant spread overstate executability", hi, klass="Review - undetermined")
            out["stats"]["spread_min_med_max"] = [min(sp), med, max(sp)]
    else: add("NO_SPREAD_DATA", "medium", "No spread column: spread/cost realism cannot be checked from this file", klass="Lack of evidence")
    if valid: out["stats"]["first_ts"] = str(min(t for _, t, _ in valid)); out["stats"]["last_ts"] = str(max(t for _, t, _ in valid))
    out["stats"]["finding_count"] = len(F)
    return out

def resample_check(fine_path, coarse_path, factor_seconds, ts_col="timestamp", dayfirst=False):
    """Aggregate the fine file to bars of `factor_seconds` (bar label = bucket START, left-closed) and compare with the coarse file.
    Returns mismatch counts per field. Assumes both files share timezone and labelling convention: a systematic mismatch
    usually means a labelling/timezone/aggregation convention difference, which is itself a finding."""
    def load(p):
        with open(p, "rb") as fh: text = fh.read().decode("utf-8-sig", errors="replace")
        try: d = csv.Sniffer().sniff(text[:4096], delimiters=",;\t|").delimiter
        except csv.Error: d = ","
        rd = list(csv.reader(io.StringIO(text, newline=""), delimiter=d)); h = [x.strip().lower() for x in rd[0]]; ix = {k: i for i, k in enumerate(h)}
        res = []
        for r in rd[1:]:
            try:
                t = parse_ts(r[ix[ts_col]], dayfirst)[0]; v = [float(r[ix[c]]) for c in ("open", "high", "low", "close")]
            except (KeyError, IndexError, ValueError): continue
            if t: res.append((t, *v))
        return sorted(res)
    fine = load(fine_path); coarse = {t: (o, h, l, c) for t, o, h, l, c in load(coarse_path)}
    agg = {}
    for t, o, h, l, c in fine:
        b = datetime.fromtimestamp((t - datetime(1970, 1, 1)).total_seconds() // factor_seconds * factor_seconds, tz=timezone.utc).replace(tzinfo=None)
        a = agg.get(b)
        agg[b] = [o, h, l, c] if a is None else [a[0], max(a[1], h), min(a[2], l), c]
    common = [b for b in agg if b in coarse]; mism = {"open": 0, "high": 0, "low": 0, "close": 0}
    for b in common:
        for k, name in enumerate(mism):
            if abs(agg[b][k] - coarse[b][k]) > 1e-9 * max(1.0, abs(coarse[b][k])): mism[name] += 1
    return {"fine_buckets": len(agg), "coarse_bars": len(coarse), "common": len(common), "only_in_fine": len(set(agg) - set(coarse)), "only_in_coarse": len(set(coarse) - set(agg)), "field_mismatches": mism,
            "note": "bucket labels assumed = start of bucket; first/last partial buckets can legitimately differ"}

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("csv"); ap.add_argument("--ts-col", default="timestamp"); ap.add_argument("--delimiter", default=None); ap.add_argument("--encoding", default="utf-8-sig")
    ap.add_argument("--dayfirst", action="store_true"); ap.add_argument("--gap-mult", type=float, default=3.0); ap.add_argument("--outlier-mad", type=float, default=10.0)
    ap.add_argument("--json", action="store_true"); ap.add_argument("--resample-check", metavar="COARSE_CSV", help="compare this (fine) file aggregated to --factor-seconds with COARSE_CSV")
    ap.add_argument("--factor-seconds", type=int, default=3600)
    a = ap.parse_args()
    if a.resample_check:
        print(json.dumps(resample_check(a.csv, a.resample_check, a.factor_seconds, a.ts_col.lower(), a.dayfirst), indent=2)); return
    res = audit(a.csv, a.ts_col.lower(), a.gap_mult, a.outlier_mad, a.delimiter, a.encoding, a.dayfirst)
    if a.json: print(json.dumps(res, indent=2, default=str)); return
    print(f"File: {res['file']}\nSHA256: {res['sha256']}")
    for k, v in res["stats"].items(): print(f"  {k}: {v}")
    print(f"Findings: {len(res['findings'])}")
    for f in res["findings"]:
        print(f"[{f['severity'].upper()}] {f['code']} ({f['class']}): {f['message']}" + (f" | count={f['count']} rows={f['row_numbers']}" if f['count'] else ""))
if __name__ == "__main__": main()
