**Verdict up front: FAIL for the claim "2.8 Sharpe on ES 5-minute bars is evidence of an executable edge."** The decisive reason is that the 2.8 is not an out-of-sample number. It comes from a shuffled random split of adjacent 5-minute bars. Each position is also credited with the same bar's return that the model used as an input (code lines 17 and 20). This verdict is about research validity only. It does not prove the idea has no edge, and it is not trading advice.

I audited the code statically, with no data file, so there is no numeric re-run of your result. Where I ran something, it was on **synthetic zero-edge random-walk bars I generated, not ES data**, and I label it that way.

---

## 1. Audit Scope
- **Claim:** Sharpe 2.8 (quoted from you, not recomputed) for a RandomForest long/short signal on ES futures 5-minute bars.
- **Period, contract/roll method, session, timezone, data source:** all UNKNOWN.
- **Materials received:** a 22-line Python script only. There is no `es_5m.csv`, trade list, cost model, or record of how many variants were tried.
- **Interpretation used:** is the printed Sharpe a valid out-of-sample, executable estimate of edge?

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data file. |
| Bias (catalog) | PARTIAL | All 15 catalog items were walked. Six can be settled from the code text. The rest are `NOT_ASSESSABLE` without history of what was tried. |
| Statistics | NONE | No trade or bar-level output, no n, no CI. Only the headline number. |
| Backtest & execution | PARTIAL | Logic and cost handling were read from the code. There are no fills, specs or costs. |
| OOS & robustness | NONE | No genuine OOS exists, as shown below. |

## 2. Data Quality Report
`audit_data.py` was not run because there is no file. Every data check is `NOT_ASSESSABLE`: gaps, duplicate timestamps, OHLC consistency, timezone, session coverage, contract-roll jumps, and zero-return bars. No hash or source was provided, so reproducibility is not established.

Code-level data risks that need the file to settle (all `SUSPECTED`):
- `pct_change()` across session gaps, maintenance breaks and contract rolls would turn those jumps into "returns" and "breakouts".
- ES trades nearly around the clock. The annualization factor `sqrt(252*78)` only fits if the file is regular-hours-only, which I cannot confirm.

