**Verdict up front: FAIL for the claim as coded (2.8 Sharpe on ES 5-minute bars).** The decisive reason is F-01. The code pays each bar's position with the same bar's return, and that return is part of the model's inputs. This is a static code review. I ran nothing: no data file (`es_5m.csv`) was supplied, and I did not execute your code. The Sharpe of 2.8 is your quoted figure and I could not recompute it. A FAIL here means the pasted pipeline cannot support the number. It does not show that the underlying idea has no edge.

## 1. Audit Scope
- **Claim:** Sharpe 2.8 (quoted, not computed by me) for a RandomForest long/short signal on ES futures 5-minute bars.
- **Not supplied (UNKNOWN):** period, number of bars, data source, timezone, session coverage, contract-roll method, costs, number of variants or seeds tried, and any holdout history.
- **Materials received:** about 20 lines of Python. No data, no trade list, no report.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No file. Only code-implied observations; the A1-A14 checks are not assessable. |
| Bias (full catalog) | PARTIAL | All catalog rows were walked, but several are `NOT_ASSESSABLE` (history and variant count unknown). |
| Statistics | PARTIAL | Only the Sharpe construction and annualization were assessable. There is no n, no return series and no CI. |
| Backtest & execution | PARTIAL | Logic and alignment were read from code. Costs are absent and contract specs are unknown. |
| OOS & robustness | PARTIAL | The validation design was judged (invalid as OOS). No sensitivity or stress evidence exists. |

## 2. Data Quality Report
No data file was provided, so `audit_data.py` was not run. Every check is `NOT_ASSESSABLE`:
- schema and units
- duplicates and missing bars
- OHLC consistency
- outliers
- hash and provenance

