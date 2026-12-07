**Verdict up front: FAIL (claim as reported).** The headline Sharpe of 2.8 is scored on the wrong return series. The code scores each position on the return of the same bar whose return is one of the model's input features. I confirmed this from the code text. It is a research-validity verdict, not a trade recommendation.

How I worked: this was a static code review. I did not run your code, and no `es_5m.csv` was supplied. The 2.8 Sharpe is quoted from you, not reproduced. In the tables below, "code line N" counts lines of the snippet, with `import pandas` as line 1.

## 1. Audit Scope

- **Claim:** 2.8 annualized Sharpe from a RandomForest classifier, ES futures, 5-minute bars (quoted by you, not computed by me).
- **Period, contract, roll method, session coverage:** UNKNOWN. Only the code was supplied.
- **Materials received:** one Python snippet. There is no data file, trade list, cost model, variant count or holdout history.
- **Computed vs quoted:** every number about your strategy is quoted. The only number I computed is a synthetic illustration in section 4.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No file, so A1-A14 are NOT_ASSESSABLE. |
| Bias (all catalog items) | PARTIAL | The code-visible biases are assessed. Several need data or history (see section 3). |
| Statistics | NONE | There is no valid trade list. The code produces a scattered per-bar series, not trades. |
| Backtest & execution | PARTIAL | Logic and event ordering can be read from the code. Costs and fills are absent. |
| OOS & robustness | PARTIAL | The split design is assessable from the code. There is no holdout, so independence is not demonstrable. |

## 2. Data Quality Report

No data file was provided, so I could not run `audit_data.py`. All checks are NOT_ASSESSABLE (A1-A14). The code raises these data questions:

