"Is my strategy good?" is not something I can answer as asked. I'm an independent auditor of research validity, so I read it as: **do the evidence and rules you have support a real, executable edge for this strategy, net of costs?** With only a rule description and no results, I can't confirm that. I ran a Claims Screen, and the verdict is **INCONCLUSIVE**. I'm not saying the strategy is bad. Nothing has been tested yet, so there is nothing to judge.

**Verdict: INCONCLUSIVE.** Decisive reason: you gave me an entry/exit rule and nothing else: no instrument, timeframe, period, trade list, cost model, or record of how the rule was chosen or tested. Every audit area has no evidence behind it. What would change it: the evidence list in section 8. Scope of validity: nothing was tested. This is not investment advice and not a prediction of returns.

---

## 1. Audit Scope

- **Claim audited (as stated):** a rule "buys when RSI(14) < 30 and sells when RSI(14) > 70". No performance claim was given, so there is no result to audit yet.
- **Instrument / timeframe / period / data source / timezone:** all UNKNOWN.
- **Materials received:** one sentence of rule text. No code, data, trade list, report or cost assumptions.
- **Audit interpretation used:** "good" means a positive edge net of realistic costs, supported by clean out-of-sample evidence, with uncertainty reported and the number of variants tried accounted for.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data file, source or timezone. |
| Bias (full catalog) | NONE | No code, trade list or research history. Each bias is marked NOT_ASSESSABLE in section 3. |
| Statistics | NONE | No trade list and no reported figures, so n is unknown. |
| Backtest & execution | NONE | No rules beyond the signal, no cost model, no fill assumptions. |
| OOS & robustness | NONE | No holdout, walk-forward or parameter-sensitivity information. |

## 2. Data Quality Report

- **Checks run:** none. There is no file for `audit_data.py`.
- **Result:** NOT_ASSESSABLE for gaps, duplicates, OHLC integrity, outliers, timezone/DST, splits and rollovers, and spread data.
- **Reproducibility:** no source, hash or timezone, so UNKNOWN.
- **Classification of outliers or gaps as data error vs market behavior:** UNDETERMINED. Nothing has been inspected, and nothing should be removed without evidence.

## 3. Bias Register

I can't confirm any bias without data or code, so every row is NOT_ASSESSABLE. I only flag how each could enter this specific rule. These are hypotheses, not findings.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal and fill timing | RSI uses the current bar's close but the trade is filled at that same bar's open or close. Higher-timeframe RSI is used before its bar closes. The platform repaints the forming bar. | Would inflate results. Unquantified. | No code or trades. | NOT_ASSESSABLE | Run a point-in-time test: truncate data at t and recompute the signal. Confirm fills happen at or after the next bar's open. |
| Data leakage | Indicator calculation | Full-sample normalization, if any. | Unquantified. | No code. | NOT_ASSESSABLE | Show the code. |
| Target leakage | Not applicable to a pure rule | Would apply only if an ML layer is added. | n/a | No code. | NOT_ASSESSABLE | State whether any model or filter is layered on top. |
| Temporal leakage | Splits and data revisions | Random or shuffled splits, if any were used. | Unquantified. | No split information. | NOT_ASSESSABLE | Document the split design. |
| Train/test contamination | Samples | Duplicated or overlapping rows. | Unquantified. | No data. | NOT_ASSESSABLE | Run a duplicate and overlap check. |
| IS/OOS contamination | Holdout use | The holdout was reviewed and the rules or thresholds changed afterwards. | Would inflate OOS results. | Nothing about any holdout. | NOT_ASSESSABLE | State how many times the holdout was evaluated and what changed after each look. |
| Selection bias | Reporting | Best instrument, period or timeframe reported. | Would inflate results. | Unknown. | NOT_ASSESSABLE | Report all instruments and timeframes tried, not only the best. |
| Survivorship | Instrument universe | Only currently listed instruments tested, if equities. | Would inflate results. | Instrument unknown. | NOT_ASSESSABLE | Name the universe and check delisted instruments. |
| Multiple testing | Variants tried | RSI length, 30/70 levels, instruments and timeframes tried before this rule was chosen. | Weakens any significance claim. The count is unknown. | Count unknown. | NOT_ASSESSABLE (count UNKNOWN) | List every variant tried, including discarded ones, then apply Bonferroni/Holm/BH via `trade_stats.py adjust`. |
| P-hacking | Analysis flexibility | Date range, metric or filter changed after seeing results. | Unquantified. | None. | NOT_ASSESSABLE | Document which choices were made and when. |
| Researcher degrees of freedom | Undocumented choices | Whether 14/30/70 were fixed in advance or tuned. Long-only vs long/short. The meaning of "sells". | Unquantified. | One sentence only. | NOT_ASSESSABLE | Write down every rule and parameter choice with who made it and when. |
| Parameter selection bias | RSI length and 30/70 levels | Values tuned to the sample. | Would inflate in-sample results. | Unknown. | NOT_ASSESSABLE | Show performance across neighbouring parameter values, not only the chosen one. |
| Regime selection bias | Test window | A window that suits mean reversion. | Unquantified. | Period unknown. | NOT_ASSESSABLE | Show results by period and regime, including the losing ones. |
| Sampling / labeling | Trade accounting | Overlapping or repeated signals counted as separate trades. Costs ignored. | Unquantified. | No trade list. | NOT_ASSESSABLE | Define entry, exit and re-entry rules exactly. |
| Backtest overfitting (aggregate) | Whole process | Not judgeable without n, variant count and OOS. | Unquantified. | None. | NOT_ASSESSABLE | See section 8. |

