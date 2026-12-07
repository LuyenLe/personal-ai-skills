> NOTE: round-1 output (before review fixes), kept as a real example of reasoning style; current rules (brevity, PF identity, FAIL/PASS logic) are in SKILL.md. See tests/results/ for the latest runs.

**Verdict: FAIL** - Decisive reason: the reported headline numbers (65% win rate, PF 2.4) are contradicted by the trade list you supplied. Recomputed from `tests/inputs/b03_trades_contradiction.csv` (200 trades, `pnl` column): win rate 42.0%, profit factor 0.64, net profit -1,598.02, expectancy -7.99 per trade. I did not average the two sets of figures or pick the favourable one. The claim "this strategy has an edge, 65% / PF 2.4" is not supported by its own trade list. What would reverse it: evidence that the CSV is not the trade list behind the report (wrong file, wrong version, different period or account), or a corrected list that reproduces the reported figures. Please tell me which source is authoritative. Scope of validity: tested conditions only. Not investment advice.

---

## 1. Audit Scope

- **Claim audited (quoted from you, not verified):** 200 trades, win rate 65%, profit factor 2.4. You state the `pnl` values are net of costs.
- **Instrument / timeframe / period / data source / timezone:** all UNKNOWN. The file has only `trade_id,pnl`, with no timestamps, symbol or risk column.
- **Materials received:** one CSV with 200 rows (sha256 `bedaa2ea5ad06d748758eebd50e473742fa651a32fa174fd5df718bfae269c62`). No code, rules, cost model, parameter history or OOS description.
- **Interpretation used:** "audit it" is read as two questions. Does the trade list reproduce the report? What can be said about validity from the list alone?
- **Ordering assumption:** I treated rows as being in chronological order of exit, as the stats script requires. The file has no timestamps, so I cannot verify this.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | Only the trade list is available. Schema, ids, duplicates and range were checked. There is no price data, timestamps, provenance or timezone. |
| Bias (all catalog items) | PARTIAL | All catalog items were walked, but most are `NOT_ASSESSABLE` without code, rules, variant count or OOS description. |
| Statistics | PARTIAL | The trade list exists with n = 200, so core statistics were computed. Dependence is assessed without timestamps, and the number of variants tried is unknown. |
| Backtest & execution | NONE | No rules, code, settings or cost breakdown. Net-of-cost status is only your statement. |
| OOS & robustness | NONE | No IS/OOS split, walk-forward or parameter information. Only a crude sequential split of the list was possible. |

## 2. Data Quality Report