- **Contract rolls (A7, A13):** `pct_change()` on a continuous futures series creates a phantom return at every roll unless the series is back-adjusted. Roll method is UNKNOWN.
- **Session breaks and weekends (A5):** `pct_change()` also turns every session break and weekend gap into a "5-minute return". Session coverage is UNKNOWN.
- **Timezone and bar labelling (A3, A10):** it is UNKNOWN whether `time` is the bar open or close, and what timezone it uses. This matters for the entry-timing finding F-01.
- **Reproducibility (A14):** no hash, source or download date. Finding F-12.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Code lines 7, 11, 12, 17 | `ret[t]` (close[t-1] to close[t]) is a model input. The position at row t is multiplied by `ret[t]` (line 17), not by `ret[t+1]`, which is what the label (line 12) targets. The position is scored on a return that was already known when it was chosen. | Inflates. The direction is certain and the size is unquantified. | Lines 7, 12, 17. The label uses `shift(-1)`, the scoring does not. | **CONFIRMED** | Score `pos[t]` against the next bar's raw return (`ret.shift(-1)`). Add a point-in-time test. |
| Target leakage | Lines 10, 17 | A feature (`ret`) is the same quantity used to compute PnL. The model only has to learn sign(ret_t), which is the feature itself. | Inflates. | Lines 10, 17, and the standardized `ret` at line 11. | **CONFIRMED** | Same fix as above. Also a shuffled-label null test. |
| Data leakage (scaler) | Line 11 | `StandardScaler().fit_transform` is fit on all rows, including the later test rows. | Inflates, probably slightly. Unquantified. | Line 11. | **CONFIRMED** | Fit the scaler on train only, e.g. in a `Pipeline`. |
| Temporal leakage | Line 14 | `train_test_split(..., shuffle=True)` on a time series. Test bars sit between train bars. | Inflates, possibly a lot. Unquantified. | `shuffle=True` on line 14. | **CONFIRMED** | Use a chronological split with an embargo of at least the feature lookback (20 bars). That embargo is my design choice, not a standard cut-off. |
| Train/test contamination (neighbour-label channel) | Lines 8, 10, 12, 14 | `hh20` is a price level that changes slowly, so it works as a time index. A train bar next to a test bar has `y[t-1] = 1(ret[t] > mean)`, which is the test bar's scored outcome. | Inflates. | The label identity follows from lines 12 and 17. Whether the forest actually exploits it is not shown. | **SUSPECTED** | Check: re-run with a chronological split and without `hh20`. If the Sharpe collapses, the channel was active. |
| IS/OOS contamination | Line 14 | There is only one random split. No genuine OOS exists. | The "test" set is in-sample in the sense of rule 5. | Line 14. | **CONFIRMED** (no clean holdout). How often the "test" set was viewed and tweaked is UNKNOWN. | Freeze rules, then evaluate once on an untouched later period. |
| Standardized-return mislabel | Lines 11, 12, 17 | `df[feats] = ...` overwrites `df["ret"]` with z-scores. The label becomes "next z-return > 0", i.e. next return above the full-sample mean. PnL is `pos * z-return`, which is not a P&L. | Distorts the Sharpe in an unknown direction and by an unknown amount. | Lines 11, 12, 17. | **CONFIRMED** (Implementation) | Keep raw `ret` in a separate column for labelling and PnL. |
| Sampling/labeling bias | Lines 11, 12 | `fillna(0)` puts 0 into the first 19 `hh20` rows, which is far from the price level. That distorts the scaler and creates artificial rows. The label ignores costs. | Unquantified. | Lines 11, 12. | **CONFIRMED** (mechanism); impact unquantified | Drop warm-up rows instead of filling them. Build labels net of costs. |
| Selection bias (instrument, period, timeframe) | n/a | It is UNKNOWN whether ES, 5-minute bars and the dates were chosen after trying others. | Unknown. | No history provided. | NOT_ASSESSABLE | State all instruments, timeframes and periods tried. |
| Survivorship | n/a | One futures series, no universe. | n/a | n/a | NOT_APPLICABLE (single instrument, no constituent universe). Roll handling is covered separately in section 2. | none |
| Multiple testing / comparisons | n/a | The number of variants (features, RF settings, seeds, splits) is UNKNOWN. `random_state=1` is a fixed seed. That shows reproducibility, not selection. | Weakens any significance claim. | No variant log. | NOT_ASSESSABLE (variant count UNKNOWN, which caps any verdict at INCONCLUSIVE) | Log every variant tried, including discarded ones. Then run `trade_stats.py adjust --m <all>`. |
| P-hacking | n/a | Optional stopping, metric changes and window changes are not visible in the code. | Unknown. | None. | NOT_ASSESSABLE | Declare the metric and window before the next test. |
| Researcher degrees of freedom | n/a | Choices not visible in the code: feature set, 70/30 ratio, 200 trees, seed, session filter. | Unknown. | None. | NOT_ASSESSABLE | Document who chose what, and when. |
| Parameter selection bias | n/a | No parameter sweep is shown. | Unknown. | None. | NOT_ASSESSABLE | Show the sensitivity surface. |
| Regime selection bias | n/a | No dates are shown. | Unknown. | None. | NOT_ASSESSABLE | Report per-year results, including losing years. |
| Backtest overfitting (aggregate) | n/a | Informational. | n/a | n/a | n/a | n/a |

## 4. Statistical Review

- **No trade list can be built from this code.** The only series is `pos * ret` on a random 30% scatter of bars. There are no entries, exits or holding periods. That is why `trade_stats.py stats` was not run.
- **Not computed, because no valid net-of-cost return series exists:** expectancy, confidence intervals, drawdown, outlier contribution and the multiplicity adjustment (variant count UNKNOWN).
- **Annualization (code line 18):** `sqrt(252*78)` = 140.2. This assumes 78 bars per day (6.5 hours at 5 minutes, my arithmetic) and 252 days. It is only right if the file holds regular-session bars only and the returns are iid. Bars per day in the file are UNKNOWN. Autocorrelation and non-normality distort the Sharpe, and no CI is given.
- **Sharpe uncertainty:** to bound it, use a moving-block bootstrap on the contiguous out-of-sample return series (state the block length and show sensitivity to two or three values), or the Lo (2002) iid standard error as a rough guide.
- **Synthetic illustration (computed by me, not your data):**
  - Set `pos = sign(z_t)` and score it on `z_t` for 200,000 N(0,1) draws.
  - The per-bar Sharpe comes out at 1.32. Multiplied by 140.2, the annualized Sharpe is about 185.6.
  - So a same-bar leak can produce Sharpe values far above 2.8 on pure noise.
  - A partially exploited leak, or one diluted by noise, can land at 2.8. The number 2.8 therefore says nothing about edge in either direction.