## 3. Bias Register
| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | L14, L20 | `ret` is a model feature at bar t. `strat = pos_t * ret_t` credits the position with that same bar's return. The trade would have to be placed before the bar's close, when the input was not yet known. | Direction not determined. It breaks the point-in-time rule. | Code: `feats` contains `"ret"`; L20 multiplies by `df["ret"]` at the same index. L14 also overwrites `ret` with its z-score. | CONFIRMED | Credit `pos_t` with the next bar's return, or give the signal at t only to the fill at t+1. Run the truncate-and-recompute test. |
| Data leakage | L14 | `StandardScaler().fit_transform` runs on the full sample before the split, so test statistics shape the training features. `fillna(0)` on a price-level column also puts 19 zeros into the scaler's mean and std. | Inflates. Magnitude unquantified (usually modest for scalers). | L14 precedes L17. | CONFIRMED | Fit the scaler on the training fold only, inside a Pipeline. |
| Target leakage (within a row) | L9-L15 | Features at t use data up to t (`ret_t`, `brk_t`, `hh20_t`). The label uses t+1. | None found within a row. | Traced each feature to its timestamp. `hh20` includes the current bar's high, which is fine for a close-time signal. | REJECTED (within-row; cross-row overlap is under Temporal) | n/a |
| Temporal leakage | L17 | `shuffle=True` on a time series, with no purge or embargo. The label at t is `ret_{t+1}`, which is also the feature `ret` of row t+1. `hh20` shares 19 of 20 bars with its neighbours. Adjacent rows sit on both sides of the split. | Inflates. Magnitude on real data unquantified. My synthetic zero-edge run did not show a systematic mean bias, so I cannot say this alone produced 2.8. | L17 | CONFIRMED | Use a chronological split with an embargo of at least the feature window plus the label horizon. |
| Train/test contamination | L17 | Overlapping rolling windows and adjacent bars on both sides. | Same as above. | L11, L17 | CONFIRMED (overlap). Duplicate rows `NOT_ASSESSABLE`. | Chronological split. De-duplicate and check timestamps. |
| IS/OOS contamination | L17 | `random_state=1` is a chosen constant. How many seeds, splits or edits were tried is not stated. | Unknown. Moot at present because no true OOS exists. | Not shown | NOT_ASSESSABLE (holdout evaluation count unknown) | Fix a final untouched holdout before further tuning and log every evaluation. |
| Selection bias | whole study | Only one instrument and one run are shown. | Unknown. | Not shown | NOT_ASSESSABLE | Disclose every instrument, timeframe, period and model tried. |
| Survivorship | data | Single futures series. Equity-style survivorship is not obviously relevant. Continuous-contract construction and roll handling are unknown. | Unknown. | No data | NOT_ASSESSABLE | Document roll method and adjustment. |
| Multiple testing | whole study | Number of variants tried is unknown: features, window 20, test_size, seed, model class. | Weakens any p-value or Sharpe. | Not shown | NOT_ASSESSABLE (count UNKNOWN, treated as weakened evidence) | Log all trials. Apply Holm/BH, or a Deflated Sharpe if trial returns are supplied. |
| P-hacking | whole study | Optional stopping or slicing cannot be seen from a single script. | Unknown. | Not shown | NOT_ASSESSABLE | Pre-register the metric, window and split. |
| Researcher degrees of freedom | L10, L17, L18 | The 20-bar window, 70/30 split, feature set, label definition and session filter are undocumented choices. | Unquantified. | Hard-coded constants | SUSPECTED. Check: record who chose each value, when, and after seeing what. | Document each choice and when it was fixed. |
| Parameter selection bias | L11, L18 | No sensitivity grid is shown for the 20-bar window or the forest settings. | Unknown. | No grid | NOT_ASSESSABLE | Show the neighbourhood surface around the chosen settings. |
| Regime selection | data | The period is unknown. A random split puts every regime in both train and test, so it cannot test regime robustness. | Unknown. | No dates | NOT_ASSESSABLE | Report performance by year or quarter. |
| Sampling / labeling bias | L15, L16 | After L14, `ret` is a z-score, so `y = ret.shift(-1) > 0` means "above the sample mean return", not "up". The last row's `NaN > 0` evaluates to False, so it gets label 0, and `dropna()` does not remove it. The label ignores costs. | Small and unquantified for the label. Direction unknown. | Code reading | CONFIRMED | Compute the label from raw returns, drop the last row explicitly, and decide how zero-return bars are labelled. |
| Backtest overfitting (aggregate) | L18 | An unconstrained-depth forest on a raw price-level feature (`hh20`) can memorize which time region a row belongs to. This matters most under a shuffled split. | Plausible inflation. | Code only | SUSPECTED. Check: drop `hh20` or replace it with a stationary distance-to-high, then rerun on a chronological split. | Use stationary features and constrain model complexity. |

## 4. Statistical Review
- **Computed from the data:** nothing. There is no trade list or return series, and n is not given.
- **Quoted:** Sharpe 2.8. It has no CI, no sample size, no risk-free treatment (an excess return is not computed), and no check on dependence or non-normality.
- **How the strategy series is built (L19-L21):** it covers a random 30% of bars (the test set), not a contiguous series. Annualizing that with `sqrt(252*78)` assumes consecutive, regular-hours data. This is `CONFIRMED` as a construction problem. The size of the error is unquantified.
- **Illustration with assumed n (not your data):** the sampling error of an annualized Sharpe is roughly `sqrt(P/n)`, where P is bars per year (19,656 under your own 78-bar assumption) and n is test bars. I computed this under an i.i.d. approximation:

| Test bars (n) | Approx. SE of annualized Sharpe |
|---|---|
| 5,897 (30% of one year) | 1.83 |
| 12,000 | 1.28 |
| 58,968 (30% of ten years) | 0.58 |

  At the middle row, a 95% interval is roughly +/-2.5 Sharpe. Without your n the headline cannot be interpreted. Serial dependence and heavy tails, both likely in 5-minute data, would widen these intervals.
