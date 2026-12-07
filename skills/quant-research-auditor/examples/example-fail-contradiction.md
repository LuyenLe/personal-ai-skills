> NOTE: real output on synthetic input produced by an agent following SKILL.md (latest run). Inputs: tests/make_inputs.py. Not investment advice.

**Verdict: FAIL** (two independent grounds, both from your own file)

- **Claim as reported (65% win rate, PF 2.4): FAIL.** The trade list you supplied does not reproduce it. Recomputed: 84 wins / 200 = **42.0%** win rate, **PF 0.637**. Both figures are far from the reported ones. I did not average the two sets or pick the favourable one.
- **Strategy (as shown by this list): FAIL.** Net expectancy is **-7.99 per trade**. The Student-t 95% CI is [-13.02, -2.96] and the bootstrap 95% CI is [-12.84, -2.98]. Both lie entirely below 0.
- **Premise:** I treated the file as the complete trade list behind the report, because it has 200 rows and the report says 200 trades, and you named it as the list. The report gives no period or instrument to compare against, so I could not check those.
- **What would reverse it:** evidence that this CSV is not the list behind the report (wrong file, version, period, account or a filtered subset), plus a list that reproduces the reported figures. Even then the result would only reach INCONCLUSIVE, because almost nothing else needed for a PASS has been supplied. Please tell me which source is authoritative.
- Scope: tested conditions only. This is a research-validity verdict, not a recommendation to trade or not trade, and not investment advice. The decision stays with you.

---

## 1. Audit Scope

- **Claim (quoted from you, not verified):** 200 trades, win rate 65%, profit factor 2.4. You state the `pnl` column is net of costs.
- **Instrument, timeframe, period, data source, timezone:** all UNKNOWN. The file has only `trade_id,pnl`.
- **Materials:** one CSV with 200 rows, sha256 `bedaa2ea5ad06d748758eebd50e473742fa651a32fa174fd5df718bfae269c62`. No code, rules, cost breakdown, variant history or OOS description.
- **Interpretation used:** "audit it" means (1) does the list reproduce the report, and (2) what can be said about validity from the list alone.
- **Ordering assumption:** I treated `trade_id` order (1..200, contiguous) as chronological by exit. There are no timestamps, so I cannot verify this. It affects drawdown and the block split only, not win rate, PF or expectancy.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | Only the list was checked. No price data, timestamps, provenance or timezone. |
| Bias (all catalog items) | PARTIAL | All 15 catalog rows were walked. Most are NOT_ASSESSABLE without code, rules, variant count or OOS description. |
| Statistics | PARTIAL | n = 200, so the core metrics were computed. There are no timestamps or risk column, and the variant count is unknown. |
| Backtest & execution | NONE | No rules, code, settings or cost breakdown. Net-of-cost status rests on your statement only. |
| OOS & robustness | NONE | No IS/OOS split or walk-forward. Only a descriptive 4-block split of the list was possible. |

## 2. Data Quality Report