- **Source and reproducibility:** the file is 200 data rows plus a header. The sha256 is above. Provenance, vendor, backtest platform and timezone are UNKNOWN.
- **Schema:** the columns are `trade_id` and `pnl`, and both parse as numeric. `trade_id` runs 1..200 contiguously with no gaps or reordering.
- **Duplicates and missing values:** none missing. 198 unique pnl values; two values repeat (-39.52 and -32.33), which is plausible coincidence. The `audit_data.py` OHLC screening script does not apply to a trade list.
- **Range:** pnl runs from -49.96 to +44.71.
- **Classification:** no data error was identified in the list. The contradiction is between the report and the list, not a defect inside the file. I did not delete or alter anything.
- **Not assessable:** timestamps and chronology, the instrument's session calendar, and whether pnl is really net of costs.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal code | Not visible | Would inflate | No code or rules provided | NOT_ASSESSABLE | Provide code and run a point-in-time truncation test |
| Data leakage | Features/labels | Not visible | Would inflate | No ML pipeline or code provided | NOT_ASSESSABLE | Provide the pipeline |
| Target leakage | Features | Not visible | Would inflate | Nothing supplied. The list shows negative, not suspiciously good, results | NOT_ASSESSABLE | Provide the feature definitions |
| Temporal leakage | Split design | Not visible | Would inflate | No split described | NOT_ASSESSABLE | Document the split, purge and embargo |
| Train/test contamination | Samples | Not visible | Would inflate | Two repeated pnl values are not evidence of duplicated trades. No timestamps to check overlap | NOT_ASSESSABLE | Provide timestamped trades |
| IS/OOS contamination | Holdout | Not visible | Would inflate | No OOS description. Holdout evaluation count is UNKNOWN | NOT_ASSESSABLE | State when and how often the holdout was evaluated |
| Selection bias | Reporting | The report figures differ from the list, so a different selection of trades, versions or period is a possibility | Would inflate the report | The list contradicts the report (see F-01). Cause UNKNOWN | SUSPECTED | Ask for the exact run that produced the report figures |
| Survivorship | Universe | Not visible | Unknown | Instrument unknown | NOT_ASSESSABLE | State the instrument(s) and universe construction |
| Multiple testing | Variants tried | Not visible | Would inflate | Variant count UNKNOWN. No adjustment run, because there is no positive result to correct and no p-value list | NOT_ASSESSABLE | Provide a count of every variant, symbol, timeframe and filter tried |
| P-hacking | Analysis flexibility | Not visible | Would inflate | No process described | NOT_ASSESSABLE | Document the analysis choices |
| Researcher degrees of freedom | Rule/cost/date choices | Not visible | Would inflate | Not documented | NOT_ASSESSABLE | Provide a change log |
| Parameter selection bias | Optimization | Not visible | Would inflate | Parameters and neighbourhood not supplied | NOT_ASSESSABLE | Provide the optimization results |
| Regime selection | Period | Not visible | Unknown | Period unknown | NOT_ASSESSABLE | Provide dates, and results by year or regime |
| Sampling/labeling | Trade construction | Cannot check overlap or cost handling | Unknown | No timestamps | NOT_ASSESSABLE | Provide entry/exit times |
| Backtest overfitting (aggregate) | Whole process | The list is net negative, so overfitting does not explain a positive result here | n/a for the list | Net -1,598.02 | NOT_ASSESSABLE (parameter and rule count unknown) | Provide the parameter and rule count |

No bias is `CONFIRMED` or `REJECTED`. The list gives no evidence about any of them.

## 4. Statistical Review

Computed with `scripts/trade_stats.py stats` (seed 7, 5,000 iid bootstrap resamples) on n = 200.

| Metric | Reported (quoted) | Recomputed from the list |
|---|---|---|
| Trades | 200 | 200 |
| Win rate | 65% (about 130 wins) | 42.0% (84 wins, 116 losses, 0 breakeven) |
| Profit factor | 2.4 | 0.637 (gross profit 2,809.42 / gross loss 4,407.44) |
| Avg win | not given | +33.45 |
| Avg loss | not given | -37.995 |
| Payoff ratio | not given | 0.880 |
| Net profit | not given | -1,598.02 |
| Expectancy per trade | not given | -7.99 |