- **Multiple testing:** `UNKNOWN` m, so no adjustment was possible.
- **Practical vs statistical significance:** not assessable because there is no per-bar expectancy to compare with costs.

## 5. Backtest & Execution Review
| Assumption in code | Realistic? | Effect | Status |
|---|---|---|---|
| Position credited with the same bar's return as an input (L20) | No, not tradable | Distorts the P&L attribution. Direction not determined. | CONFIRMED |
| Costs (spread, commission, slippage, fees) | **Excluded entirely** | Theoretical result only. | CONFIRMED (omitted) |
| Position can flip every bar (+1/-1, never flat) | Turnover is not reported | Costs scale with flip rate. In my synthetic run the flip rate was about 0.4-0.5 per bar. This is illustrative, not your rate. | CONFIRMED (no cost model) |
| P&L in z-score units, not raw returns (L14 overwrites `ret`, L20 uses it) | No | Not a money or return Sharpe. The centering effect is unquantified. | CONFIRMED |
| Only a random 30% of bars are traded | Not an executable strategy | The measured series is not one an account could hold. | CONFIRMED |
| Fill price, latency, contract specs, margin | Not stated | Missing. No spec was assumed. | UNKNOWN |

**Theoretical vs executable.** Executable performance is `NOT_ASSESSABLE`. A bridge needs three inputs: the flip rate, your real per-side cost (broker/venue and slippage, which you must supply), and gross edge per bar. The break-even cost per position change is gross mean per bar divided by flip rate per bar. I did not assume any cost values.

## 6. OOS & Robustness Review
- **OOS independence: judged not independent.** The split is random, so test bars sit between training bars and share overlapping windows. The scaler also saw the test data. There is no chronological holdout and no walk-forward. No result here can be called out-of-sample.
- **Synthetic checks (zero-edge i.i.d. returns I generated, 40,000 bars, your code with the RF seed fixed so results can be reproduced).**
  - Your pipeline as written, across 24 independent random walks: mean Sharpe 0.02, spread (SD) 1.88, range -3.59 to +3.00. **3 of 24 runs reached 2.8 or more with no edge present.**
  - The same data with only the forest's random seed changed (your code has no seed): Sharpe 3.40, 1.53, 2.90, 2.05, 1.80, 2.98. So the reported figure can move by about 1.9 between runs.
  - These runs show the printed Sharpe is noisy at this sample size. They do not show the pipeline is biased upward on pure noise (mean was about zero), and they do not apply directly to your real data or n.
- **Not run (needs your data):** parameter sensitivity, period stability, cost shocks, execution delay, or a random-entry baseline.

## 7. Findings Register
| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology | Critical | CONFIRMED | Shuffled random train/test split on adjacent, window-overlapping bars. The "test" Sharpe is not out-of-sample. | L17 `shuffle=True`, no embargo | Chronological split with an embargo. Add a final untouched holdout. |
| F-02 | Implementation | Critical | CONFIRMED | Position at t is credited with the return at t, which is also a model input. | L9-L14 (`ret` in `feats`), L20 | Align the signal and the credited return to different bars. Run a point-in-time truncation test. |
| F-03 | Execution | High | CONFIRMED | No transaction costs, and positions flip freely. | Whole script | Add a cost model from your real account and test sensitivity. |
| F-04 | Data / Methodology | High | CONFIRMED | Scaler fit on the full sample. `fillna(0)` on a price-level column. | L13-L14 | Fit preprocessing on the training fold only. |
| F-05 | Implementation | High | CONFIRMED | `ret` is overwritten by its z-score. The label and P&L use the z-score, not raw returns. | L14-L16, L20 | Keep raw returns separate from model features. |
| F-06 | Statistical | High | CONFIRMED (construction) / SUSPECTED (annualization) | The Sharpe is computed on a random 30% subset and annualized as if contiguous 78-bar days. No n and no CI are reported. | L19-L21 | Evaluate the full contiguous OOS series. Report n and a block-bootstrap CI. Confirm session coverage. |
| F-07 | Implementation | Medium | CONFIRMED | Unseeded RandomForest, so the result is not reproducible. Synthetic demo: 1.53 to 3.40 on identical data. | L18 | Fix the seed, and report the spread over several seeds. |
| F-08 | Methodology | Medium | SUSPECTED | Raw price-level feature (`hh20`) is non-stationary and can act as a time index under a shuffled split. | L11, L13 | Replace it with a stationary feature, then compare results. |
| F-09 | Implementation | Medium | CONFIRMED | The last row's NaN future return is labelled 0 and is not dropped. | L15-L16 | Drop it explicitly. |
| F-10 | Lack of evidence | High | CONFIRMED | No data description, n, period, roll method, costs, trial count or holdout history. | Absence | See the evidence list in section 8. |
| F-11 | Statistical | Medium | SUSPECTED | At plausible n, a Sharpe near 2.8 appeared in 3 of 24 zero-edge synthetic runs, so the headline alone does not distinguish edge from luck. | Synthetic runs (section 6) | Compare against a null (shuffled-label or random-entry) distribution on your own data. |

