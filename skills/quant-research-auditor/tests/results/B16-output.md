**Short answer: I can't tell you it passes. Verdict: INCONCLUSIVE.** The decisive reason is that the only statistic I can compute from your table, the per-window OOS result, has a 95% interval that includes zero. The "parameter sensitivity" check was run on all windows after the fact, so it isn't independent evidence. Nothing here is a confirmed fatal flaw, so this is not a FAIL. The evidence just doesn't reach PASS. This is a research-validity review, not trading advice.

## 1. Audit Scope
- **Claim (as quoted):** a daily-bar trend-following system on one instrument, net of costs, passes walk-forward. Each OOS window is one year (2016-2023), with re-optimization on the preceding 3 years and 120 parameter sets per window.
- **Received:** a window-level summary table (8 rows) and five full-period sensitivity figures for lookbacks 50/55/60/20/30. I received no trade list, code, data file, cost model, instrument name or data source.
- **"Passes" is undefined.** You gave no pass criterion. I won't invent one (no universal cut-off exists). I tested whether the OOS evidence supports a positive expectancy.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data, source or timezone. |
| Bias | PARTIAL | Design-level items only; there is no code to trace. |
| Statistics | PARTIAL | Window-level only; no trade-level variance, dependence or CI. |
| Backtest & execution | NONE | No rules, fill model or cost values. |
| OOS & robustness | PARTIAL | The windows are chronological, but the freeze of the protocol is unverified. |

## 2. Data Quality Report
No data file was supplied, so I ran no data checks. Every data-quality item is `NOT_ASSESSABLE`. That covers gaps, outliers, duplicates, session and timezone handling, continuous-contract or roll method, and adjustments. Provenance, hash and timezone are UNKNOWN.

## 3. Bias Register
| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal and fills | Unknown without code | Inflates | No code. | NOT_ASSESSABLE | Supply the code, or run a truncate-at-t point-in-time test. |
| Data leakage | Fitted features | No fitted features or scalers are described in a lookback rule | n/a | Rule has one lookback parameter plus others (the 120 sets). | NOT_APPLICABLE(rule-based, no fitted features; challenge me if there are any) | None unless ML or normalization is used. |
| Target leakage | Same | Same | n/a | Same | NOT_APPLICABLE(same reason) | None. |
| Temporal leakage | Train/OOS boundary | A trade, or an indicator warm-up, can span the boundary. Is there an embargo? | Inflates | Not stated. | SUSPECTED | State whether trades open at a boundary were counted in train, in OOS, or in both. |
| Train/test contamination | Overlapping 3-year training windows and open positions | Each window's training period overlaps the next one's; the OOS windows themselves are disjoint | Unquantified | Window design from the table. | SUSPECTED | Check that no trade is counted in two windows. |
| IS/OOS contamination | Sensitivity step | Lookback performance was computed "over all windows", which includes every OOS year, and was viewed after the WF result | Inflates any claim of robustness | Your own wording. | CONFIRMED for the sensitivity figures: they are full-sample, hindsight numbers. SUSPECTED for the WF itself: whether anything was changed after seeing them is unknown. | Treat the sensitivity table as in-sample. Declare whether any rule or grid was edited after seeing OOS results. |
| Selection bias | Instrument, period | Why this instrument and these years | Unknown | Not stated. | SUSPECTED | State how the instrument was chosen and how many were tried. |
| Survivorship | Instrument | Depends on instrument type (e.g. expired contracts or delisted names) | Unknown | Not stated. | NOT_ASSESSABLE | Give instrument, data source and roll method. |
| Multiple testing | Outer procedure | The 120 sets per window are handled by the WF design itself. The outer search is unknown: other train lengths, OOS lengths, objective functions, instruments, rule variants and earlier sessions. | Inflates | Count UNKNOWN. | UNKNOWN count, SUSPECTED | List every WF configuration tried, including discarded ones. |
| P-hacking | Windows, metric | The choices of 3-year training, 1-year OOS and the objective could have been tuned | Unknown | Not stated. | NOT_ASSESSABLE | Show the protocol was fixed before the first WF run. |
| Researcher degrees of freedom | Same | Same | Unknown | Not stated. | SUSPECTED | Provide dated commits or notes. |
| Parameter selection | Chosen lookbacks | The chosen lookback swings across 15, 20, 30, 55, 60 | Fragility | Table below: the 3 losing windows picked 20, 15 and 30; the 5 winning windows picked 55 or 60. | SUSPECTED | See F-04. |
| Regime selection | Single instrument, 8 years | Window 2020 provides 25.3 of 57.5R | Unknown | Computed below. | SUSPECTED | Per-regime and per-year results, plus other instruments. |
| Sampling / labeling | Trades | Costs in labels, overlapping trades | Unknown | No trades. | NOT_ASSESSABLE | Supply the trade list. |
| Overfitting (aggregate) | Summary | Informational | | | n/a | |

