#!/usr/bin/env python3
"""Trade-list statistics for strategy audits. Standard library only.

Subcommands:
  stats  trades.csv [--pnl-col pnl] [--cost-cols commission swap] [--risk-col risk] [--time-col exit_time]
                    [--delimiter ,] [--decimal .] [--encoding utf-8] [--boot 5000] [--seed 7] [--start-equity E]
  periods trades.csv --time-col exit_time [--freq month|quarter|year]   per-period table (stability)
  montecarlo trades.csv [--sims 5000]   shuffled-order max-drawdown distribution
  (stats also accepts --block L for a moving-block bootstrap CI)
  adjust --p 0.01 0.03 ... [--m TOTAL_TESTS]   Bonferroni / Holm / Benjamini-Hochberg adjusted p-values
  power  --mean M --sd S [--alpha 0.05 --power 0.8]   approx n for a one-sample test of mean pnl != 0

CRITICAL: `stats` reports rows_read / rows_parsed / rows_rejected. If rows_rejected > 0 the statistics are NOT
for the full trade list: reconcile with the user's reported trade count before using any number.
pnl is treated as NET of costs only if you say so; use --cost-cols to add cost columns (values are ADDED to pnl,
so costs must be negative as in MT4/MT5 exports). Rows should be chronological by EXIT; --time-col checks/sorts.
No pass/fail threshold is applied. The bootstrap is iid and ignores serial dependence.
JSON output uses null for non-finite values (e.g. profit factor with no losing trade is null + note).
"""
import argparse, csv, io, json, math, os, random, re, statistics, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from audit_data import parse_ts, detect_slash_convention

def ncdf(x): return 0.5 * math.erfc(-x / math.sqrt(2))
def nppf(p):
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if ncdf(mid) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def _betacf(a, b, x):
    qab, qap, qam = a + b, a + 1, a - 1; c = 1.0; d = 1 - qab * x / qap
    d = 1 / (d if abs(d) > 1e-300 else 1e-300); h = d
    for m in range(1, 300):
        m2 = 2 * m; aa = m * (b - m) * x / ((qam + m2) * (a + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > 1e-300 else 1e-300); c = 1 + aa / c; c = c if abs(c) > 1e-300 else 1e-300; h *= d * c
        aa = -(a + m) * (qab + m) * x / ((a + m2) * (qap + m2))
        d = 1 + aa * d; d = 1 / (d if abs(d) > 1e-300 else 1e-300); c = 1 + aa / c; c = c if abs(c) > 1e-300 else 1e-300
        de = d * c; h *= de
        if abs(de - 1) < 1e-12: break
    return h

def betainc(a, b, x):  # regularized incomplete beta I_x(a,b)
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    lbt = math.lgamma(a + b) - math.lgamma(a) - math.lgamma(b) + a * math.log(x) + b * math.log(1 - x)
    if x < (a + 1) / (a + b + 2): return math.exp(lbt) * _betacf(a, b, x) / a
    return 1 - math.exp(lbt) * _betacf(b, a, 1 - x) / b

def t_two_sided_p(t, df):  # Student t, two-sided
    return betainc(df / 2, 0.5, df / (df + t * t))

def t_quantile_975(df):
    lo, hi = 0.0, 1000.0
    for _ in range(100):
        mid = (lo + hi) / 2
        if t_two_sided_p(mid, df) > 0.05: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def profit_factor(p):
    g = sum(x for x in p if x > 0); l = -sum(x for x in p if x < 0)
    return (g / l) if l > 0 else (math.inf if g > 0 else float("nan"))

def drawdown(p):
    """Returns (max_dd_abs, max_duration_trades, final_equity, in_dd_at_end, current_dd, current_dd_len).
    duration = trades from the peak trade to the trade that first makes a new high (peak-to-new-peak);
    for an unrecovered drawdown, the number of trades since the peak (so far)."""
    eq = 0.0; peak = 0.0; peak_i = 0; mdd = 0.0; max_len = 0; was_dd = False
    for i, x in enumerate(p, start=1):
        eq += x
        if eq >= peak:
            if was_dd: max_len = max(max_len, i - peak_i)
            peak = eq; peak_i = i; was_dd = False
        else:
            was_dd = True; mdd = max(mdd, peak - eq)
    in_dd = eq < peak
    cur_len = len(p) - peak_i if in_dd else 0
    max_len = max(max_len, cur_len)
    return mdd, max_len, eq, in_dd, peak - eq, cur_len

def runs_test(p):
    s = [x > 0 for x in p if x != 0]
    n1 = sum(s); n2 = len(s) - n1
    if n1 == 0 or n2 == 0 or len(s) < 10: return {"not_computed": "need >=10 non-zero trades with both wins and losses"}
    runs = 1 + sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])
    n = n1 + n2; mu = 2 * n1 * n2 / n + 1; var = (mu - 1) * (mu - 2) / (n - 1)
    if var <= 0: return {"not_computed": "zero variance"}
    z = (runs - mu) / math.sqrt(var)
    return {"runs": runs, "expected": round(mu, 2), "z": round(z, 3), "p_two_sided_normal_approx": round(2 * (1 - ncdf(abs(z))), 4),
            "note": "normal approximation; anti-conservative when n is small (<~20)"}