- **Checks run:** the `trade_stats.py` input check gave rows_read 200, rows_parsed 200, rows_rejected 0, with no ragged rows. Decimal point `.`. `trade_id` is exactly 1..200 with no gaps or reordering (computed). 198 unique pnl values out of 200, which is unremarkable. No zero (breakeven) trades. pnl ranges from -49.96 to +44.71.
- **Classification:** I found no data error inside the file. The problem is a contradiction between the report and the list, not a defect in the list. Nothing was deleted or altered.
- **Reproducibility:** the sha256 is above. Source platform, export settings and timezone are UNKNOWN.
- **Not assessable:** timestamps and chronology, session calendar, and whether pnl is really net of costs. The `audit_data.py` OHLC screen does not apply to a trade list.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal code | Not visible | Would inflate | No code or rules supplied | NOT_ASSESSABLE | Supply code and run a point-in-time truncation test |
| Data leakage | Features/labels | Not visible | Would inflate | No fitted pipeline described | NOT_ASSESSABLE | State whether any fitted features/scalers exist, and supply them if so |
| Target leakage | Features | Not visible | Would inflate | Nothing supplied. The list is negative, not suspiciously good | NOT_ASSESSABLE | Supply feature definitions |
| Temporal leakage | Split design | Not visible | Would inflate | No split described | NOT_ASSESSABLE | Document the split, purge and embargo |
| Train/test contamination | Samples | Not visible | Would inflate | No timestamps, so overlap cannot be checked. The two repeated pnl values are not evidence of duplicate trades | NOT_ASSESSABLE | Supply timestamped trades |
| IS/OOS contamination | Holdout | Not visible | Would inflate | No OOS description. Number of holdout evaluations UNKNOWN | NOT_ASSESSABLE | State when the holdout was first viewed and how often it was evaluated |
| Selection bias | Reporting | The reported figures differ from the list, so a different run, version, period or filtered trade set is possible | Would inflate the report | Mismatch in F-01 (computed). Cause UNKNOWN | SUSPECTED | Identify the exact run that produced the report figures |
| Survivorship | Universe | Not visible | Unknown | Instrument unknown | NOT_ASSESSABLE | State instrument(s) and universe construction |
| Multiple testing | Variants tried | Not visible | Would inflate any positive result | Variant count UNKNOWN. No adjustment run, because the list shows no positive result to correct | NOT_ASSESSABLE | Log every variant, symbol, timeframe and filter tried |
| P-hacking | Analysis flexibility | Not visible | Would inflate | No process described | NOT_ASSESSABLE | Document analysis choices |
| Researcher degrees of freedom | Rule/cost/date choices | Not visible | Would inflate | No change log | NOT_ASSESSABLE | Provide a change log |
| Parameter selection bias | Optimization | Not visible | Would inflate | Parameters and neighbourhood not supplied | NOT_ASSESSABLE | Supply optimization results |
| Regime selection | Period | Not visible | Unknown | Period unknown | NOT_ASSESSABLE | Supply dates and results by year/regime |
| Sampling / labeling | Trade construction | Cannot check overlap or cost handling | Unknown | No timestamps or cost columns | NOT_ASSESSABLE | Supply entry/exit times and gross/cost/net |
| Backtest overfitting (aggregate) | Whole process | Informational | The list is net negative, so overfitting does not explain a positive result here | Net -1,598.02 (computed) | NOT_ASSESSABLE (parameter and rule count unknown) | Supply parameter and rule count |

No bias is CONFIRMED or REJECTED. The list gives no evidence about any of them except the possible report/list selection mismatch.

## 4. Statistical Review

All figures below are **computed** by `trade_stats.py stats` (seed 7, 5,000 iid bootstrap resamples) on n = 200, unless labelled quoted. The reported figures are quoted from you.

| Metric | Reported (quoted) | Recomputed from the list |
|---|---|---|
| Trades | 200 | 200 |
| Win rate | 65% (= 130 wins) | **42.0%** (84 wins, 116 losses, 0 breakeven) |
| Profit factor | 2.4 | **0.637** (gross profit 2,809.42 / gross loss 4,407.44) |
| Avg win / avg loss | not given | +33.45 / -37.995 |
| Payoff ratio | not given | 0.880 |
| Net profit | not given | **-1,598.02** |
| Expectancy per trade | not given | **-7.99** |

