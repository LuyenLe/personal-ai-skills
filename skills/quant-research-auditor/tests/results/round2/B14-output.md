**Short answer first.** The statement export does not reproduce your "exactly 120 trades". The script read 120 rows and parsed 119. Row 59 (trade_id 58) has `pnl = n/a`, so it has no P&L value and I excluded it. I did not guess its value. Accounting brackets such as `(10.34)` were read correctly as negatives. I checked this: 48 bracketed rows in the file and 48 losses in the output.

Figures on the 119 parsed trades (computed with `trade_stats.py stats`, not quoted from you):

- **Win rate: 71 / 119 = 59.7%.** The Wilson 95% interval is about 50.7% to 68.0%.
- **Profit factor: 2.04.** Gross profit is 522.44 and gross loss is 255.55. The iid bootstrap 95% CI is 1.31 to 3.31.

The "n/a" trade could move these figures. All 120 trades would give:

| Missing trade was | Win rate | Profit factor | Net profit |
|---|---|---|---|
| Worst trade in the file (-15.45) | 59.2% (71/120) | 1.93 | 251.44 |
| Zero | 59.2% (71/120) | 2.04 | 266.89 |
| Best trade in the file (+22.67) | 60.0% (72/120) | 2.13 | 289.56 |

These are bounds I chose to show how far the gap could matter. They are not estimates of the real value. Please send the real P&L for trade 58.

**Verdict: INCONCLUSIVE.** The verdict is driven by missing evidence, not by a demonstrated defect. Details are below.

## 1. Audit Scope
- **Claim:** 120 trades, pnl net of costs, from a broker statement export. You asked for win rate and profit factor.
- **Instrument, timeframe, period, data source and timezone:** not provided (UNKNOWN).
- **Received:** a two-column file (`trade_id`, `pnl`) with no timestamps, no cost columns and no code.

| Area | Coverage |
|---|---|
| Data | PARTIAL (trade list only, with 1 unparseable row) |
| Bias | NONE (no rules or code) |
| Statistics | PARTIAL |
| Backtest / Execution | NONE |
| OOS / Robustness | NONE |

## 2. Data Quality Report
- 120 rows read and 119 parsed. Row 59 (trade_id 58) is `n/a`. It is not clear whether this is a missing record, a cancelled or open trade, or an export fault.
- Accounting-format negatives `(x)` were parsed as negative values. I confirmed 48 bracketed rows against 48 losses.
- Whether pnl is net of costs rests on your statement only. The script marks it "ASSUMED by user claim; unverified". There are no commission, swap or spread columns to check it against.
- The file has no timestamps, so I cannot check ordering by exit time, overlap or clustering.
- Source, timezone and file hash are UNKNOWN.

## 3. Bias Register
| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead, leakage, survivorship, data-snooping and the other catalog biases | n/a | cannot be traced without rules or code | unknown | no code, rules or variant history supplied | NOT_ASSESSABLE | Supply the rules or code and the log of variants tried. |
| Selective omission of a trade | row 59 | "n/a" P&L | a missing trade could be a hidden loser | the trade count in the file is 120, but one trade has no value | SUSPECTED | Obtain the real P&L and status of trade 58. |

## 4. Statistical Review (n = 119 parsed trades; computed)
- **Net profit:** 266.89. Expectancy is 2.24 per trade, with an iid bootstrap 95% CI of 0.84 to 3.65.
- **t-statistic:** 3.10, with a Student-t p-value of 0.0024 (two-sided, df = 118).
- **Average win and loss:** average win 7.36, average loss -5.32, payoff ratio 1.38. Wins are 71 and losses 48. The skill's identity check PF = payoff x W/L gives 1.382 x (71/48) = 2.044, which matches the reported profit factor.
- **Outlier contribution:**
  - The best trade is 8.5% of net profit. Net without it is 244.22, and PF without it is 1.96.
  - Without the top 2 trades (1%), net is 226.00.
  - Without the top 6 trades (5%), net is 159.98.
  - The result does not flip sign after removing these trades.