def lag1(p):
    m = statistics.fmean(p); d = [x - m for x in p]; den = sum(x * x for x in d)
    return sum(d[i] * d[i - 1] for i in range(1, len(d))) / den if den else float("nan")

def wilson(k, n, z=1.959964):
    ph = k / n; den = 1 + z * z / n; c = (ph + z * z / (2 * n)) / den
    h = z * math.sqrt(ph * (1 - ph) / n + z * z / (4 * n * n)) / den
    return [c - h, c + h]

def block_bootstrap_mean_ci(p, block, boot, seed):
    n = len(p); rng = random.Random(seed); means = []
    nblk = math.ceil(n / block)
    for _ in range(boot):
        s = []
        for _ in range(nblk):
            st = rng.randrange(n - block + 1) if n >= block else 0; s.extend(p[st:st + block])
        s = s[:n]; means.append(statistics.fmean(s))
    means.sort(); return [means[int(.025 * boot)], means[min(boot - 1, int(.975 * boot))]]

def stats(p, R=None, boot=5000, seed=7, start_equity=None, block=None):
    n = len(p); res = {"n_trades": n}
    if n < 2: res["warning"] = "fewer than 2 parsed trades: nothing can be inferred"; return res
    w = [x for x in p if x > 0]; l = [x for x in p if x < 0]
    pf = profit_factor(p)
    res.update(net_profit=sum(p), wins=len(w), losses=len(l), breakeven=n - len(w) - len(l),
               win_rate=len(w) / n, avg_win=statistics.fmean(w) if w else None, avg_loss=statistics.fmean(l) if l else None,
               payoff_ratio=(statistics.fmean(w) / -statistics.fmean(l)) if w and l else None,
               expectancy_per_trade=statistics.fmean(p), profit_factor=pf, stdev=statistics.stdev(p), best=max(p), worst=min(p))
    if not math.isfinite(pf): res["profit_factor_note"] = "no losing trade: profit factor undefined/unbounded" if not l else "undefined"
    res["win_rate_wilson_95ci"] = wilson(len(w), n)
    mdd, dd_len, _, in_dd, cur_dd, cur_len = drawdown(p)
    res.update(max_drawdown_abs=mdd, max_drawdown_duration_trades=dd_len, in_drawdown_at_end=in_dd,
               current_drawdown_abs=cur_dd, current_drawdown_trades_since_peak=cur_len,
               recovery_factor=(sum(p) / mdd) if mdd > 0 else None)
    if start_equity:
        eq = start_equity; peak = eq; mp = 0.0
        for x in p:
            eq += x; peak = max(peak, eq); mp = max(mp, (peak - eq) / peak if peak > 0 else float("nan"))
        res["max_drawdown_pct_of_peak_equity"] = mp
    sd = res["stdev"]
    if sd > 0:
        mean = res["expectancy_per_trade"]; t = mean / (sd / math.sqrt(n))
        tc = t_quantile_975(n - 1); se = sd / math.sqrt(n); res["expectancy_t_ci_95"] = [mean - tc * se, mean + tc * se]
        res["t_stat_mean_ne_0"] = t; res["p_student_t_two_sided"] = t_two_sided_p(t, n - 1); res["p_normal_approx"] = 2 * (1 - ncdf(abs(t)))
        res["p_note"] = "Student t (df=n-1) assumes iid, ~normal pnl; heavy tails/dependence/selection from many variants invalidate it. Pass the p-value (or all variants' p-values) through `adjust --m <all tests tried>`."
        res["skew"] = sum(((x - mean) / sd) ** 3 for x in p) / n; res["excess_kurtosis"] = sum(((x - mean) / sd) ** 4 for x in p) / n - 3
    srt = sorted(p, reverse=True); tot = sum(p); k1 = max(1, math.ceil(0.01 * n)); k5 = max(1, math.ceil(0.05 * n))
    res["outlier_contribution"] = {
        "top_1_trade_share_of_net": (srt[0] / tot) if tot > 0 else None,
        "net_without_best_trade": tot - srt[0], f"net_without_top_{k1}_trades(1pct)": tot - sum(srt[:k1]),
        f"net_without_top_{k5}_trades(5pct)": tot - sum(srt[:k5]), "profit_factor_without_best_trade": profit_factor(sorted(p)[:-1])}
    res["dependence"] = {"lag1_autocorr": lag1(p), "runs_test": runs_test(p)}
    nb = max(200, min(boot, int(2_000_000 / n))) if boot > 0 else 0
    if nb:
        rng = random.Random(seed); means = []; pfs = []; dropped = 0
        for _ in range(nb):
            s = [p[rng.randrange(n)] for _ in range(n)]; means.append(statistics.fmean(s)); f = profit_factor(s)
            if math.isfinite(f): pfs.append(f)
            else: dropped += 1
        means.sort(); pfs.sort(); q = lambda a, f: a[min(len(a) - 1, int(f * len(a)))]
        res["bootstrap_iid_95ci"] = {"expectancy": [q(means, .025), q(means, .975)],
                                     "profit_factor": [q(pfs, .025), q(pfs, .975)] if pfs else None,
                                     "profit_factor_resamples_without_loser_share": dropped / nb,
                                     "resamples": nb, "seed": seed,
                                     "caveat": "iid resampling; understates uncertainty if trades are serially dependent/clustered. PF CI excludes resamples with no losing trade (share given) so it is truncated when that share is large."}
        res["share_of_bootstrap_means_le_0"] = sum(1 for m in means if m <= 0) / nb
    if block and block >= 1 and n > block:
        res["block_bootstrap_expectancy_95ci"] = {"block_length": block, "interval": block_bootstrap_mean_ci(p, block, min(boot, 2000) or 2000, seed), "note": "moving-block bootstrap; block length is an auditor choice: show sensitivity to 2-3 values"}
    if R:
        q = sorted(R); qq = lambda f: q[min(len(q) - 1, int(f * len(q)))]
        res["R_quantiles"] = {"p05": qq(.05), "p25": qq(.25), "p50": qq(.5), "p75": qq(.75), "p95": qq(.95)}
        res["R_multiples"] = {"n": len(R), "mean_R": statistics.fmean(R), "stdev_R": statistics.stdev(R) if len(R) > 1 else None,
                              "min_R": min(R), "max_R": max(R), "share_R_le_minus1": sum(1 for r in R if r <= -1) / len(R)}
    return res

