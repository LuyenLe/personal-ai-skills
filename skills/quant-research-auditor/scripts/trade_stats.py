#!/usr/bin/env python3
"""Trade-list statistics for strategy audits. Standard library only.

Subcommands:
  stats  trades.csv [--pnl-col pnl] [--risk-col risk] [--boot 5000] [--seed 7] [--json]
  adjust --p 0.01 0.03 0.2 ...      Bonferroni / Holm / Benjamini-Hochberg adjusted p-values
  power  --mean M --sd S [--alpha 0.05 --power 0.8]   approx n for a one-sample test of mean pnl != 0

Rows must be in chronological order of EXIT. pnl must be NET of costs (the audit must confirm that).
Outputs are descriptive evidence. No pass/fail threshold is applied: acceptance criteria are not invented here.
Bootstrap is an iid resample: it ignores serial dependence; read it with the dependence diagnostics.
"""
import argparse, csv, json, math, random, statistics, sys

def ncdf(x): return 0.5 * math.erfc(-x / math.sqrt(2))
def nppf(p):  # Acklam-free: bisection on ncdf, adequate for audit use
    lo, hi = -10.0, 10.0
    for _ in range(200):
        mid = (lo + hi) / 2
        if ncdf(mid) < p: lo = mid
        else: hi = mid
    return (lo + hi) / 2

def profit_factor(p):
    g = sum(x for x in p if x > 0); l = -sum(x for x in p if x < 0)
    return (g / l) if l > 0 else (math.inf if g > 0 else float("nan"))

def drawdown(p):
    eq = 0.0; peak = 0.0; mdd = 0.0; cur_len = 0; max_len = 0; peak_i = 0; trough_i = 0; mdd_peak_i = 0
    for i, x in enumerate(p):
        eq += x
        if eq >= peak:
            peak = eq; peak_i = i + 1; cur_len = 0
        else:
            cur_len = (i + 1) - peak_i
            max_len = max(max_len, cur_len)
            if peak - eq > mdd: mdd = peak - eq
    return mdd, max_len, eq

def runs_test(p):
    s = [x > 0 for x in p if x != 0]
    n1 = sum(s); n2 = len(s) - n1
    if n1 == 0 or n2 == 0 or len(s) < 10: return None
    runs = 1 + sum(1 for i in range(1, len(s)) if s[i] != s[i - 1])
    n = n1 + n2
    mu = 2 * n1 * n2 / n + 1
    var = (mu - 1) * (mu - 2) / (n - 1)
    if var <= 0: return None
    z = (runs - mu) / math.sqrt(var)
    return {"runs": runs, "expected": round(mu, 2), "z": round(z, 3), "p_two_sided_normal_approx": round(2 * (1 - ncdf(abs(z))), 4)}

def lag1(p):
    m = statistics.fmean(p); d = [x - m for x in p]
    den = sum(x * x for x in d)
    return sum(d[i] * d[i - 1] for i in range(1, len(d))) / den if den else float("nan")