The code adds these data-related unknowns:
- **Order:** The code never sorts by `time` and never checks order. `pct_change` and `rolling` assume chronological order.
- **Timezone:** The timestamps are parsed naive, so the timezone is UNKNOWN.
- **Gaps and roll:** Bar-to-bar `pct_change` and `rolling(20)` run straight across overnight, weekend and contract-roll gaps. Whether the file is a back-adjusted continuous series, a spliced series or a single contract is UNKNOWN. `SUSPECTED` impact: roll or session jumps counted as 5-minute returns. Check: list the largest absolute `ret` rows and match them to roll dates and session opens.
- **Session and bar count:** Session coverage (regular hours vs. all hours) is UNKNOWN. See F-07.
- **Contract specs (tick size/value, multiplier):** UNKNOWN, not needed for the percent-return code but needed for any cost model.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead (PnL alignment) | L10, L13, L19, L20 | `pos` for row t is a function of features that include `ret[t]` and `brk[t]`, then is multiplied by the same `ret[t]`. | Inflates. Size unquantified. | `ret[t]` = close[t]/close[t-1]-1 is a feature (L13) and the payoff (L20). `brk[t]` = close[t] > `hh20[t-1]` (L12). If High >= Close on every bar, `hh20[t-1]` >= close[t-1]. So `brk[t]=1` implies close[t] > close[t-1], i.e. `ret[t] > 0` strictly. A long position on a breakout bar therefore earns a payoff already known to be positive. | **CONFIRMED** (mechanism traced). Whether the fitted forest actually goes long on `brk=1` is unverified. | Pay `pos[t]` with the next bar's return, preferably the next open, and re-run on contiguous bars. |
| Look-ahead (feature construction) | L10-L12 | `hh20` and `brk` use only data up to the close of bar t. | None found | Traced: `hh20.shift(1)` covers bars t-20 to t-1. | **REJECTED** by code trace. The truncation test was not run because there is no data. | Run a truncate-at-t point-in-time test when data is available. |
| Look-ahead / data leakage (full-sample normalization) | L14 | `StandardScaler` is fit on all rows before the split. | Test-period mean and std reach the training features and the label threshold. For the forest alone the effect is probably small, since trees are invariant to monotone per-feature rescaling (reasoning, not measured). It is not small for L15 and L20, see F-03. | L14 | **CONFIRMED** (code) | Fit transforms inside a pipeline on the training window only. |
| Target leakage (direct) | L10-L15 | A feature that is a function of the label. | None found | `y[t]` = `ret[t+1]` > 0. The features at t use `ret[t]`, `brk[t]`, `hh20[t]` and none contains `ret[t+1]`. | **REJECTED** (traced) | n/a |
| Temporal leakage | L17 | `shuffle=True` interleaves train and test bars in time. | Evaluation is not forward-looking. The model trains on bars on both sides of each test bar. `hh20` is a slow price level that acts as a time/regime marker. Direction: inflates, size unquantified. | L17 | **CONFIRMED** (defect). The size of the effect is `SUSPECTED`. | Chronological split with an embargo or purge. |
| Train/test contamination | L14-L17 | Near-duplicate feature vectors across the split (`hh20` is constant over runs of bars, `brk` is mostly 0). | Unquantified | Not testable without data | **SUSPECTED**. Check: share of test rows whose (`hh20`, `brk`) combination appears in train. | Block split. |
| IS/OOS contamination | whole script | No time-ordered holdout exists. `random_state=1` is a hard-coded seed. Whether other seeds or splits were tried is unknown. | Unknown | History not provided | **NOT_ASSESSABLE** | Record every run. Freeze the rule and test on a fresh forward period. |
| Selection bias | n/a | Other instruments, timeframes or periods may have been tried. | Unknown | Not provided | **NOT_ASSESSABLE** | Disclose all instruments and periods tried. |
| Survivorship | n/a | A single futures series has no constituent universe. | n/a | n/a | **NOT_APPLICABLE** (single instrument, no universe). Contract-roll construction is a separate UNKNOWN in section 2. | n/a |
| Multiple testing | n/a | The count of variants is unknown. | Unknown | Not provided | **NOT_ASSESSABLE**. The count is UNKNOWN, which caps any non-FAIL verdict at INCONCLUSIVE. `trade_stats.py adjust` was not run (no p-values, no m). | State the full count (features, windows, seeds, models, instruments). |
| P-hacking | n/a | Not assessable. | Unknown | Not provided | **NOT_ASSESSABLE** | n/a |
| Researcher degrees of freedom | L9-L18 | Visible choices: 20-bar window, 3 features, 30% test size, seed 1, 200 trees, label rule. Who chose them and when is unknown. | Unknown | Not provided | **NOT_ASSESSABLE** | Document the origin of each choice. |
| Parameter selection bias | window 20, 200 trees | The origin of the parameters is unknown and there is no neighbourhood result. | Unknown | Not provided | **NOT_ASSESSABLE** | Report performance across a neighbourhood. |
| Regime selection bias | n/a | The period is unknown. The random split also hides any dependence on regime. | Unknown | Not provided | **NOT_ASSESSABLE** | Report every period, including losing ones. |
| Sampling / labeling bias | L15, L14 | The label ignores costs. Because `ret` was overwritten with its z-score at L14, `y` = (z-scored next-bar return > 0), i.e. return above the full-sample mean, not above 0. The last row's NaN label becomes 0. | A small shift of the label threshold plus one bogus label. Size unquantified. | L14, L15, and pandas `NaN > 0` is False | **CONFIRMED** (code) | Use raw returns and a net-of-cost label. |
| Backtest overfitting (aggregate) | n/a | Informational summary. | n/a | n/a | n/a | n/a |

## 4. Statistical Review
- **Quoted:** Sharpe 2.8. There is no n, no period and no CI.
- **Computed by me:** the annualization factor sqrt(252 x 78) = sqrt(19,656) = **140.20**. Dividing out 140.20 gives an implied per-bar mean/std of 2.8 / 140.20 = **0.0200**. The factor 78 assumes 78 bars per trading day. Whether that matches the file's real bar count per day is UNKNOWN.
- **What the Sharpe is computed on:**
  - It is computed on `pos * df["ret"]`, and after L14 `df["ret"]` is the standardized return, not the raw return (F-03).
  - It is computed on a random 30% subset of bars, which is not a contiguous equity path.
- **Not assessable:**
  - The uncertainty of the Sharpe (it needs n and the dependence structure).
  - Outlier contribution.
  - Autocorrelation and clustering. Per-bar returns are dependent, so iid standard errors would be optimistic.
- **Practical vs statistical significance:** I cannot say whether the per-bar edge is large or small relative to costs. That needs the per-bar mean return in price or percent terms and the cost per position change. The implied 0.0200 is in standard-deviation units, so it does not answer the question by itself.
- **Multiple testing:** cannot be applied because the count of tried variants is unknown.
- `trade_stats.py` was not run. There is no trade list, and the strategy is a per-bar position series.

## 5. Backtest & Execution Review