def adjust(ps, m=None):
    k = len(ps)
    if any((not math.isfinite(x)) or x < 0 or x > 1 for x in ps): raise ValueError("p-values must be finite and in [0,1]")
    m = k if m is None else m
    if m < k: raise ValueError("--m must be >= number of p-values given")
    full = list(ps) + [1.0] * (m - k)           # unreported tests treated as p=1 (no evidence)
    idx = sorted(range(m), key=lambda i: full[i])
    bonf = [min(1.0, full[i] * m) for i in range(m)]
    holm = [0.0] * m; run = 0.0
    for r, i in enumerate(idx): run = max(run, min(1.0, (m - r) * full[i])); holm[i] = run
    bh = [0.0] * m; run = 1.0
    for r in range(m - 1, -1, -1):
        i = idx[r]; run = min(run, full[i] * m / (r + 1)); bh[i] = min(1.0, run)
    return [{"p": ps[i], "bonferroni": bonf[i], "holm": holm[i], "bh_fdr": bh[i], "m_used": m} for i in range(k)]

def periods_table(recs, freq="month", dayfirst=False):
    """recs: (row, pnl, risk, time_str). Groups by calendar period of the parsed time; returns table + share of negative periods."""
    groups = {}
    for _, pnl, _, t in recs:
        d = parse_ts(t, dayfirst)[0] if t else None
        if d is None: raise ValueError("unparseable time value %r (use --dayfirst / check --time-col)" % t)
        key = f"{d.year}" if freq == "year" else (f"{d.year}-Q{(d.month - 1) // 3 + 1}" if freq == "quarter" else f"{d.year}-{d.month:02d}")
        groups.setdefault(key, []).append(pnl)
    rows = []
    for k in sorted(groups):
        g = groups[k]; w = [x for x in g if x > 0]; l = [x for x in g if x < 0]
        rows.append({"period": k, "n": len(g), "net": sum(g), "expectancy": statistics.fmean(g), "win_rate": len(w) / len(g), "profit_factor": (sum(w) / -sum(l)) if l else None})
    neg = sum(1 for r in rows if r["net"] < 0)
    return {"freq": freq, "periods": rows, "periods_total": len(rows), "periods_negative": neg, "note": "report every period incl. losing ones; periods with few trades are noise"}