def stats(p, R=None, boot=5000, seed=7):
    n = len(p); res = {"n_trades": n}
    if n < 2: res["warning"] = "fewer than 2 trades: nothing can be inferred"; return res
    w = [x for x in p if x > 0]; l = [x for x in p if x < 0]
    res.update(net_profit=sum(p), wins=len(w), losses=len(l), breakeven=n - len(w) - len(l),
               win_rate=len(w) / n, avg_win=statistics.fmean(w) if w else None, avg_loss=statistics.fmean(l) if l else None,
               payoff_ratio=(statistics.fmean(w) / -statistics.fmean(l)) if w and l else None,
               expectancy_per_trade=statistics.fmean(p), profit_factor=profit_factor(p),
               stdev=statistics.stdev(p), best=max(p), worst=min(p))
    mdd, dd_len, _ = drawdown(p)
    res.update(max_drawdown_abs=mdd, max_drawdown_duration_trades=dd_len,
               recovery_factor=(sum(p) / mdd) if mdd > 0 else None)
    sd = res["stdev"]
    if sd > 0:
        t = res["expectancy_per_trade"] / (sd / math.sqrt(n))
        res["t_stat_mean_ne_0"] = t; res["p_normal_approx"] = 2 * (1 - ncdf(abs(t)))
        m3 = sum(((x - res["expectancy_per_trade"]) / sd) ** 3 for x in p) / n
        m4 = sum(((x - res["expectancy_per_trade"]) / sd) ** 4 for x in p) / n
        res["skew"] = m3; res["excess_kurtosis"] = m4 - 3
    srt = sorted(p, reverse=True); tot = sum(p)
    k1 = max(1, math.ceil(0.01 * n)); k5 = max(1, math.ceil(0.05 * n))
    res["outlier_contribution"] = {
        "top_1_trade_share_of_net": (srt[0] / tot) if tot else None,
        "net_without_best_trade": tot - srt[0],
        f"net_without_top_{k1}_trades(1pct)": tot - sum(srt[:k1]),
        f"net_without_top_{k5}_trades(5pct)": tot - sum(srt[:k5]),
        "profit_factor_without_best_trade": profit_factor(sorted(p)[:-1])}
    res["dependence"] = {"lag1_autocorr": lag1(p), "runs_test": runs_test(p)}
    rng = random.Random(seed); means = []; pfs = []
    for _ in range(boot):
        s = [p[rng.randrange(n)] for _ in range(n)]
        means.append(statistics.fmean(s)); pf = profit_factor(s)
        if math.isfinite(pf): pfs.append(pf)
    means.sort(); pfs.sort()
    q = lambda a, f: a[min(len(a) - 1, int(f * len(a)))]
    res["bootstrap_iid_95ci"] = {"expectancy": [q(means, .025), q(means, .975)],
                                 "profit_factor": [q(pfs, .025), q(pfs, .975)] if pfs else None, "resamples": boot, "seed": seed,
                                 "caveat": "iid resampling; understates uncertainty if trades are serially dependent or clustered"}
    res["share_of_bootstrap_means_le_0"] = sum(1 for m in means if m <= 0) / len(means)
    if R:
        res["R_multiples"] = {"n": len(R), "mean_R": statistics.fmean(R), "stdev_R": statistics.stdev(R) if len(R) > 1 else None,
                              "min_R": min(R), "max_R": max(R), "share_R_le_minus1": sum(1 for r in R if r <= -1) / len(R)}
    return res

def adjust(ps):
    m = len(ps); idx = sorted(range(m), key=lambda i: ps[i])
    bonf = [min(1, p * m) for p in ps]
    holm = [0] * m; run = 0
    for r, i in enumerate(idx):
        run = max(run, min(1, (m - r) * ps[i])); holm[i] = run
    bh = [0] * m; run = 1
    for r in range(m - 1, -1, -1):
        i = idx[r]; run = min(run, ps[i] * m / (r + 1)); bh[i] = min(1, run)
    return [{"p": ps[i], "bonferroni": bonf[i], "holm": holm[i], "bh_fdr": bh[i]} for i in range(m)]

def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("stats"); s.add_argument("csv"); s.add_argument("--pnl-col", default="pnl"); s.add_argument("--risk-col", default=None)
    s.add_argument("--boot", type=int, default=5000); s.add_argument("--seed", type=int, default=7)
    a_ = sub.add_parser("adjust"); a_.add_argument("--p", type=float, nargs="+", required=True)
    w = sub.add_parser("power"); w.add_argument("--mean", type=float, required=True); w.add_argument("--sd", type=float, required=True)
    w.add_argument("--alpha", type=float, default=0.05); w.add_argument("--power", type=float, default=0.8)
    a = ap.parse_args()
    if a.cmd == "stats":
        P = []; R = []
        for r in csv.DictReader(open(a.csv, encoding="utf-8-sig", newline="")):
            rl = {k.lower().strip(): v for k, v in r.items()}
            try: x = float(rl[a.pnl_col.lower()])
            except (KeyError, ValueError): continue
            if not math.isfinite(x): continue
            P.append(x)
            if a.risk_col:
                try:
                    rk = float(rl[a.risk_col.lower()]); R.append(x / rk) if rk > 0 else None
                except (KeyError, ValueError): pass
        print(json.dumps(stats(P, R or None, a.boot, a.seed), indent=2, default=lambda o: str(o)))
    elif a.cmd == "adjust":
        print(json.dumps(adjust(a.p), indent=2))
    else:
        if a.mean == 0 or a.sd <= 0: sys.exit("mean must be nonzero and sd > 0")
        n = ((nppf(1 - a.alpha / 2) + nppf(a.power)) * a.sd / a.mean) ** 2
        print(json.dumps({"approx_n_trades_needed": math.ceil(n), "assumes": "iid trades, normal approx, one-sample two-sided test of mean != 0; mean and sd are ASSUMED inputs, not measured edge"}, indent=2))
if __name__ == "__main__": main()