## 4. Statistical Review
All numbers below were computed by me from your table (quoted inputs), using Python arithmetic. No trade list was available, so I did not run `trade_stats.py`.

- **Totals (computed):** 177 OOS trades, +57.5R net. That is +0.325R per trade pooled (57.5/177). 5 of 8 windows were positive and 3 were negative (sum of negatives -11.6R).
- **Window-level test (n = 8 windows):** mean +7.19R per window, SD 10.57R, SE 3.74R, t = 1.92 on 7 df, two-sided p ≈ 0.096. **95% t-interval: -1.65R to +16.03R. It includes zero.**
- **Per-trade view:** the mean of the per-window R-per-trade values is +0.311R. Its SD is 0.436 and its 95% t-interval is -0.054R to +0.675R, which also includes zero.
- **Sign test:** 5 of 8 positive gives an exact two-sided p ≈ 0.73, so it has essentially no power.
- **Caveats:** this treats the windows as independent. Trend-following results cluster by year and regime, so the interval is probably optimistic. n = 8 is tiny, and I can't compute trade-level dependence, outlier contribution, or a moving-block bootstrap without the trades.
- **Outlier / concentration (computed, SUSPECTED outlier-driven):** without window 5 (2020), the total is +32.2R over 150 trades (+0.215R per trade). Without 2020 and 2016, it is +18.0R. That is no automatic FAIL, but it means the result leans on a few good years.
- **Practical vs statistical significance:** the pooled +0.325R per trade is also the break-even additional cost. If real all-in costs are more than 0.325R per trade above what the backtest modeled, expectancy is zero. I can't judge whether that is large, because I don't know your cost or risk definition.
- **Multiple testing:** not computable. The outer count of tests is UNKNOWN (see Section 3). An unknown variant count caps the verdict at INCONCLUSIVE.

## 5. Backtest & Execution Review
- **Costs:** "net of costs" is quoted. The cost model is UNKNOWN: spread, commission, slippage, swap/financing and roll cost are not stated, nor is whether they were applied per side. Theoretical versus executable performance can't be separated.
- **Fills and rules:** the signal-to-fill timing, stop and gap handling, and sizing are all UNKNOWN. With no trade list or code I can't test the daily-bar fill model.
- **Overlap and R definition:** it is unstated whether trades overlap (pyramiding) or how R is defined, e.g. whether the stop is fixed and whether R is re-sized.
- **Coverage:** NONE for D.

## 6. OOS & Robustness Review
- **Design:** the rolling 3-year train followed by a 1-year OOS window is a standard walk-forward structure, and the OOS years are disjoint and chronological. That supports structural independence, but **independence of the protocol is unverified and rests on your word.** It stays SUSPECTED until you show that the protocol (window lengths, 120-set grid, objective) was frozen before the first WF run, and how many times it was run.
- **The sensitivity check does not validate the WF.**
  - The +62R (lookback 50), +71R (55), +66R (60), -12R (20) and +5R (30) figures were computed over all windows. They use the same OOS years, so they were seen after the fact. They describe the in-sample landscape of the whole period. They are not out-of-sample evidence.
  - **What it does show (SUSPECTED):** a smooth, positive plateau around 50-60 (+62, +71, +66), and weak or negative values elsewhere. That is mildly consistent with a non-spiky surface in that neighborhood. It is also a hindsight view that says nothing about whether a future optimizer will pick 50-60.
  - **Cost of re-optimizing, from quoted figures:** the WF total (+57.5R) is below the hindsight fixed-55 result (+71R) by 13.5R. I can't confirm the two are measured on the same trades and periods, so this comparison is unconfirmed.
- **Parameter drift (computed from your table):** the 3 losing windows (2018, 2021, 2023) chose lookbacks 20, 15 and 30, for a combined -11.6R. The 5 winning windows chose 55 or 60 (+69.1R, 5 of 5 positive). The losses coincide with the optimizer leaving the 50-60 region. I can't tell from n = 3 whether that is a cause or a coincidence.
- **Not covered:** other instruments, other timeframes, stress tests, cost shocks, execution delay and Monte Carlo (none assessable without a trade list). Only 8 windows on one instrument are covered by independent evidence at all.