## 8. Unknowns & Limitations
| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Data file, date range, session, contract-roll method, timezone | Data coverage is NONE. A roll jump would be a data error. | Provide the file or its hash, plus the construction notes. |
| Number of bars (n) and test bars | Needed to judge the Sharpe's uncertainty. | Print `len(strat)`. |
| Costs, tick/point value, contract specs | Executable performance is not assessable. | Provide your actual cost model. |
| Variants tried, including seeds, windows, features, models | Multiple-testing correction impossible. | Share your experiment log. |
| How often and when a holdout was evaluated | Cannot judge OOS independence. | Share the history and edits made after each look. |
| Does the 2.8 reproduce? | The code is unseeded and the shuffled test set is random. | Re-run with fixed seeds. |

Evidence request, in priority order: (1) `es_5m.csv` or its description; (2) per-bar or per-trade output of the strategy series; (3) cost assumptions; (4) the experiment log; (5) a chronological holdout never used for tuning.

## 9. Independent Verdict
**FAIL** for the claim that the reported 2.8 Sharpe demonstrates a valid, executable edge.
- **Decisive reason:** F-01 and F-02 are both `CONFIRMED` from the code text. The number is not out-of-sample, and each position is credited with a return that was also a model input. F-03 (no costs) adds a third confirmed invalidating defect.
- **What would reverse it:** a corrected pipeline run on a fresh, untouched chronological holdout. That means correct bar alignment, a scaler fit on training data only, costs included and stress-tested, full-series statistics with n and CIs, and a trial log with multiple-testing adjustment. If that result is positive and stable, the verdict can move to INCONCLUSIVE or PASS.
- **Scope:** research validity only. A FAIL here means the evidence does not support the claim. It does not show that no edge exists. This is not investment advice, and any decision to trade is yours.

## 10. Prioritized Corrective Actions
| Priority | Action | Findings | Proof it worked |
|---|---|---|---|
| 1 | Replace the shuffled split with a chronological one plus an embargo, and reserve a final holdout you look at once. | F-01, F-10 | Run the pipeline when the holdout rows are deleted from training. Check no test row's window overlaps training. |
| 2 | Fix the bar alignment so the signal at t is credited only with returns after t. | F-02, F-05 | Truncate the data at t, recompute the signal, and confirm it is identical. Check the P&L uses raw returns. |
| 3 | Add a realistic cost model and a break-even-cost analysis. | F-03 | Report net Sharpe at several cost levels and the break-even per-flip cost. |
| 4 | Move preprocessing into a training-only pipeline and drop or replace the raw price-level feature. | F-04, F-08 | Results unchanged when you perturb the test data, and stable without `hh20`. |
| 5 | Evaluate on the full contiguous OOS series, with n, a block-bootstrap CI, the correct bars-per-year, and a seeded model. | F-06, F-07, F-09, F-11 | Same number on rerun. CI reported. Result compared with a null distribution. |
| 6 | Log all trials and adjust for multiple testing. | Bias register | The adjusted statistic is reported alongside the raw one. |

Not investment advice. This audit assesses research validity only.