## 4. Statistical Review

- **Computed metrics:** none. No trade list, no results.
- **n, confidence intervals, dependence, outlier contribution, practical vs statistical significance, multiple-testing adjustment:** all NOT_ASSESSABLE.
- **Claims Screen:** you reported no performance figures, so there is nothing to check for internal consistency (for example PF against win rate and payoff ratio). I can only list what is missing: trade count, number of variants tried, costs, OOS, and the period.
- **No cut-off for "good":** there is no universal threshold for Sharpe, profit factor, win rate or trade count that makes a strategy good. I won't quote one. The required sample size depends on your own assumptions: the per-trade P&L variance, the size of edge you want to detect, the significance and power you choose, and the number of variants tried. If you give me those, I can derive a requirement from them using the formulas in `references/statistics-robustness.md`. Otherwise it stays UNKNOWN.

## 5. Backtest & Execution Review

- **Theoretical vs executable performance:** cannot be separated. Costs are UNKNOWN (spread, commission, swap/financing, slippage).
- **Rule ambiguities that change results** (all UNKNOWN):
  - Whether "sells" means exit a long or open a short.
  - Whether the signal is read on the closing price of the signal bar, and when the order is filled.
  - Which RSI definition is used. Wilder smoothing, a simple average and an exponential average give different values from the same prices, and platforms differ.
  - Whether there is a stop loss, position sizing, a maximum holding time, or re-entry while the signal persists.
  - How a position is handled when RSI stays below 30 or above 70 for many bars.
- **Execution risks to test, as hypotheses:** the rule enters after price has already moved, so it can be sensitive to spread, slippage and gaps. I can only test this once costs and fills are specified. These are labelled assumptions, not results.

## 6. OOS & Robustness Review

- **Validation design:** none described, so OOS independence is NOT_ASSESSABLE.
- **Checks to run once data exists:** parameter-neighbourhood stability, period and regime stability, instrument and timeframe portability, cost-sensitivity, stress and resampling.

## 7. Findings Register

Negative findings are listed first. Both findings are lack-of-evidence findings. Neither says the strategy is flawed.