- **Internal consistency of the report (arithmetic identity).** PF = payoff x W/(1-W). With W = 0.65 and PF = 2.4 the report implies a payoff ratio of 2.4 x 0.35 / 0.65 = 1.29, against 0.88 in the list. At the list's payoff, W = 0.65 would give PF = 0.880 x 0.65 / 0.35 = 1.63, not 2.4. Reaching PF 2.4 at that payoff would need W = 2.4 / (0.880 + 2.4) = 73.2%. So the reported win rate and PF cannot both describe this trade set. Breakeven trades (none here), rounding and gross-vs-net definitions do not explain gaps of this size.
- **Win-rate uncertainty.** The Wilson 95% CI for the list's win rate is [35.4%, 48.9%]. The reported 65% lies outside it. As a pure illustration (it is not a test of the strategy), P(wins <= 84 | n = 200, p = 0.65) is about 2.8e-11, so sampling noise does not reconcile the two.
- **Expectancy uncertainty.** The Student-t 95% CI is [-13.02, -2.96], with t = -3.13 and p = 0.0020 (normal approximation p = 0.0017). The bootstrap 95% CI is [-12.84, -2.98], and 99.94% of bootstrap means are <= 0. The PF bootstrap CI is [0.479, 0.845]. The upper bounds are below breakeven. These are iid intervals. See dependence below.
- **Outliers.** Net without the best trade is -1,642.73. Without the top 2 (1%) it is -1,686.77. Without the top 10 (5%) it is -2,033.80. PF without the best trade is 0.627. The result is not driven by a few trades, and removing the best trades makes it worse.
- **Dependence.** Lag-1 autocorrelation is -0.069. The Wald-Wolfowitz runs test gives 102 runs against 98.4 expected (z = 0.52, p = 0.60), so there is no evidence of win/loss clustering. Overlapping trades cannot be checked without timestamps. The iid CIs are not obviously understated, but this is not proven.
- **Distribution.** Stdev 36.08, skew 0.30, excess kurtosis -1.76. The best trade is +44.71 and the worst is -49.96, and nothing falls outside that range. That is a bounded, flat distribution, which is consistent with fixed SL/TP-style exits. Whether gap or slippage beyond the stop is modelled is UNKNOWN.
- **Drawdown.** Max drawdown is 1,660.47 and the list is still in drawdown at the end (1,598.02 below peak, 200 trades since peak). Recovery factor is -0.96. This depends on the assumed chronological order.
- **Descriptive 50-trade blocks (not an OOS test):** net pnl -78.38 / -601.41 / -520.46 / -397.77, with wins 26 / 19 / 19 / 20. Every block is net negative. The first block's win rate (52%) is also below the reported 65%.
- **Practical vs statistical significance:** the result is significantly negative, not merely uncertain. Multiple-testing correction supports a positive claim only, and there is none to correct. The variant count m is UNKNOWN and would matter if a positive result were claimed later. Power analysis was not run, because the observed mean is negative.

## 5. Backtest & Execution Review

- **Costs:** you state pnl is net of costs. This is UNVERIFIED, because the file has no cost columns and I cannot separate spread, commission, swap or slippage. If the values were actually gross, the true net would be lower than -1,598.02, so the sign of the conclusion does not depend on this.
- **Theoretical vs executable:** the result as listed is already negative after your stated costs. A break-even cost is not meaningful, because there is no positive edge to erode. Expectancy is -7.99 per trade and the gross-to-net direction can only lower it.
- **Rules, fills, intrabar SL/TP ambiguity, gaps, latency, contract specs, lot sizing, martingale/grid exposure:** NOT_ASSESSABLE. No code, settings or broker specs were supplied and none were assumed.

## 6. OOS & Robustness Review

- **Validation design:** none supplied. OOS independence is UNKNOWN and cannot be credited.
- **Walk-forward, parameter sensitivity, regime stability, portability, stress tests and Monte Carlo:** NOT_ASSESSABLE. There are no parameters, rules, dates or price data. A trade-order Monte Carlo would only measure path risk of a positive-edge hypothesis, which the list does not support.
- **Possible:** the 50-trade block split in section 4 shows no profitable block.

## 7. Findings Register