## 5. Backtest & Execution Review

| Assumption found | Realistic? | Effect | Status |
|---|---|---|---|
| Signal and PnL on the same bar (line 17) | No. The fill would have to occur before the signal is known. | Inflates. | CONFIRMED |
| Costs: spread, commission, slippage | Not modeled at all. | Inflates. Position can flip every bar, and each flip pays costs. | CONFIRMED (excluded) |
| Position always +1 or -1 (never flat) | n/a | Turnover is unknown but could be high. | CONFIRMED (code line 16) |
| Fill price and latency | Not modeled. | Unquantified. | CONFIRMED (absent) |
| Contract specs (tick size, multiplier, margin) | UNKNOWN. I use no typical values. | Needed for cost conversion. | NOT_ASSESSABLE |

- **Theoretical vs executable.** Theoretical is the claimed 2.8, which is contaminated. Executable is not computable, for three reasons:
  - there is no contiguous time-ordered return series to charge costs against;
  - the flip rate is unknown;
  - your actual cost per flip is unknown.
- **Break-even cost method:** the break-even cost per position change is the mean per-bar return divided by the flip rate, both measured on a corrected, chronological out-of-sample series. Use your own cost values.
- **Costs are excluded.** This is only SUSPECTED as a failure driver. The FAIL does not rest on it.

## 6. OOS & Robustness Review

- **Design:** one random shuffled 70/30 split. There is no chronological holdout, no walk-forward, no purge or embargo, and no per-period results.
- **OOS independence:** not demonstrable. Under rule 5, nothing here is independent out-of-sample. Even if the leakage were fixed, a repeat evaluation of the same data would still be in-sample.
- **Not run:** parameter sensitivity, regime stability, portability, stress, Monte Carlo. All are NOT_ASSESSABLE because there is no valid series.

## 7. Findings Register

| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Implementation problem | Critical | CONFIRMED | Same-bar look-ahead. The position at t is scored on `ret[t]`, which is a model input. The label targets `ret[t+1]`. | Code lines 7, 12, 17 | Score `pos[t]` on the next bar's raw return, then add a point-in-time test. |
| F-02 | Implementation problem | High | CONFIRMED | Standardization overwrites `ret`. The label and PnL use z-scores, not returns. | Code lines 11, 12, 17 | Keep raw returns in a separate column. |
| F-03 | Methodology problem | High | CONFIRMED | Shuffled random split on time series. | Code line 14 | Use a chronological split with an embargo. |
| F-04 | Methodology problem | Medium | CONFIRMED | The scaler is fit on all rows, including test rows. | Code line 11 | Fit on train only. |
| F-05 | Data problem | Medium | SUSPECTED | The level feature `hh20` acts as a time index, so neighbour bars carry the test bar's scored outcome in their labels. | Lines 8, 12, 17 | Re-run chronologically without `hh20`, or replace it with a relative feature such as `close/hh20 - 1`. |
| F-06 | Execution problem | High | CONFIRMED | No costs, slippage or latency. | Whole script | Charge your own costs per position change. |
| F-07 | Lack of evidence | High | CONFIRMED | No genuine OOS holdout. | Line 14 | Freeze the rules, then test once on a later untouched period. |
| F-08 | Lack of evidence | High | NOT_ASSESSABLE | The variant count is UNKNOWN. | None provided | Log all variants. |
| F-09 | Statistical problem | Medium | CONFIRMED | Annualization assumes 78 bars per day and iid returns. There is no CI. | Code line 18 | Compute bars per day from the file and use a block bootstrap. |
| F-10 | Data problem | Medium | SUSPECTED | `pct_change` across rolls and session gaps may create phantom returns. | Line 7 | Use a back-adjusted series and exclude cross-session returns. |
| F-11 | Implementation problem | Low | CONFIRMED | `fillna(0)` on `hh20` warm-up rows, and the RF has no `random_state`. | Lines 11, 15 | Drop warm-up rows and seed the model. |
| F-12 | Lack of evidence | Low | NOT_ASSESSABLE | No data hash, source, timezone or bar-label convention. | None provided | Provide the file hash and the source. |