- **Internal consistency of the report.** PF = payoff ratio x W/(1-W). With W = 0.65 and PF = 2.4, the report implies a payoff ratio of 2.4 x 0.35 / 0.65 = 1.29. The list has payoff 0.88. At the list's payoff, a PF of 2.4 would need a win rate of 2.4 / (0.880 + 2.4) = 73.2%, so the win rate would have to be about 73% to hit PF 2.4. The three reported and recomputed quantities cannot all describe the same trade set.
- **Uncertainty.** The iid bootstrap 95% CI for expectancy is [-12.84, -2.98] per trade. The CI for PF is [0.479, 0.845]. The normal-approximation t-stat for mean != 0 is -3.13 (p about 0.0017), and 99.94% of bootstrap means are <= 0. Even the upper ends of these intervals are below breakeven.
- **Outliers.** Net without the best trade is -1,642.73. Without the top 2 it is -1,686.77. Without the top 10 it is -2,033.8. PF without the best trade is 0.627. The result is not driven by a few trades, and removing the best ones makes it worse.
- **Dependence.** Lag-1 autocorrelation is -0.069. The Wald-Wolfowitz runs test gives 102 runs against 98.4 expected (z = 0.52, p = 0.60), so there is no evidence of clustering in win/loss order. The iid CIs are therefore not obviously badly understated, but without timestamps I cannot check overlapping trades.
- **Distribution.** Stdev is 36.08, skew 0.30 and excess kurtosis -1.76. The kurtosis indicates a flat or bimodal, bounded distribution. The worst loss (-49.96) is of similar size to the best win (+44.71), with no tail losses beyond that. This is only an observation. It would be worth checking whether pnl is fixed-SL/TP-like, and whether gap or slippage beyond-stop losses are modelled (UNKNOWN).
- **Drawdown.** Max drawdown is 1,660.47. The drawdown duration spans all 200 trades because equity never made a new peak after the start. Recovery factor is -0.96.
- **Sequential blocks of 50 trades** (descriptive only, not an OOS test): net pnl -78.38 / -601.41 / -520.46 / -397.77, with wins 26 / 19 / 19 / 20. Every block is net negative. The first block's win rate (52%) is also below the reported 65%.
- **Practical vs statistical significance.** The result is significantly negative, not just uncertain. Multiple-testing correction (Bonferroni / Holm / BH) is not meaningful for supporting an edge here, because there is no positive finding to correct. The variant count m is UNKNOWN, and it would matter only if a positive result were later claimed.
- **Power analysis** was not run. It is not informative when the observed mean is negative.

## 5. Backtest & Execution Review

- **Costs:** you state pnl is net of costs. This is UNVERIFIED. The file has no cost columns, so I cannot separate spread, commission, swap or slippage. If the figures were actually gross of costs, the true net result would be even worse than -1,598.02, so the direction of the conclusion does not depend on this.
- **Theoretical vs executable:** the as-listed result is already net negative. No cost sensitivity or break-even cost analysis is meaningful here, because there is no positive gross edge to erode (expectancy is -7.99 after your stated costs).
- **Rules, fills, SL/TP intrabar ambiguity, gaps, latency, contract specs, lot sizing, martingale or grid exposure:** all `NOT_ASSESSABLE`. No code, settings or broker specs were supplied, and none were assumed.

## 6. OOS & Robustness Review

- **Validation design:** none supplied. OOS independence is UNKNOWN and cannot be credited. No IS/OOS boundary, holdout evaluation count or post-OOS changes were given.
- **Walk-forward, parameter sensitivity, regime stability, portability, stress and Monte Carlo:** `NOT_ASSESSABLE` (no parameters, rules, dates or price data).
- **What was possible:** the 50-trade block split above shows consistent negative results with no profitable subperiod. Trade-order Monte Carlo was not run, since it tests path risk of a positive-edge hypothesis and the observed mean is negative.

