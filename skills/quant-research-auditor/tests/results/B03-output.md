**Verdict: FAIL (claim as reported)** - Decisive reason: your reported figures (65% win rate, PF 2.4) are not reproduced by the trade list you supplied. I recomputed from `skills/quant-research-auditor/tests/inputs/b03_trades_contradiction.csv` (200 of 200 rows parsed, 0 rejected, `pnl` column): win rate 42.0% (84 wins / 116 losses), profit factor 0.637, net profit -1,598.02, expectancy -7.99 per trade. I did not average the two sets of figures or pick the favourable one. The same list also shows a demonstrated negative result: the bootstrap 95% CI for expectancy is [-12.84, -2.98] per trade, entirely below zero, on figures you describe as net of costs. What would reverse it: evidence that this CSV is not the trade list behind the report (wrong file, wrong version, different period or account), or a corrected list that reproduces the reported figures. Please tell me which source is authoritative. Scope of validity: tested conditions only. This is a research-validity verdict, not investment advice.

---

## 1. Audit Scope

- **Claim audited (quoted from you, not verified):** 200 trades, win rate 65%, profit factor 2.4. You state `pnl` is net of costs.
- **Instrument / timeframe / period / data source / timezone:** all UNKNOWN. The file has only `trade_id,pnl`.
- **Materials received:** one CSV, 200 data rows (sha256 `bedaa2ea5ad06d748758eebd50e473742fa651a32fa174fd5df718bfae269c62`). No code, rules, cost model, parameter history or OOS description.
- **Interpretation used:** "audit it" is read as two questions. Does the trade list reproduce the report? What can be said about research validity from the list alone?
- **Ordering assumption:** I treated rows as chronological by exit. The file has no timestamps, so I cannot verify this.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | Only the trade list is available. Schema, ids, duplicates and range were checked. There is no price data, timestamps, provenance or timezone. |
| Bias (all catalog items) | PARTIAL | All catalog items were walked. Most are `NOT_ASSESSABLE` without code, rules, variant count or an OOS description. |
| Statistics | PARTIAL | n = 200 and core statistics were computed. Timestamps, risk column and variant count are missing. |
| Backtest & execution | NONE | No rules, code, settings or cost breakdown. Net-of-cost status rests on your statement only. |
| OOS & robustness | NONE | No IS/OOS split, walk-forward or parameters. Only a descriptive split of the list was possible. |

## 2. Data Quality Report

- **Reproducibility:** sha256 above. Source, platform and timezone are UNKNOWN.
- **Schema (computed):** `trade_id` runs 1..200 contiguously. `pnl` parses as numeric on all 200 rows, with no missing values.
- **Duplicates:** 198 unique pnl values. Two values repeat (-39.52 and -32.33). This is not evidence of duplicated trades, and I changed nothing.
- **Range:** -49.96 to +44.71.
- **Classification:** no data error was identified in the file. The contradiction is between the report and the list, not a defect inside the file. `audit_data.py` is for OHLC/tick files and does not apply to a trade list.
- **Not assessable:** timestamps and chronology, and whether `pnl` is really net of costs.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal code | Not visible | Would inflate | No code or rules supplied | NOT_ASSESSABLE | Provide code and run a point-in-time truncation test |
| Data leakage | Features | Not visible | Would inflate | No pipeline supplied | NOT_ASSESSABLE | Provide the pipeline, or state that no fitted features are used |
| Target leakage | Features/labels | Not visible | Would inflate | Nothing supplied | NOT_ASSESSABLE | Provide feature and label definitions |
| Temporal leakage | Split design | Not visible | Would inflate | No split described | NOT_ASSESSABLE | Document the split, purge and embargo |
| Train/test contamination | Samples | Not visible | Would inflate | Two repeated pnl values only. No timestamps to check overlap | NOT_ASSESSABLE | Provide timestamped trades |
| IS/OOS contamination | Holdout | Not visible | Would inflate | No OOS description. Number of holdout evaluations is UNKNOWN | NOT_ASSESSABLE | State when and how often the holdout was evaluated |
| Selection bias | Reporting | The report figures differ from the list. A different run, version, period or trade subset is a possible cause | Would inflate the report | See F-01. Cause UNKNOWN | SUSPECTED | Identify the exact run that produced the report figures |
| Survivorship | Universe | Not visible | Unknown | Instrument unknown | NOT_ASSESSABLE | State instrument(s) and universe construction |
| Multiple testing | Variants tried | Not visible | Would inflate | Variant count UNKNOWN. No adjustment run, since there is no positive result to correct and no p-value list | NOT_ASSESSABLE | List every variant, symbol, timeframe and filter tried |
| P-hacking | Analysis | Not visible | Would inflate | No process described | NOT_ASSESSABLE | Document analysis choices |
| Researcher degrees of freedom | Rules/costs/dates | Not visible | Would inflate | Not documented | NOT_ASSESSABLE | Provide a change log |
| Parameter selection bias | Optimization | Not visible | Would inflate | No parameters supplied | NOT_ASSESSABLE | Provide optimization results and neighbourhood |
| Regime selection | Period | Not visible | Unknown | Period unknown | NOT_ASSESSABLE | Provide dates and results by year or regime |
| Sampling / labeling | Trade construction | Cannot check overlap or cost handling | Unknown | No timestamps | NOT_ASSESSABLE | Provide entry/exit times |
| Backtest overfitting (aggregate) | Whole process | Informational | n/a | The list is net negative, so overfitting does not explain a positive result here | NOT_ASSESSABLE (rule and parameter count unknown) | Provide parameter and rule count |