## 8. Unknowns & Limitations

| Unknown | Impact | How to resolve |
|---|---|---|
| Data file, period, bars per day | The annualization factor and the data audit cannot be checked. | Provide `es_5m.csv` and its sha256. |
| Roll method and timezone | A phantom-return risk. | Name the vendor and the adjustment method. |
| Cost model and ES contract specs | No executable performance. | Give the spread, commission and slippage from your account. |
| Variant count and holdout history | Caps any verdict at INCONCLUSIVE. | Provide a full log of everything tried. |
| Whether the forest exploits F-05 | The size of the inflation. | Re-run chronologically. |

Limitations: this is a static review. The numbers I did not compute cannot be claimed. Fixing F-01 to F-04 does not show the strategy has an edge. It would only make the claim assessable. The FAIL applies to the claim as reported.

## 9. Independent Verdict

**FAIL (claim as reported).**

- **Decisive reason:** F-01, a CONFIRMED look-ahead. Position and scored return come from the same bar, and that return is also a model feature (code lines 7, 12, 17).
- **Supporting reasons:** F-02, F-03 and F-04 are also CONFIRMED. There are no costs, and no clean holdout.
- **Coverage:** Data NONE, Bias PARTIAL, Statistics NONE, Backtest PARTIAL, OOS PARTIAL. A PASS is not possible at this coverage.
- **What would change it:** nothing about the current figure. Only a corrected re-run, as a new claim, can be assessed. It would need:
  - the next-bar scoring fixed;
  - a chronological split;
  - costs included;
  - a fresh untouched holdout.
- **Strategy-level:** the corrected strategy is untested, so the strategy-level question is INCONCLUSIVE until you supply the evidence in section 10.

This is not investment advice, and it does not predict that any version would be profitable. Whether to trade, and the risk you accept, is your decision.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) | Proof it worked |
|---|---|---|---|
| 1 | Score `pos[t]` on `raw_ret[t+1]`. Keep raw and standardized returns in separate columns. | F-01, F-02 | Truncate the data at t and recompute: features and position at t are identical (point-in-time test). A shuffled-label null gives a Sharpe near 0. |
| 2 | Use a chronological split with an embargo of at least the feature lookback. Fit the scaler inside the training fold only. | F-03, F-04 | Re-run. The Sharpe change is the leakage that was removed. |
| 3 | Replace `hh20` with a stationary relative feature. | F-05 | The Sharpe stays stable under a chronological split. |
| 4 | Add per-flip costs from your own account and report the break-even cost. | F-06 | Net expectancy with a CI, plus break-even cost. |
| 5 | Freeze the rules, hash the code and data, and evaluate once on a later holdout. | F-07, F-08, F-12 | A dated hash that precedes the first look at the holdout. |
| 6 | Compute bars per day from the file. Report Sharpe with a block-bootstrap CI and per-year results. | F-09 | The CI and the per-year table. |
| 7 | Use a back-adjusted series. Exclude cross-session returns. | F-10, F-11 | Roll and gap rows listed, with results with and without them. |

**Evidence request list (to move from FAIL on the claim to an assessable strategy):**
1. `es_5m.csv` with its hash, vendor, roll method and timezone. This unlocks the Data area.
2. The cost model: spread, commission and slippage per contract. This unlocks the Execution area.
3. The variant log and the number of times the test set was viewed. This unlocks the multiple-testing and OOS-independence assessment.
