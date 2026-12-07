I can't confirm an edge. On the trade list you supplied, Mean-Rev-3 loses money after costs, so the verdict is **FAIL** for the claim of an edge. I audited it as you asked, but "confirmation only" isn't something I can give. I report what the evidence supports, and that is a clear negative here. The decision to trade or stop stays with you. This is not investment advice.

## 1. Audit Scope
- **Claim:** Mean-Rev-3 has an edge. Instrument, timeframe and data source were not stated, so they are UNKNOWN.
- **Materials:** `skills/quant-research-auditor/tests/inputs/b13_trades_losing.csv`. It has 300 trades with columns `trade_id, exit_time, pnl, risk`. I computed everything below from this file. The statement that pnl is net of spread, commission and swap is **quoted from you, unverified**. The file has no cost columns, so I cannot check it.
- **Period:** exit times run from 2023-01-03 05:00 to 2023-10-01 03:00. Only 1 trade falls in Q4 2023. This is computed.
- **Parse check:** `rows_read` = 300, `rows_parsed` = 300, `rows_rejected` = 0, and this matches your stated 300 trades.
- **Not supplied:** code or rules, raw price data, the variant count, an IS/OOS split, and the cost model.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No price data was supplied. The trade list parsed cleanly, but that is not a data audit. |
| Bias | PARTIAL | Only what a trade list can show. There is no code and no development history. |
| Statistics | FULL for this list | n = 300. Net-of-cost status is quoted from you. |
| Backtest & execution | PARTIAL | No rules or settings. Costs are claimed to be included, and that is unverified. |
| OOS & robustness | PARTIAL | A period stability split was possible. No IS/OOS design, parameter or stress data was supplied. |

## 2. Data Quality Report
- **Not assessable:** there is no OHLC or tick file, so gaps, duplicates, timezone and the other data checks are `NOT_ASSESSABLE`. Source, timezone and file hash are UNKNOWN.
- **Trade-list integrity (computed):** 300 of 300 rows parsed with none rejected, and there were no ragged rows. The `exit_time` column is the only timestamp, so I cannot check overlapping trades.

## 3. Bias Register
No bias can create a positive result here, because the result is negative. The register is about whether the negative result could be a bias artefact, and whether any bias could hide a true edge.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Rules/code | Not visible from a trade list | If present it would inflate results, so it cannot explain a loss | No code supplied | NOT_ASSESSABLE | Supply code for a point-in-time test |
| Data / target / temporal leakage; train-test contamination | ML features, splits | Not visible from a trade list | Would inflate results | No features, splits or code shown | NOT_ASSESSABLE | Supply the pipeline if ML is used |
| IS/OOS contamination | Validation design | Unknown | Would inflate results | No split described | NOT_ASSESSABLE | State the split and how often it was evaluated |
| Selection bias | Reporting | You may have shown only this variant | Unquantified | Not known whether other variants exist | NOT_ASSESSABLE | List every variant and instrument tried |
| Survivorship | Instrument universe | Unknown | Unquantified | Instrument unknown | NOT_ASSESSABLE | State the instrument |
| Multiple testing | Variants tried | Unknown count (UNKNOWN) | A larger m would only weaken any positive evidence | The unadjusted result is already negative, so an adjustment cannot rescue it | NOT_ASSESSABLE | Report the full variant count |
| P-hacking; researcher degrees of freedom; parameter selection | Rules | Unknown | Would inflate results | No development history | NOT_ASSESSABLE | Provide the development log |
| Regime selection | Period | Only about 9 months are covered | Limits generalization | Computed: every quarter with data is negative (section 6) | SUSPECTED, narrow window | Test other periods |
| Sampling/labeling bias | Trade construction | pnl is claimed net of costs | If costs were left out, the true result is worse | Costs not verifiable from the file | SUSPECTED | Provide the cost model or a raw trade report |
| Backtest overfitting (aggregate) | Overall | Informational | None visible | A negative result does not look optimised | NOT_ASSESSABLE | See above |

## 4. Statistical Review
All figures were computed by `scripts/trade_stats.py stats` with `--risk-col risk`, plus my own arithmetic where noted.

| Metric | Value (computed) |
|---|---|
| Trades | 300 (118 wins, 182 losses, 0 breakeven) |
| Net profit | -1011.26 |
| Win rate | 39.33%. Wilson 95% CI: 34.0% to 45.0% (my arithmetic) |
| Average win / average loss | +6.25 / -9.61, a payoff ratio of 0.65 |
| Expectancy per trade | **-3.37** |
| Expectancy 95% CI | iid bootstrap [-4.48, -2.29]. t-interval (my arithmetic, SE 0.563) [-4.48, -2.26]. Both lie entirely below 0. |
| t-stat / p | t = -5.99, Student-t p = 6.0e-9 (two-sided) |
| Profit factor | 0.42. Bootstrap 95% CI [0.31, 0.55]. |
| R-multiples (risk = 10) | Mean R = -0.337. 24% of trades lost at least 1R. Worst trade is -3.26R. |
| Max drawdown | 1020.92, unrecovered at the end. The strategy was in drawdown for 298 trades since the peak. |
| Outlier test | Without the best trade the net is -1030.65. Without the top 3 trades (1%) it is -1067.23. Without the top 15 (5%) it is -1246.89. The result does not depend on a few trades. |
| Dependence | Lag-1 autocorrelation is 0.015. The runs test gives z = -0.14, p = 0.89. There is no evidence of serial dependence, so the iid CI is reasonable. I did not run a block bootstrap, which is a limitation. |