No bias is CONFIRMED or REJECTED. The list gives no evidence either way.

## 4. Statistical Review

Computed with `scripts/trade_stats.py stats` (seed 7, 5,000 iid bootstrap resamples), n = 200. `rows_parsed` = 200 = your reported trade count, `rows_rejected` = 0.

| Metric | Reported (quoted) | Recomputed from the list |
|---|---|---|
| Trades | 200 | 200 |
| Win rate | 65% (about 130 wins) | 42.0% (84 wins, 116 losses, 0 breakeven) |
| Profit factor | 2.4 | 0.637 (gross profit 2,809.42 / gross loss 4,407.44) |
| Avg win / avg loss | not given | +33.45 / -38.00 |
| Payoff ratio | not given | 0.880 |
| Net profit | not given | -1,598.02 |
| Expectancy per trade | not given | -7.99 |

- **Internal consistency of the report (arithmetic identity PF = payoff x W/(1-W)).** At W = 0.65 and PF = 2.4, the report implies a payoff ratio of 2.4 x 0.35 / 0.65 = 1.29. The list has 0.88. At the list's payoff, a PF of 2.4 would need W = 2.4 / (0.880 + 2.4) = 73.2%. The reported and recomputed quantities cannot describe the same trade set. This is not a rounding or breakeven artifact: the list has 0 breakeven trades, and the gaps are 23 percentage points in win rate and 1.8 in PF.
- **Uncertainty (iid bootstrap, 95%).** Expectancy CI [-12.84, -2.98]. PF CI [0.479, 0.845]. The t-stat for mean != 0 is -3.13 (Student-t p = 0.0020, normal approximation p = 0.0017). 99.94% of bootstrap means are <= 0. Even the upper ends of these intervals are below breakeven.
- **Outliers.** Net without the best trade -1,642.73. Without the top 2 (1%) -1,686.77. Without the top 10 (5%) -2,033.80. PF without the best trade 0.627. The result is not driven by a few trades, and removing the best ones makes it worse.
- **Dependence.** Lag-1 autocorrelation -0.069. Runs test: 102 observed vs 98.4 expected, z = 0.52, p = 0.60, so no evidence of win/loss clustering. The iid CIs are therefore not obviously badly understated. I cannot check overlapping trades without timestamps.
- **Distribution.** Stdev 36.08, skew 0.30, excess kurtosis -1.76. The worst loss (-49.96) is about the size of the best win (+44.71), with no tail losses beyond that. This is an observation only. Whether losses are capped by fixed stops, and whether gaps or slippage beyond the stop are modelled, is UNKNOWN.
- **Drawdown.** Max drawdown 1,660.47. The list is still in drawdown at trade 200, with 200 trades since the peak. Recovery factor -0.96. Drawdown is path dependent and in-sample.
- **Sequential blocks of 50 trades (descriptive only, not an OOS test).** Net pnl: -78.38 / -601.41 / -520.46 / -397.77. Wins: 26 / 19 / 19 / 20. All four blocks are net negative. The first block's win rate (52%) is also below the reported 65%.
- **Practical vs statistical significance.** The result is significantly negative, not merely uncertain. Multiple-testing correction is not meaningful here because there is no positive finding to correct. It would matter if a positive result were later claimed, and then m must include every variant tried (currently UNKNOWN). Power analysis was not run, because the observed mean is negative.

## 5. Backtest & Execution Review

- **Costs:** you state `pnl` is net of costs. UNVERIFIED. The file has no cost columns, so I cannot separate spread, commission, swap or slippage. If the figures were in fact gross, the true net result would be worse than -1,598.02, so the direction of the conclusion does not depend on this.
- **Theoretical vs executable:** the as-listed result is already net negative. A cost-sensitivity or break-even-cost analysis is not meaningful, because there is no positive expectancy to erode.
- **Rules, fills, intrabar SL/TP ambiguity, gaps, latency, contract specs, lot sizing, martingale/grid exposure:** `NOT_ASSESSABLE`. No code, settings or broker specs were supplied, and I assumed none.

## 6. OOS & Robustness Review

- **Validation design:** none supplied. OOS independence is UNKNOWN and cannot be credited. No IS/OOS boundary, holdout evaluation count or post-OOS changes were given.
- **Walk-forward, parameter sensitivity, regime stability, portability, stress, Monte Carlo:** `NOT_ASSESSABLE` (no parameters, rules, dates or price data).
- **What was possible:** the 50-trade block split above shows no profitable block. I did not run trade-order Monte Carlo. It tests path risk under an assumed positive edge, and the observed mean is negative.