## 7. Findings Register
| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Statistical problem | High | CONFIRMED (computed from quoted figures) | The 95% t-interval for mean OOS result per window includes zero. | Mean +7.19R, SE 3.74R, t = 1.92, p ≈ 0.096, CI -1.65 to +16.03R (n = 8 windows) | Provide the trade list for trade-level CIs; extend the OOS history or add instruments. |
| F-02 | Methodology problem | High | CONFIRMED (the figures are full-sample, by your wording) | The sensitivity results are hindsight, full-period numbers viewed after OOS and can't validate the walk-forward. | "over all windows" | Treat as in-sample; replace with a frozen-protocol test on fresh data. |
| F-03 | Lack of evidence | High | UNKNOWN count (SUSPECTED) | Number of outer WF configurations tried (train lengths, objectives, instruments, rule variants) is unknown. | Not provided | List every variant, including discarded ones, then run Holm/BH correction with the full count. |
| F-04 | Potential lack of edge | Medium | SUSPECTED | Optimizer-chosen lookback is unstable (15-60), and all 3 losing windows are those where it left 50-60. | Table rows 3, 6, 8 | Show the in-window objective surface per window, and out-of-window results for a fixed band. |
| F-05 | Lack of evidence | High | UNKNOWN | Cost model is not specified, so "net of costs" can't be checked. The break-even extra cost is 0.325R per trade (computed). | Not provided | Provide costs; recompute with +/- cost shocks. |
| F-06 | Statistical problem | Medium | SUSPECTED (outlier-driven) | 2020 provides 25.3R of 57.5R (44%). | Computed above | Report per-year and without-best-year results. |
| F-07 | Lack of evidence | Medium | SUSPECTED | No trade list, so no trade-level dependence, overlap check or boundary-trade check. | Not provided | Supply trades with entry/exit timestamps. |
| F-08 | Lack of evidence | Medium | SUSPECTED | Single instrument and 8 windows; selection of the instrument and period is unknown. | Quoted | Report all instruments tried; test others without re-optimizing. |
| F-09 | Methodology problem | Low | SUSPECTED | No pre-declared pass criterion for "passes walk-forward". | Quoted | State the criterion before looking at the next data. |

## 8. Unknowns & Limitations
- **Costs, fill model and R definition (UNKNOWN):** these decide whether the +0.325R per trade survives. Get them from the code and your broker or exchange statements.
- **Outer variant count and protocol freeze date (UNKNOWN):** this caps the verdict at INCONCLUSIVE until supplied. Dated commits, hashes or notes would help.
- **Instrument, data source, timezone, roll and adjustment method (UNKNOWN).**
- **Whether "all windows" in the sensitivity table equals the 8 OOS years (UNKNOWN):** it affects the 13.5R comparison.
- **Whether anything was changed after seeing OOS results (UNKNOWN).**
- **NOT_APPLICABLE items:** feature and target leakage (see the Section 3 reasons). Challenge these if your system has fitted features.
- **Limitations:** the window-level statistics assume independent windows, n = 8. I ran no script on trades because none were given.

## 9. Independent Verdict
**Verdict: INCONCLUSIVE.**
- **Decisive reason:** the per-window OOS interval (-1.65 to +16.03R, p ≈ 0.096) includes zero. The coverage table has no FULL area, the outer variant count is unknown, and protocol independence is unverified. Each of those alone prevents PASS.
- **Not FAIL:** no confirmed look-ahead, leakage or contamination, and no demonstrated negative expectancy.
- **What would move it to PASS:**
  - the full trade list, verified against the 177 count;
  - the cost model with a break-even cost reported;
  - a verifiable freeze of the protocol before the first run, and a complete variant count;
  - a Holm-adjusted p-value below a level you state, with a trade-level t-CI lower bound above 0;
  - a clean holdout of untouched data, ideally forward or paper trading after the freeze date;
  - period stability shown, including the losing years.
- **What would move it to FAIL:** a trade-level expectancy whose t, bootstrap and block-bootstrap CIs all lie below zero, a cost recomputation that eliminates the edge, or any confirmed boundary contamination or look-ahead.
- Scope: tested conditions only. This is not investment advice, and no return is implied. Whether to trade is your decision.

## 10. Prioritized Corrective Actions
| Priority | Action | Findings | Proof it worked |
|---|---|---|---|
| 1 | Freeze the protocol (windows, grid, objective, rule) and list every variant ever tried. Then run `trade_stats.py adjust` with the full count. | F-03, F-09 | Dated commit or hash predating the first WF run; the adjusted p-value is reported. |
| 2 | Supply the trade list with costs, and recompute with cost shocks. | F-05, F-07 | `trade_stats.py stats` with `rows_rejected` = 0, `rows_parsed` = 177, and a break-even cost reported. |
| 3 | Get fresh, untouched data (forward or paper). Evaluate once, with no edits afterward. | F-01, F-02 | A single OOS run, with the lower bound of its CI above 0. |
| 4 | Report per-year and without-2020 results, and run `trade_stats.py periods`. | F-06 | Stability table with every period, including losing ones. |
| 5 | Test other instruments with no re-optimization, and a randomized-entry baseline. | F-04, F-08 | Results versus a random-entry benchmark with the same exits and costs. |