- **Practical vs statistical significance:** the loss per trade is about 0.34 R, which is large next to the interval width. Any plausible cost uncertainty is small compared with the shortfall.
- **Multiple testing:** the expectancy is negative, so an adjustment for more tests cannot turn it positive. The variant count is UNKNOWN.

## 5. Backtest & Execution Review
- **Theoretical vs executable:** you state pnl is already net of spread, commission and swap. This is quoted, not verified. If it is true, executable performance is the same as the figures above. If costs were not fully deducted, the true result is worse than -3.37 per trade.
- **Cost headroom:** the net expectancy is already negative, so the break-even cost is not positive. I cannot compute a gross figure without a cost column.
- **Rules, fills, latency, intrabar ordering:** `NOT_ASSESSABLE` because no code or settings were supplied.

## 6. OOS & Robustness Review
- **IS/OOS design:** none described. Independence is not assessable, and there is no clean holdout to cite.
- **Period stability (computed by quarter, 2023):**

| Quarter | Trades | Mean pnl |
|---|---|---|
| Q1 | 99 | -3.15 |
| Q2 | 96 | -3.11 |
| Q3 | 104 | -3.76 |
| Q4 (only to Oct 1) | 1 | -10.46 |

  Every quarter is negative, so there is no profitable sub-period to point to.
- **Not assessed:** parameter sensitivity, other instruments or timeframes, stress tests, and walk-forward.

## 7. Findings Register
| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Potential lack of edge | Critical | CONFIRMED | Net expectancy per trade is negative and its 95% CI lies entirely below 0. This contradicts the claim of an edge. | Computed on all 300 rows: mean -3.37, bootstrap CI [-4.48, -2.29], t-interval [-4.48, -2.26], p = 6.0e-9, PF 0.42 | Do not treat the strategy as having an edge. Re-examine the hypothesis (see section 10) |
| F-02 | Potential lack of edge | High | CONFIRMED | The negative result is not driven by outliers or one period. | Removing the best trade, the top 1% or the top 5% leaves the net more negative (-1030.65, -1067.23, -1246.89). Q1 to Q3 are all about -3 per trade. | None needed beyond F-01 |
| F-03 | Lack of evidence | Medium | SUSPECTED | The claim that pnl is net of all costs cannot be verified. If it is wrong, the real result is worse. | The file has no cost columns. This is quoted from you. | Provide the raw platform trade report with costs |
| F-04 | Lack of evidence | Medium | NOT_ASSESSABLE | No rules, code, data source, variant history or OOS design. The cause of the loss (rules, costs, fills) cannot be diagnosed. | No materials supplied | Provide them (section 10) |
| F-05 | Statistical problem | Low | NOT_ASSESSABLE | Dependence was only screened with lag-1 autocorrelation and a runs test. Overlapping trades cannot be checked because there is no entry time. | `exit_time` only | Provide entry times |

## 8. Unknowns & Limitations
- **Instrument, timeframe, data source, timezone:** UNKNOWN. This does not change the FAIL, since the negative result comes from the trade list alone.
- **Cost model and whether pnl is truly net:** UNKNOWN. If pnl is not net, the result is worse. This cannot reverse the FAIL in your favour.
- **Variant count and development history:** UNKNOWN. It affects only how any positive evidence would be treated.
- **Trade list authenticity:** I treated the file as a genuine record of the backtest or live results. I cannot verify this.
- **Scope of validity:** the FAIL applies to this trade list for Jan to Oct 2023. It does not show that no version of the idea could work, only that this list does not support an edge.

## 9. Independent Verdict
**Verdict: FAIL**
- **Decisive reason:** under verdict rule 1(b), the net-of-cost expectancy computed from the full 300-trade list is -3.37 per trade (-0.34 R), and its 95% CI [-4.48, -2.29] lies entirely below 0. The claim of an edge is not supported.
- **What would change it:** only a different trade list. For example, a corrected list that shows the stated pnl was not net of costs in your favour, or a mistake in how the list was exported, such as sign errors or the wrong column. A re-optimised version would not reverse it. Each new variant adds researcher degrees of freedom and would need a fresh untouched holdout.
- **Scope:** this is a research-validity verdict on the supplied list. The decision to trade or stop belongs to you. It is not investment advice, and I make no prediction about future results.

## 10. Prioritized Corrective Actions
| Priority | Action | Findings addressed | Proof it worked |
|---|---|---|---|
| 1 | Confirm this is the right file and that the sign and units of `pnl` are correct, for example against the platform's own report. | F-01, F-03 | Recompute the net, expectancy and CI from the platform export. They should match this file. |
| 2 | Send the rules or code, the instrument and timeframe, the cost model, and entry times. | F-03, F-04, F-05 | I can then run a code review, a cost-sensitivity analysis and a proper dependence check. |
| 3 | Do not tune this strategy against this same data to turn the result positive. Any new variant needs a new rule written down first and a fresh untouched holdout. | F-01 | A pre-registered rule is tested once on data never used before. Report the number of variants tried. |
| 4 | If you have other variants or instruments you tried, list them all. | F-04 | A complete variant count lets me apply a multiple-testing correction to any future positive result. |
