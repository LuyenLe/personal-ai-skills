# Statistical Audit (C) and Robustness (E)

Use named, standard formulas. Never apply pass/fail numeric cut-offs of your own invention. Report values with sample size and uncertainty.

## Core metrics (computed by `scripts/trade_stats.py stats`)
- Win rate = wins/trades. Avg win, avg loss. Payoff ratio = avg win / |avg loss|.
- Expectancy per trade = mean(net pnl) = W*avgW - (1-W)*|avgL| (breakeven trades aside). Also in R if risk per trade is known: mean(pnl_i / risk_i).
- Profit factor = gross profit / |gross loss|. Consistency check (only wins and losses; with W = wins/(wins+losses), L = 1-W): PF = payoffRatio * W/L. Breakeven trades, commissions, rounding and gross-vs-net definitions break the identity: a small mismatch is non-diagnostic.
- Max drawdown (absolute, on cumulative net pnl), drawdown duration (trades from the peak trade to the trade that first regains the peak; an unrecovered drawdown at the end is reported as `in_drawdown_at_end` with trades since peak; `--time-col` adds calendar span; `--start-equity` gives % drawdown), recovery factor = net profit / max drawdown. Note max DD in-sample understates future worst DD; note it is path dependent.
- Distribution: stdev, skew, excess kurtosis, best/worst trade; R-multiple distribution (share <= -1R tells about slippage/gaps beyond stop).
- Outlier contribution: net without best trade / top 1% / top 5%; PF without best trade. A result that flips sign without a few trades is not evidence of a repeatable edge.
- Dependence: lag-1 autocorrelation of pnl; Wald-Wolfowitz runs test on win/loss sequence; clustered losses; overlapping trades (not independent); equity-curve time clustering (one regime). Dependence invalidates iid standard errors; say so.
- Confidence intervals: bootstrap (iid) CI for expectancy and PF is provided (PF CI excludes resamples with no losing trade; the share is reported). Win-rate CI: Wilson interval, p-hat +/- z*sqrt(p-hat(1-p-hat)/n + z^2/(4n^2)) over (1+z^2/n) with centre shifted to (p-hat + z^2/(2n))/(1+z^2/n). For dependent trades use a moving-block bootstrap: resample overlapping blocks of length b (b is an auditor choice: state it and show sensitivity to 2-3 values), concatenate to length n, recompute; otherwise note the iid CI is optimistic.
- Significance: t-stat = mean / (sd/sqrt(n)); the script reports the Student-t p-value (df = n-1) and the normal approximation; heavy tails, dependence and selection from many variants weaken it. Statistical significance is not practical significance: compare expectancy to cost uncertainty (e.g. a spread change of X changes expectancy by X per trade).
- Power / sample size: n ~ ((z_(1-a/2) + z_power) * sd / mean)^2 (`trade_stats.py power`); mean and sd are assumptions, not measured edge, so state them as such. Few trades => wide uncertainty; "enough trades" has no universal number.
- Multiple testing: Bonferroni (p*m), Holm (step-down), Benjamini-Hochberg FDR (`trade_stats.py adjust`). m = all variants tried, not only reported. Also say when the Deflated Sharpe Ratio / PBO methods (Bailey & Lopez de Prado) would be appropriate and what inputs they need (number of trials, their variance/returns matrix); do not compute them without those inputs.
- Sharpe-type ratios: state frequency/annualization and that autocorrelation and non-normality distort them.

## Robustness (E)
1. **IS/OOS design**: when was the split fixed, was it chronological, how many times was OOS evaluated, what changed afterwards? If OOS was used for any choice it becomes in-sample -> require a new untouched holdout (forward/live-paper).
2. **Walk-forward**: anchored vs rolling; fixed re-optimization rules; report every window, not the aggregate only; OOS windows concatenated; parameter drift across windows.
3. **Rolling-window / period stability**: metric by year/quarter; share of periods with negative expectancy; dependence on one period.
4. **Parameter sensitivity**: grid/neighbourhood around chosen parameters; performance surface smooth vs spiky; chosen point vs neighbourhood median.
5. **Regime stability**: split by volatility/trend/session/news regime using regime definitions fixed *before* looking at results; no regime selection post hoc.
6. **Portability**: same rules on other instruments/timeframes without re-optimization (as a sanity check, not a requirement; absence of portability may be fine if the rationale is instrument-specific, but then the rationale must be stated).
7. **Stress**: cost shocks (spread x k, slippage added), worst-case fills at stops, gap events, execution delay of n bars, removal of best trades, adverse-order of intrabar events.
8. **Monte Carlo / resampling**: trade-order shuffling (algorithm: permute the pnl list N times, recompute max drawdown each time, report the distribution/percentiles of max DD; it tests path/DD risk and assumes exchangeability; final net profit is unchanged by shuffling), bootstrap (CI), parameter jitter, randomized entry timing baseline ("does the rule beat random entries with the same exits/costs?"). State what each assumes.
9. **Assumption sensitivity**: list assumptions (costs, fill model, data feed) and show how the result changes when each is varied.
10. **Generalization claim**: a result generalizes only to conditions covered by independent evidence; say what is not covered.