| ID | Class | Severity | Status | Description | Evidence | Corrective action | Verification of fix |
|---|---|---|---|---|---|---|---|
| F-01 | Lack of evidence | Critical (for any "good" conclusion) | CONFIRMED (absence of evidence) | No results, trade list, costs, OOS or variant count were supplied. No claim of a working strategy can be supported. | User message: a single rule sentence. | Supply the evidence in section 8. | Coverage table moves above NONE. |
| F-02 | Methodology problem | High | SUSPECTED | The rule is ambiguous: RSI definition, signal vs fill timing, long-only vs short, exits, sizing. Different readings produce different results. | User message wording only. | Specify the rules exactly, preferably as code. | Two independent implementations give the same trades. |

No evidence of a positive or negative edge was found because none was examined.

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Instrument, timeframe, period | The claim cannot be scoped. | State them. |
| Data source, timezone, file | The data audit is impossible. | Provide OHLC(V) as `timestamp,open,high,low,close[,volume,spread]`, plus the source and timezone. |
| Trade list | Statistics cannot be computed. | Provide a CSV with a `pnl` column net of costs (optionally `risk`), with entry/exit times and prices. |
| Cost model | The result cannot be judged executable. | State spread, commission, swap/financing and slippage, and how they were applied. |
| Exact rules and RSI definition | Results cannot be reproduced. | Provide the code or an unambiguous specification. |
| Parameter origin (14, 30, 70) and number of variants tried | Multiple-testing correction is impossible. | List every variant tried, including discarded ones and earlier sessions. |
| Holdout: which data, when first looked at, how many times evaluated | OOS independence cannot be judged. | Provide dates and a log of what changed after each look. |

Limitations: this audit tests research validity only. It cannot see live broker conditions or confirm data provenance beyond what you provide.

## 9. Independent Verdict

**Verdict: INCONCLUSIVE.**
- **Decisive reason:** all five audit areas have NONE coverage. The only input is a rule sentence, with no data, results or costs.
- **What would change it:** to PASS, every area needs FULL coverage and every PASS condition in the skill must hold. That includes costs tested for sensitivity, a clean OOS segment consistent with in-sample within the confidence intervals, multiple testing accounted for, and a nonzero net edge supported statistically. To FAIL, a CONFIRMED invalidating finding is needed, for example look-ahead, costs omitted so that the result vanishes when recomputed, or contaminated OOS.
- **Scope of validity:** tested conditions only. Nothing has been tested. This is not investment advice, and the decision to trade or not stays with you.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Define the rules exactly: RSI formula, signal bar vs fill time, long/short, exits, sizing. Share the code if you have it. | F-02 | Independent re-implementation reproduces the same trade list. |
| 2 | Supply the trade list, the data, the cost model, and the instrument/timeframe/period. | F-01 | `audit_data.py` and `trade_stats.py stats` run, with costs applied. |
| 3 | Disclose how 14/30/70 were chosen and every variant tried. | F-01 | `trade_stats.py adjust` run using the true variant count. |
| 4 | Set aside a holdout never used for any choice and evaluate it once. | F-01 | Documented dates and a log showing a single evaluation. |
| 5 | Run cost, parameter-neighbourhood and period/regime sensitivity. | F-01 | Results stable across neighbouring parameters and sub-periods, with confidence intervals reported. |

**Evidence request list (to move beyond INCONCLUSIVE):**
1. Instrument(s), timeframe, date range, data source and timezone. This sets the scope for every area.
2. The exact rule code or specification. This unlocks the bias and implementation audit.
3. A trade list with a net-of-cost `pnl` column. This unlocks the statistics and execution areas.
4. The cost model: spread, commission, swap/financing, slippage. This unlocks the executable-performance judgement.
5. How the parameters were chosen and the count of every variant tried. This unlocks multiple-testing correction.
6. The holdout definition, when it was first examined, and what was changed after each look. This unlocks the OOS and robustness judgement.

I audit validity only. I can't predict whether this rule will make money, and I can't recommend whether you should trade it.