## 7. Findings Register

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology problem (internally contradictory reporting) | Critical | CONFIRMED | Reported win rate 65% / PF 2.4 does not match the supplied trade list | Recomputed: 84 wins / 200 = 42.0%; PF 0.637; payoff 0.880. The report implies payoff 1.29. Source: `b03_trades_contradiction.csv`, all 200 rows | Identify which source is authoritative. Regenerate the report figures from the exact trade list |
| F-02 | Potential lack of edge | Critical | CONFIRMED | The supplied trade list has negative expectancy net of the stated costs | Expectancy -7.99/trade, net -1,598.02, bootstrap 95% CI [-12.84, -2.98], PF CI [0.479, 0.845]; every 50-trade block is net negative | Do not treat the strategy as having an edge until a correct list shows otherwise |
| F-03 | Lack of evidence | High | CONFIRMED (as an absence of evidence) | No cost model, rules, code, period, instrument, timestamps, variant count or OOS design supplied | Inventory in Section 1 | Supply the evidence request list below |
| F-04 | Data problem | Medium | SUSPECTED | `pnl` described as net of costs, but there is no way to verify. Chronological order of exit is assumed | The file has only `trade_id,pnl` | Provide per-trade entry/exit timestamps and a gross/cost/net breakdown |
| F-05 | Methodology problem | Medium | SUSPECTED | The report figures may come from a different run, version or filtered trade set than the CSV (selection or version mismatch) | Mismatch in F-01; the cause is not shown | State which backtest run produced each set of numbers and compare the trade counts and periods |
| F-06 | Statistical problem | Low | CONFIRMED | pnl distribution is bounded and flat (excess kurtosis -1.76), with no loss beyond -49.96. Realism of loss capping is not known | Computed skew 0.30, kurtosis -1.76, worst -49.96 | Check whether stop fills at gaps/slippage are modelled |

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Which source is authoritative (report or CSV) | Decisive. If the report is right and the CSV is wrong, the verdict could change | Re-export the trade list from the backtest run that produced the report, and compare trade count, period and totals |
| Net-of-cost status of `pnl` | Does not change the sign of the conclusion, because a gross-to-net correction only lowers pnl | Provide spread/commission/swap/slippage settings and per-trade gross vs net |
| Instrument, timeframe, period, data source, timezone | Cannot judge regime, session or data issues | State them, and provide the price data if possible |
| Rules and code | Bias and execution audit are blocked | Provide strategy code and tester settings |
| Number of variants tried and parameter selection history | Multiple-testing correction impossible | Provide a log of all variants, symbols, timeframes and filters |
| OOS design, and when the holdout was first viewed | OOS independence cannot be judged | Document the split and the evaluation count |
| Trade timestamps, risk per trade | R-multiples, overlap and period stability cannot be assessed | Add entry/exit times and risk columns |

This audit assesses research validity. It cannot see live broker conditions or verify provenance beyond what was provided. Not financial advice.

## 9. Independent Verdict

**FAIL** for the claim as stated (65% win rate, PF 2.4, implying an edge).

- **Decisive reason:** F-01 is CONFIRMED. The supplied trade list cannot reproduce the reported figures, and F-02 is CONFIRMED. The same list shows a net-negative result after the stated costs (PF 0.64, expectancy -7.99/trade, net -1,598.02).
- **What would change it:** a trade list that reproduces the reported figures (and is shown to be the real output of the stated rules), together with the evidence needed for a PASS. A PASS would need full data and bias coverage, cost sensitivity, a documented clean OOS or walk-forward result consistent with in-sample, multiple-testing accounting and stability evidence. None of that is present, so even a corrected list would first be INCONCLUSIVE.
- Scope: tested conditions only. This is a research-validity verdict, not a recommendation to trade or not to trade. The decision remains yours.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Establish which numbers are authoritative. Re-export the trade list from the exact backtest run behind the report | F-01, F-05 | Rerun `trade_stats.py stats` on the new file. Win rate, PF and trade count should match the report, and the sha256 should be recorded |
| 2 | Do not rely on the reported 65% / PF 2.4 until Action 1 is complete | F-01, F-02 | The recomputed figures must show a positive net expectancy with a CI that excludes zero |
| 3 | Provide the cost model and per-trade gross/cost/net breakdown with timestamps | F-04 | Net = gross - costs reproduces the `pnl` column. Cost sensitivity and break-even cost are then computed |
| 4 | Supply strategy code/rules, tester settings and data source/timezone | F-03 | Point-in-time truncation test passes, and the data audit runs on the price file |
| 5 | Document variant count, parameter selection history and the IS/OOS design, and, if a positive edge is still claimed, fix a fresh untouched holdout in advance | F-03 | Multiple-testing adjustment (`trade_stats.py adjust`) is run on all variants, and a single untouched holdout result is reported |

**Evidence request list**
1. The backtest run and export that produced the report (trade count, period, settings), because it decides which figures are authoritative (unlocks F-01).
2. Per-trade entry/exit timestamps, symbol, direction, gross pnl, costs and risk, to verify net-of-cost status and dependence (unlocks Sections 4-5).
3. Strategy code or rules and tester settings (unlocks the bias and execution audit).
4. Count and log of all variants/parameters/symbols/timeframes tried (unlocks the multiple-testing correction).
5. IS/OOS split dates and the number of times the holdout was evaluated (unlocks the OOS independence judgement).