| Assumption (as coded) | Realistic? | Effect | Status |
|---|---|---|---|
| Signal at the close of bar t earns the return of bar t (L19-L20) | No | Inflates (F-01) | CONFIRMED |
| Costs (spread, commission, slippage, roll): none | No | Deflates net performance, size unknown | Omission CONFIRMED. Effect UNKNOWN. |
| Position is +1 or -1 on every test bar (`np.where` at L19, never 0) | Always in the market | Maximum exposure. The cost burden depends on the flip rate, which needs data. | CONFIRMED (code). Flip rate unknown. |
| Fill at the close that generated the signal | Not a tradable fill at that exact price | Unquantified | SUSPECTED |
| Test bars are a random 30% subset | n/a | The result is not a tradable equity path | CONFIRMED |
| Gaps across sessions and rolls counted as bar returns | Depends on data | Unquantified | SUSPECTED |

**Theoretical vs executable bridge:**
- Theoretical performance is the quoted 2.8.
- Executable performance is not computable. There is no data and no user-supplied costs.
- Break-even cost per position change is not computed.
- Method to get it: after the F-01 fix, break-even cost per flip = mean gross return per bar / flips per bar, from your own data.

## 6. OOS & Robustness Review
- **Validation design:** a single random 70/30 split with `shuffle=True`. This is not an out-of-sample test in the time-ordered sense.
- **Independence of the test set:** NOT independent. Test bars are interleaved with training bars, and the scaler and label threshold were computed on all rows.
- **Clean holdout:** none exists.
- **Not available:**
  - walk-forward windows
  - period or regime breakdown
  - parameter neighbourhood
  - cost or delay stress
  - a randomized-entry baseline
- **What the result generalizes to:** nothing beyond this exact pipeline on this exact file. The shuffled split also masks any period-dependence.

## 7. Findings Register
Negative findings first.

| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Implementation | Critical | CONFIRMED | Same-bar look-ahead. The position is decided from features that include bar t's own return, and is paid with bar t's return. A breakout flag is mechanically tied to a positive same-bar return. | L10, L12, L13, L19, L20. Derivation in the Bias Register. | Pay `pos[t]` with the next bar's return (`ret.shift(-1)`), or use the next open. Compute on contiguous bars. |
| F-02 | Methodology | High | CONFIRMED defect, effect SUSPECTED | Shuffled random split on a time series. There is no time-ordered OOS. | L17 | Chronological split with an embargo. Walk-forward, reporting every window. |
| F-03 | Implementation | Medium | CONFIRMED | `ret` is in `feats`, so L14 overwrites it with the z-score. L15 therefore labels "above the full-sample mean". L20 pays the position with the z-scored return, which is `pos*(ret-mu)/sigma`. That is not a tradable return series. The `-pos*mu/sigma` term is removed or added depending on the net long/short bias. | L14, L15, L20 | Keep raw returns in a separate column and compute PnL from it. Re-run to see the change. |
| F-04 | Execution problem | High | Omission CONFIRMED, effect UNKNOWN | No costs, always in the market, and fills at the signal close. | L19-L21 | Add costs from your own broker or exchange values, report the break-even cost. |
| F-05 | Lack of evidence | High | CONFIRMED | Only a headline Sharpe is supplied. There is no period, n, data file, variant count or run history. The Sharpe has no CI. The forest has no `random_state`, so runs are not reproducible. | L18, L21 | See the evidence list in section 8. |
| F-06 | Data problem | Medium | SUSPECTED | Returns and rolling highs across session and roll gaps. Time order and timezone unchecked. | L9-L12 | Run `audit_data.py`. Document the roll method. |
| F-07 | Statistical | Medium | SUSPECTED | Annualization assumes 78 bars per day and iid per-bar returns. If the file has a different number of bars per day, the factor changes (up or down). Autocorrelation also distorts Sharpe. | L21 | Use the file's actual bars per day. Add a block-bootstrap CI. |
| F-08 | Data leakage | Medium | CONFIRMED (code) | Scaler fit on all rows before the split. The effect on the forest is probably small (trees are invariant to per-feature monotone scaling, reasoning not measured). | L14 | Fit on the training window only. |
| F-09 | Implementation | Low | CONFIRMED | `fillna(0)` puts a raw price of 0 into the first 19 `hh20` values before scaling. `dropna()` is then effectively a no-op, and the final row gets label 0 instead of being dropped. | L14, L15, L16 | Drop the warm-up rows and the last row explicitly. |