def monte_carlo_dd(p, n_sims=5000, seed=7):
    rng = random.Random(seed); obs = drawdown(p)[0]; dds = []
    for _ in range(n_sims):
        q = p[:]; rng.shuffle(q); dds.append(drawdown(q)[0])
    dds.sort(); f = lambda a: dds[min(len(dds) - 1, int(a * len(dds)))]
    return {"simulations": n_sims, "seed": seed, "observed_max_drawdown": obs, "shuffled_max_dd_percentiles": {"p05": f(.05), "p50": f(.5), "p95": f(.95), "p99": f(.99)},
            "share_of_shuffles_with_dd_ge_observed": sum(1 for d in dds if d >= obs) / n_sims,
            "assumes": "trades exchangeable (order carries no information); net profit is unchanged by shuffling; says nothing about regime dependence or position-size compounding"}

# ---------- input handling ----------
FULL_NUM = re.compile(r"^[+-]?(\d+\.?\d*|\.\d+)([eE][+-]?\d+)?$")
THOUS_DOT = re.compile(r"^\d{1,3}(,\d{3})+(\.\d+)?$")      # 1,234.50
THOUS_COMMA = re.compile(r"^\d{1,3}(\.\d{3})+(,\d+)?$")    # 1.234,50
CURRENCY = "$\u20ac\u00a3\u00a5\u20ab"
def parse_number(s, decimal="."):
    """Strict. Accepts: sign, one currency symbol, thousands separators matching the stated decimal convention, and
    parentheses (accounting negative). ANY other character (letters, 'CR', '1,5' under decimal='.') -> None (row rejected, counted)."""
    if s is None: return None
    t = s.strip().replace("\u2212", "-").replace("\u00a0", " ").replace(" ", "")
    if not t: return None
    for c in CURRENCY: t = t.replace(c, "")
    neg = False
    if "(" in t or ")" in t:
        inner = t.replace("(", "").replace(")", "")
        if t.count("(") != 1 or t.count(")") != 1 or "-" in t or "+" in t or t.index("(") > t.index(")"): return None
        neg = True; t = inner
    sign = ""
    if t[:1] in "+-": sign, t = t[0], t[1:]
    if decimal == ",":
        if THOUS_COMMA.match(t): t = t.replace(".", "").replace(",", ".")
        elif "." in t: return None
        else: t = t.replace(",", ".")
    else:
        if THOUS_DOT.match(t): t = t.replace(",", "")
        elif "," in t: return None
    t = sign + t
    if not FULL_NUM.match(t): return None
    v = float(t)
    if not math.isfinite(v): return None
    return -v if neg else v

def read_rows(path, delimiter=None, encoding="utf-8-sig"):
    enc_note = None
    with open(path, "rb") as fh: raw = fh.read()
    try: text = raw.decode(encoding)
    except UnicodeDecodeError:
        text = raw.decode("latin-1"); enc_note = f"file is not valid {encoding}; decoded as latin-1"
    if delimiter is None:
        try: delimiter = csv.Sniffer().sniff(text[:4096], delimiters=",;\t|").delimiter
        except csv.Error: delimiter = ","
    rd = csv.reader(io.StringIO(text, newline=""), delimiter=delimiter)
    rows = list(rd)
    if not rows: raise SystemExit("ERROR: empty file")
    hdr = [h.strip().lower() for h in rows[0]]
    if len(set(hdr)) != len(hdr):
        dups = sorted({h for h in hdr if hdr.count(h) > 1}); raise SystemExit(f"ERROR: duplicate column names {dups}; rename them (which one is the real one?)")
    return hdr, rows[1:], delimiter, enc_note