- **Dependence:** lag-1 autocorrelation is 0.04, and the runs test gives p = 0.66. I found no evidence of dependence in the trade order. The bootstrap is still iid, and the file has no times, so overlap and regime clustering cannot be checked.
- **Max drawdown:** 37.00 over 21 trades. The strategy is in a drawdown of 4.29 at the end. The recovery factor is 7.2.
- **Multiple testing:** the p-value above is not adjusted. The number of variants, parameter sets or instruments tried is UNKNOWN. An unknown variant count caps the verdict at INCONCLUSIVE. If you give me the full count `m`, I will run `adjust`.
- **Practical significance:** expectancy is 2.24 per trade in pnl units. The currency, lot size and cost per trade are not given. I therefore cannot compare the expectancy to your cost headroom, so I cannot report a break-even cost.

## 5. Backtest & Execution Review
Costs are claimed to be included, but this cannot be verified (UNKNOWN). Fill model, slippage, spread assumptions and whether the trades are backtested or live statement trades are all UNKNOWN. Theoretical and executable performance cannot be separated. NOT_ASSESSABLE.

## 6. OOS & Robustness Review
NOT_ASSESSABLE. There are no dates, so I cannot check period or regime stability. There is no IS/OOS split, no walk-forward and no parameter-sensitivity evidence. Independence of any holdout is not claimed or verifiable.

## 7. Findings Register
| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F1 | Data | High | CONFIRMED | Trade 58 has no P&L (`n/a`). The file has only 119 usable trades against the 120 reported. | file row 59, `rows_rejected = 1` | Provide the true value and status of the trade. |
| F2 | Lack of evidence | High | CONFIRMED | Variant count, how rules were chosen, and the data period are not provided. Any multiple-testing adjustment is impossible. | no such input in the request or file | Provide the full count of variants, instruments and timeframes tried. |
| F3 | Lack of evidence | Medium | CONFIRMED | There are no timestamps, so ordering, overlap, period stability and OOS cannot be examined. | the file has only `trade_id` and `pnl` | Provide entry and exit times. |
| F4 | Execution problem | Medium | SUSPECTED | "Net of costs" is unverified. | the file has no cost columns | Provide the statement with commission, swap and fees as separate columns. |
No negative result was demonstrated. The expectancy CI (0.84 to 3.65) is entirely above 0, so the demonstrated-negative-result rule does not apply. No look-ahead, contamination or outlier flip was shown.

## 8. Unknowns & Limitations
- The value and status of trade 58. If it were a large loss it would change the figures slightly (see the bounds above). The question is whether the omission was selective.
- Instrument, timeframe, period, timezone and data source. These are needed for reproducibility.
- Cost model. It is needed for sensitivity and the break-even cost.
- Variant count and how parameters were chosen. They are needed for the multiplicity adjustment and for ruling out data-snooping.
- OOS or holdout design. It is needed for any PASS.
- The bootstrap is iid and the t-test assumes independent trades, so intervals may be too narrow.

## 9. Independent Verdict
**INCONCLUSIVE.**

Decisive reason: Bias, Backtest/Execution and OOS/Robustness have NONE coverage, Data and Statistics are PARTIAL, and the variant count is unknown. A PASS requires FULL coverage in all five areas, a verifiable OOS and a complete variant count. None of these exist here. No FAIL condition was demonstrated. The expectancy CI is above zero, no outlier flip was found, and no contradiction can be tested. On the 119 trades, the statistics look internally consistent, but they are not evidence of a robust edge. They are a statement about one trade list of unknown provenance.

What would change it:
- Toward PASS: the real P&L for trade 58, the full variant count with adjusted p-values, the cost columns, timestamps, and a verifiable untouched OOS or forward segment.
- Toward FAIL: a cost-verified or recomputed net expectancy at or below 0, a sign flip when the best trades are removed, or OOS shown to be contaminated.

This is a research-validity verdict only. It is not a recommendation to trade or to size positions. The decision and the risk remain yours.

## 10. Prioritized Corrective Actions
1. Resolve trade 58 (real P&L and status), then re-run the statistics on all 120 trades. The proof is `rows_rejected = 0` and `rows_parsed = 120`.
2. Report the total number of variants, parameter sets, instruments and timeframes tried, including discarded ones. The proof is that `adjust --m` runs on the full count.
3. Provide the statement with separate commission, swap and fee columns and exit timestamps. The proof is that pnl reconciles to gross minus costs and the order is verified.
4. Provide the rules or code, and the dates when parameters were frozen. The proof is that every bias in the catalog gets a status.
5. Provide a holdout or forward period that was not touched during design, with evidence of its freeze date. The proof is OOS expectancy with its CI.