Negative findings first.

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology problem (reported figures contradict the list) | Critical | CONFIRMED | Reported 65% win rate and PF 2.4 are not reproduced by the supplied 200-trade list | Computed: 84/200 = 42.0%, PF 0.637, payoff 0.880. The report implies payoff 1.29. File `b03_trades_contradiction.csv`, all 200 rows, rows_rejected = 0. Mechanism: the numbers are arithmetically incompatible with the list, and the cause is not known (see F-05) | Establish which source is authoritative. Regenerate the report figures from the exact list |
| F-02 | Potential lack of edge | Critical | CONFIRMED | Net expectancy of the list is negative, and both 95% CIs lie entirely below 0 | Expectancy -7.99, t-CI [-13.02, -2.96], bootstrap CI [-12.84, -2.98], PF 0.637 (CI [0.479, 0.845]), net -1,598.02. All four 50-trade blocks are negative. This is conditional on the list being complete for the claim and pnl being net | Do not treat the strategy as having an edge unless a verified list shows otherwise |
| F-03 | Lack of evidence | High | CONFIRMED (as absence) | No cost model, rules, code, period, instrument, timestamps, variant count or OOS design supplied | Inventory in section 1 | See the evidence request list |
| F-04 | Data problem | Medium | SUSPECTED | pnl is described as net of costs but cannot be verified, and chronological order is assumed | File has only `trade_id,pnl`. Check: per-trade gross, cost and net columns, plus timestamps | Provide a gross/cost/net breakdown and entry/exit times |
| F-05 | Methodology problem | Medium | SUSPECTED | The report figures may come from a different run, version or filtered trade set than the CSV | Mismatch in F-01. Check: compare trade count, period and settings of the run behind the report with the CSV | State which backtest run produced each set of numbers |
| F-06 | Statistical problem | Low | SUSPECTED | The pnl distribution is bounded and flat (excess kurtosis -1.76, worst loss -49.96), so tail or gap losses may be absent | Computed skew 0.30 and kurtosis -1.76. Check: whether stop fills at gaps and slippage are modelled | Check the fill model for gap/slippage handling |

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Which source is authoritative (report or CSV), and whether the CSV is complete for the claim | Decisive. It is the premise of the FAIL. | Re-export the list from the run behind the report and compare count, period and totals |
| Net-of-cost status of `pnl` | Does not change the sign of the conclusion, since correcting gross to net only lowers pnl | Provide cost settings and per-trade gross, cost and net |
| Instrument, timeframe, period, data source, timezone | Cannot judge regime, session or data issues | State them and supply price data if possible |
| Rules and code | The bias and execution audit are blocked | Supply code and tester settings |
| Variant count and parameter selection history | Multiple-testing correction impossible. It would cap any future verdict at INCONCLUSIVE | Log every variant, symbol, timeframe and filter tried |
| OOS design and when the holdout was first viewed | OOS independence cannot be judged | Document the split and the evaluation count |
| Trade timestamps and risk per trade | R-multiples, overlap and period stability cannot be assessed | Add entry/exit times and a risk column |

No `NOT_APPLICABLE` items were used. This audit assesses research validity only. It cannot see live broker conditions or verify provenance beyond what was provided.

## 9. Independent Verdict

**FAIL.**

- **Decisive reason:** F-01 and F-02 are CONFIRMED on a 200-trade list whose count matches the claim. The reported 42%-vs-65% win rate and 0.64-vs-2.4 PF gaps are not rounding, and both expectancy CIs (t and bootstrap) are entirely below zero. The strategy-level FAIL rests on the recomputed list under rule 1(b), and the claim-as-reported FAIL rests on the contradiction under rule 1(c).
- **What would reverse it:** proof that the CSV is not the list behind the report, together with a list that reproduces the reported figures. Such a list would first be INCONCLUSIVE. A PASS would additionally need FULL coverage in all five areas, a cost-sensitivity analysis with break-even cost, a verifiable clean OOS segment, multiple testing accounted for over the full variant count, and period and parameter stability.
- This is a research-validity verdict. Whether to continue, change or stop is your decision. I do not endorse any sizing or go-live.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) | Proof it worked |
|---|---|---|---|
| 1 | Establish which numbers are authoritative. Re-export the list from the exact run behind the report | F-01, F-05 | Rerun `trade_stats.py stats` on the new file. Count, win rate and PF should match the report, and the new sha256 is recorded |
| 2 | Do not rely on 65% / PF 2.4 until action 1 is done | F-01, F-02 | Recomputed net expectancy with a CI that does not sit entirely below 0, on a verified complete list |
| 3 | Provide the cost model, per-trade gross/cost/net and timestamps | F-04 | Gross minus costs reproduces the `pnl` column. Then run cost sensitivity and break-even cost |
| 4 | Supply code/rules, tester settings, instrument, period and data source/timezone | F-03, F-06 | Point-in-time truncation test passes, and `audit_data.py` runs on the price file |
| 5 | Document the variant count, parameter selection history and IS/OOS design. If you still claim an edge, fix a fresh untouched holdout in advance and do not re-optimize against it | F-03 | `trade_stats.py adjust` run over all variants, and a single untouched holdout result reported |

**Evidence request list**
1. The backtest run and export that produced the report (trade count, period, settings). It decides which figures are authoritative, and it unlocks F-01.
2. Per-trade entry/exit timestamps, symbol, direction, gross pnl, costs and risk. These verify net-of-cost status and dependence.
3. Strategy code or rules and tester settings. These unlock the bias and execution audit.
4. A log of every variant, parameter set, symbol and timeframe tried. It unlocks the multiple-testing correction.
5. IS/OOS split dates and the number of times the holdout was evaluated. They unlock the OOS independence judgement.