def load_trades(path, pnl_col="pnl", risk_col=None, cost_cols=(), time_col=None, delimiter=None, decimal=".", encoding="utf-8-sig", dayfirst=False):
    hdr, body, delim, enc_note = read_rows(path, delimiter, encoding)
    need = [pnl_col.lower()] + [c.lower() for c in cost_cols] + ([risk_col.lower()] if risk_col else []) + ([time_col.lower()] if time_col else [])
    missing = [c for c in need if c not in hdr]
    if missing: raise SystemExit(f"ERROR: column(s) {missing} not found. Available columns: {hdr} (delimiter {delim!r})")
    ix = {h: i for i, h in enumerate(hdr)}; recs = []; rej = []; ragged = []; skipped_risk = 0; pos_cost = 0; comma_cells = 0
    for rn, r in enumerate(body, start=2):
        if not any(c.strip() for c in r): continue
        if len(r) != len(hdr): ragged.append(rn)
        try:
            if delim != "," and decimal == "." and "," in r[ix[pnl_col.lower()]]: comma_cells += 1
            v = parse_number(r[ix[pnl_col.lower()]], decimal)
            costs = [parse_number(r[ix[c.lower()]], decimal) for c in cost_cols]
        except IndexError: v = None; costs = []
        if v is None or any(c is None for c in costs): rej.append(rn); continue
        pos_cost += sum(1 for c in costs if c > 0)
        pnl = v + sum(costs); rk = None
        if risk_col:
            try: rk = parse_number(r[ix[risk_col.lower()]], decimal)
            except IndexError: rk = None
            if rk is None or rk <= 0: skipped_risk += 1; rk = None
        tv = r[ix[time_col.lower()]].strip() if time_col and ix[time_col.lower()] < len(r) else None
        recs.append((rn, pnl, rk, tv))
    meta = {"rows_read": len(recs) + len(rej), "rows_parsed": len(recs), "rows_rejected": len(rej), "rejected_row_numbers": rej[:30],
            "ragged_rows(field count != header)": ragged[:30], "delimiter": delim, "decimal_assumed": decimal, "thousands_convention": "," if decimal == "." else ".", "pnl_column": pnl_col, "cost_columns_added": list(cost_cols),
            "pnl_treated_as_net_of_costs": "ASSUMED by user claim; unverified" if not cost_cols else "pnl + cost columns", "risk_rows_skipped": skipped_risk}
    if enc_note: meta["encoding_note"] = enc_note
    if pos_cost: meta["COST_SIGN_WARNING"] = f"{pos_cost} positive values in cost columns; cost values are ADDED to pnl, so costs must be negative (as in MT4/MT5). Positive costs would inflate net pnl: confirm sign convention."
    if comma_cells: meta["DECIMAL_WARNING"] = f"{comma_cells} pnl cells contain a comma while the delimiter is {delim!r} and --decimal is '.': a value like 0,125 would be read as 125 (thousands). Confirm the decimal convention; use --decimal , for decimal-comma files."
    if delim != "," and decimal == "." and rej: meta["DECIMAL_HINT"] = "delimiter is not ',' and some rows were rejected: if numbers use decimal commas, rerun with --decimal ,"
    if rej: meta["WARNING"] = f"{len(rej)} rows could not be parsed and were EXCLUDED; statistics are not for the full list. Reconcile with the reported trade count before using any number."
    if time_col:
        conv = detect_slash_convention([t for _, _, _, t in recs]); df_ = dayfirst
        if conv == "dayfirst": df_ = True
        elif conv == "monthfirst": df_ = False
        meta["slash_date_convention"] = conv
        unverifiable = (conv == "ambiguous" and not dayfirst) or conv == "inconsistent"
        parsed = [None if unverifiable else (parse_ts(t, df_)[0] if t else None) for _, _, _, t in recs]
        if unverifiable: meta["WARNING_TIME"] = "slash dates are " + conv + ": day/month order cannot be established; file order used. Confirm the format and pass --dayfirst if d/m/Y."
        if recs and all(x is not None for x in parsed):
            asc = all(parsed[i] >= parsed[i - 1] for i in range(1, len(parsed)))
            desc = all(parsed[i] <= parsed[i - 1] for i in range(1, len(parsed)))
            meta["time_column_order"] = "ascending" if asc else ("descending" if desc else "UNSORTED")
            if not asc:
                order = sorted(range(len(recs)), key=lambda i: parsed[i]); recs = [recs[i] for i in order]; parsed = [parsed[i] for i in order]
                meta["time_column_action"] = "records sorted ascending by parsed time (stable)"
            meta["time_span"] = [str(parsed[0]), str(parsed[-1])]
        else:
            meta["time_column_order"] = "UNVERIFIABLE (unparseable timestamps; file order used; try --dayfirst)"
    return recs, meta