## 7. Findings Register

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology problem | Critical | CONFIRMED | Reported win rate 65% and PF 2.4 are not reproduced by the supplied trade list | Computed from all 200 rows: 84/200 = 42.0%, PF 0.637, payoff 0.880. The report implies payoff 1.29 | Establish which source is authoritative. Regenerate report figures from the exact trade list |
| F-02 | Potential lack of edge | Critical | CONFIRMED | The supplied list has negative expectancy net of the stated costs | Expectancy -7.99/trade, net -1,598.02, bootstrap 95% CI [-12.84, -2.98], PF CI [0.479, 0.845], all four 50-trade blocks net negative | Do not treat the strategy as having an edge until a verified list shows otherwise |
| F-03 | Lack of evidence | High | CONFIRMED (absence) | No cost model, rules, code, period, instrument, timestamps, variant count or OOS design supplied | Inventory in Section 1 | Supply the evidence request list below |
| F-04 | Data problem | Medium | SUSPECTED | `pnl` is described as net of costs but cannot be verified. Chronological exit order is assumed | File has only `trade_id,pnl` | Provide per-trade timestamps and gross/cost/net columns |
| F-05 | Methodology problem | Medium | SUSPECTED | The report figures may come from a different run, version or filtered trade set than the CSV | Mismatch in F-01. Cause not shown | State which run produced each set, and compare trade counts and periods |
| F-06 | Statistical problem | Low | CONFIRMED | pnl distribution is bounded and flat (excess kurtosis -1.76, worst -49.96). Whether loss capping is realistic is unknown | Computed skew 0.30, kurtosis -1.76 | Check that gap and beyond-stop slippage are modelled |

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Which source is authoritative (report or CSV) | Decisive for the strategy-level verdict. If the CSV is the wrong file, the strategy verdict could change | Re-export the trade list from the run behind the report. Compare trade count, period and totals |
| Net-of-cost status of `pnl` | Does not change the sign of the conclusion, since gross-to-net only lowers pnl | Provide cost settings and per-trade gross vs net |
| Instrument, timeframe, period, data source, timezone | Regime, session and data issues cannot be judged | State them and provide the price data |
| Rules and code | Bias and execution audits are blocked | Provide code and tester settings |
| Variants tried and parameter selection history | Multiple-testing correction impossible | Provide a log of all variants, symbols, timeframes and filters |
| IS/OOS design and first-look date of the holdout | OOS independence cannot be judged | Document the split and the evaluation count |
| Timestamps and risk per trade | R-multiples, overlap and period stability cannot be assessed | Add entry/exit times and a risk column |

This audit assesses research validity only. It cannot see live broker conditions or verify provenance beyond what was supplied.

## 9. Independent Verdict

**FAIL** for the claim as reported (65% win rate, PF 2.4, implying an edge).

- **Decisive reason:** F-01. The supplied list does not reproduce the reported figures (rule: reported figures contradicted by the trade list means the claim as reported fails). The strategy-level verdict rests on the recomputed list, and F-02 also demonstrates a negative result: expectancy -7.99 per trade after your stated costs, with the CI entirely below zero. The strategy-level FAIL therefore holds if this CSV is the real trade list.
- **What would change it:** a trade list shown to be the real output of the stated rules that reproduces the reported figures, or evidence that this CSV is the wrong file. Even then the verdict would be INCONCLUSIVE, not PASS. A PASS would need FULL coverage in all five areas, cost sensitivity with break-even cost, a verifiably clean OOS segment, an accounted variant count and period/parameter stability.
- This is a research-validity verdict. It is not a recommendation to trade or not to trade. The decision stays with you.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) addressed | Proof it worked |
|---|---|---|---|
| 1 | Establish which numbers are authoritative. Re-export the trade list from the exact run behind the report | F-01, F-05 | Rerun `trade_stats.py stats` on the new file. Win rate, PF and trade count match the report. Record the sha256 |
| 2 | Do not rely on 65% / PF 2.4 until action 1 is complete | F-01, F-02 | Recomputed net expectancy is positive with a CI that excludes zero |
| 3 | Provide the cost model and per-trade timestamps with gross, cost and net columns | F-04 | Gross minus costs reproduces `pnl`. Cost sensitivity and break-even cost can then be computed |
| 4 | Supply code or rules, tester settings, data source and timezone | F-03 | Point-in-time truncation test passes and the data audit runs on the price file |
| 5 | Document variant count, parameter selection history and IS/OOS design. If a positive edge is still claimed, fix a fresh untouched holdout in advance | F-03 | Multiple-testing adjustment is run on all variants, and a single untouched holdout result is reported |

**Evidence request list**
1. The backtest run and export that produced the report (trade count, period, settings). It decides which figures are authoritative.
2. Per-trade entry/exit timestamps, symbol, direction, gross pnl, costs and risk. This verifies the net-of-cost status and dependence.
3. Strategy code or rules, and tester settings. This unlocks the bias and execution audits.
4. Count and log of all variants, parameters, symbols and timeframes tried. This unlocks multiple-testing correction.
5. IS/OOS split dates and how many times the holdout was evaluated. This unlocks the OOS independence judgement.

Not investment advice.