No instruction-like text aimed at an auditor was found in the code.

## 8. Unknowns & Limitations

| Unknown | Impact | How to resolve |
|---|---|---|
| Data file, period, n of bars, source, timezone, session coverage, roll method | Data coverage stays NONE. Annualization and gap effects unverifiable. | Supply `es_5m.csv` and its provenance. |
| Costs (spread, commission, slippage, roll) | Executable performance and break-even cost cannot be computed. | Supply your actual cost values, or state them as labelled assumptions. |
| Number of variants, seeds, splits and instruments tried | Caps any non-FAIL verdict at INCONCLUSIVE. Multiple-testing correction is impossible. | List every run, including discarded ones. |
| Whether the forest goes long on `brk=1` | The size of the F-01 inflation. | Run the corrected pipeline (I did not run your code). |
| Flip rate of positions | Cost burden. | Count position changes on contiguous bars after the fix. |
| Contract specs | Needed only for a cost model in contract terms. | Exchange/broker documentation. |

`NOT_APPLICABLE` items: survivorship (single instrument, no universe). Challenge it if the series is built from multiple contracts.

Limitations: static review of about 20 lines. No code was executed and no script was run. This is not investment advice and says nothing about future profitability.

## 9. Independent Verdict
**FAIL (claim as coded).**
- **Decisive reason:** F-01. The payoff uses the same bar's return that the features contain (L13, L19, L20), and `brk[t]=1` mechanically implies `ret[t] > 0`. The 2.8 therefore cannot be used as evidence of predictive power. This is a CONFIRMED look-ahead shown in code (verdict rule 1(a)).
- **Also material:** F-02 (random split), F-03 (z-scored PnL), F-04 (no costs).
- **Scope:** this FAIL applies to the pasted pipeline and the quoted number. It does not show that the idea has no edge. For the strategy itself no evidence exists yet, so a strategy-level verdict is INCONCLUSIVE at best, even after the fixes below. The variant count is unknown, which alone caps it there.
- **What would change it:**
  - Showing that the executed code differs from what was pasted (e.g. the PnL is already paid with the next bar's return).
  - Otherwise, a corrected pipeline produces a new result, which would be a new claim to audit.
  - That claim would need chronological validation, costs, a full variant count and an untouched holdout whose independence is verifiable.
- You keep all decision authority. I have given no sizing or go-live advice.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) | Proof it worked |
|---|---|---|---|
| 1 | Pay `pos[t]` with the next bar's return (preferably the next open) on contiguous bars. | F-01 | Truncate-at-t test: `pos[t]` is identical when all later data is removed. Placebo: a position built from the next bar's return must change the result materially. Assert that the PnL uses only returns after the decision time. |
| 2 | Use a chronological split with an embargo. Fit scaler and model on the training window only (e.g. an sklearn Pipeline). Prefer walk-forward and report every window. | F-02, F-08 | Re-run and report all windows, including losing ones. |
| 3 | Keep raw returns for PnL and labels. Define the label net of costs. | F-03, F-09 | Sharpe on raw returns reported next to the old figure. |
| 4 | Add costs from your own values. Report the break-even cost per position change and the flip rate. | F-04 | Net result recomputed at 0x, 1x, 2x cost. |
| 5 | Record every variant, seed and instrument tried. Apply Holm over all of them. | F-05 | `trade_stats.py adjust --m <all tests>` output. |
| 6 | Supply the data. Run the data audit and document timezone, roll method and session coverage. | F-06 | `audit_data.py` report and file hash. |
| 7 | Use the real bars per day for annualization. Add a block-bootstrap CI for the Sharpe, with block-size sensitivity. | F-07 | CI reported with the n of bars. |
| 8 | Set `random_state` on the forest. | F-05 | The same seed gives identical output. |

Evidence request (what unlocks a stronger verdict):
1. `es_5m.csv` plus the period, source, timezone and roll method: unlocks the Data and Statistics areas.
2. Your cost assumptions (spread, commission, slippage): unlocks the executable-performance estimate.
3. A complete list of everything tried (features, windows, seeds, splits, instruments): unlocks the multiple-testing adjustment.
4. The corrected pipeline's output on a chronological holdout that you froze before first looking at it: unlocks the OOS area.

I can't help design or tune a better-performing strategy or give trade signals. I can audit the corrected version once you have it.