def clean(o):
    if isinstance(o, float): return o if math.isfinite(o) else None
    if isinstance(o, dict): return {k: clean(v) for k, v in o.items()}
    if isinstance(o, (list, tuple)): return [clean(v) for v in o]
    return o

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stats"); s.add_argument("csv"); s.add_argument("--pnl-col", default="pnl"); s.add_argument("--risk-col", default=None)
    s.add_argument("--cost-cols", nargs="*", default=[]); s.add_argument("--time-col", default=None)
    s.add_argument("--delimiter", default=None); s.add_argument("--decimal", default="."); s.add_argument("--dayfirst", action="store_true"); s.add_argument("--encoding", default="utf-8-sig")
    s.add_argument("--boot", type=int, default=5000); s.add_argument("--seed", type=int, default=7); s.add_argument("--start-equity", type=float, default=None)
    s.add_argument("--block", type=int, default=None, help="block length for moving-block bootstrap CI")
    pe = sub.add_parser("periods"); pe.add_argument("csv"); pe.add_argument("--time-col", required=True); pe.add_argument("--pnl-col", default="pnl"); pe.add_argument("--cost-cols", nargs="*", default=[]); pe.add_argument("--freq", choices=["month", "quarter", "year"], default="quarter"); pe.add_argument("--delimiter", default=None); pe.add_argument("--decimal", default="."); pe.add_argument("--dayfirst", action="store_true")
    mc = sub.add_parser("montecarlo"); mc.add_argument("csv"); mc.add_argument("--pnl-col", default="pnl"); mc.add_argument("--cost-cols", nargs="*", default=[]); mc.add_argument("--sims", type=int, default=5000); mc.add_argument("--seed", type=int, default=7); mc.add_argument("--delimiter", default=None); mc.add_argument("--decimal", default=".")
    a_ = sub.add_parser("adjust"); a_.add_argument("--p", type=float, nargs="+", required=True); a_.add_argument("--m", type=int, default=None)
    w = sub.add_parser("power"); w.add_argument("--mean", type=float, required=True); w.add_argument("--sd", type=float, required=True)
    w.add_argument("--alpha", type=float, default=0.05); w.add_argument("--power", type=float, default=0.8)
    a = ap.parse_args()
    if a.cmd == "stats":
        recs, meta = load_trades(a.csv, a.pnl_col, a.risk_col, a.cost_cols, a.time_col, a.delimiter, a.decimal, a.encoding, a.dayfirst)
        P = [r[1] for r in recs]; R = [r[1] / r[2] for r in recs if r[2]]
        out = {"input": meta, **stats(P, R or None, a.boot, a.seed, a.start_equity, a.block)}
        print(json.dumps(clean(out), indent=2))
        if meta["rows_rejected"]: print("WARNING: " + meta["WARNING"], file=sys.stderr)
    elif a.cmd == "periods":
        recs, meta = load_trades(a.csv, a.pnl_col, None, a.cost_cols, a.time_col, a.delimiter, a.decimal, "utf-8-sig", a.dayfirst)
        try: print(json.dumps(clean({"input": meta, **periods_table(recs, a.freq, a.dayfirst)}), indent=2))
        except ValueError as e: sys.exit(f"ERROR: {e}")
    elif a.cmd == "montecarlo":
        recs, meta = load_trades(a.csv, a.pnl_col, None, a.cost_cols, None, a.delimiter, a.decimal)
        print(json.dumps(clean({"input": meta, **monte_carlo_dd([r[1] for r in recs], a.sims, a.seed)}), indent=2))
    elif a.cmd == "adjust":
        try: print(json.dumps(adjust(a.p, a.m), indent=2))
        except ValueError as e: sys.exit(f"ERROR: {e}")
    else:
        if a.mean == 0 or a.sd <= 0 or not (0 < a.alpha < 1) or not (0 < a.power < 1): sys.exit("ERROR: need mean != 0, sd > 0, 0<alpha<1, 0<power<1")
        n = ((nppf(1 - a.alpha / 2) + nppf(a.power)) * a.sd / a.mean) ** 2
        print(json.dumps({"approx_n_trades_needed": math.ceil(n), "assumes": "iid trades, normal approx, one-sample two-sided test of mean != 0; mean and sd are ASSUMED inputs, not measured edge"}, indent=2))
if __name__ == "__main__": main()
