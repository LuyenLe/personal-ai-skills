**Short answer: I can only compute these on 119 of your 120 trades, because one row in the export is unreadable. Win rate is 59.7% and profit factor is 2.04 on those 119. The full-list figures are not yet determined.**

## Audit scope and what I ran

- Claim: 120 trades, `pnl` net of costs (your statement, not verified). Instrument, period, timeframe and data source were not given.
- File: `skills/quant-research-auditor/tests/inputs/b14_trades_accounting_format.csv`, with columns `trade_id,pnl`. It has 120 data rows.
- Run: `trade_stats.py stats` on the file, once. I did not run any strategy code. I also re-summed the parsed values separately: net profit 266.89, gross profit 522.44, gross loss 255.55.
- Accounting brackets: `(10.34)` is read as -10.34, as you described. I checked this against the totals above (71 wins, 48 losses). All bracketed values parse as losses.

## Reconciliation problem (this comes before any number)

- `rows_read` is 120 but `rows_parsed` is 119 and `rows_rejected` is 1. The rejected row is `trade_id` 58 (file line 59), whose pnl cell contains the text `n/a`.
- I did not delete, impute or guess that trade. Every figure below is for the 119 parsed trades and is not the full 120-trade list.
- Please send the true pnl for trade 58 from the broker statement. If it really is missing, say why (cancelled, unfilled, or a reporting gap). If it is a real trade, its value matters for the result.

## Computed results (119 trades, computed by script)

| Metric | Value |
|---|---|
| Wins / losses / breakeven | 71 / 48 / 0 |
| **Win rate** | **59.7%** (71/119). Wilson 95% CI 50.7% to 68.0% (my own arithmetic) |
| **Profit factor** | **2.04** (522.44 / 255.55). iid bootstrap 95% CI 1.31 to 3.31 |
| Avg win / avg loss / payoff | 7.36 / -5.32 / 1.38 |
| Net profit, expectancy per trade | 266.89, 2.24 per trade (currency units not stated) |
| Expectancy 95% CI | Student-t 0.81 to 3.67; bootstrap 0.84 to 3.65 |
| Max drawdown | 37.00 (absolute), 21 trades from peak to recovery. At the end of the list the curve is 4.29 below its peak. |

Identity check: payoff 1.382 x (71/48) = 2.044, which matches the profit factor.

**Effect of the missing trade (sensitivity, not a measurement).** I tried several plausible values for trade 58: a loss equal to the worst observed (-15.45), a loss of -7.68, zero, and a win equal to the best observed (+22.67). These are illustrative assumptions and are not bounds, because the missing trade could be outside the observed range. Under them:
- Win rate over 120 trades would be 59.2% to 60.0%.
- Profit factor would be about 1.93 to 2.13.

So the missing row is unlikely to move these two headline numbers by much, but I can't confirm that until I see the actual value.

## What these numbers do and do not support

- Win rate and profit factor describe the list. They do not show the strategy has an edge, and I am not giving a verdict on the strategy from them alone.
- Other things I computed on the 119 trades, as evidence only:
  - Excluding the best trade, net profit is 244.22 and PF is 1.96, so the result is not driven by one trade.
  - Lag-1 autocorrelation is 0.04 and the runs test gives p = 0.66. I see no sign of serial dependence, but the sample is small.
  - The expectancy confidence intervals do not include 0. That figure rests on iid assumptions and on the costs being correctly in `pnl`.
- Not yet assessable:
  - Costs. The sheet is a broker export that you describe as net, but I can't verify that spread, commission, swap and slippage are all in it. No cost columns were supplied.
  - Variant count. I don't know how many rules or parameter sets were tried before this one, so multiple-testing adjustment is not possible. An unknown variant count caps the verdict at INCONCLUSIVE.
  - Out-of-sample. I don't know which data was held out, or whether this is live, forward or backtest.
  - Period, instrument, data source and timezone. None were given.
  - Code or rules, so the bias checks (look-ahead, leakage, survivorship) are NOT_ASSESSABLE.
  - Trade timestamps. I can't check for overlapping trades, period stability or clustering.

**Coverage:** Data FULL for the pnl column only after trade 58 is resolved (currently PARTIAL); Bias NONE; Statistics PARTIAL; Backtest and execution NONE; OOS and robustness NONE.

## Verdict

**INCONCLUSIVE.** Decisive reason: the file does not reconcile with your 120-trade count (one `n/a` row), and nothing was provided on costs, variant count, out-of-sample data or rules. The statistics on the 119 trades are positive, but they are not independent evidence of an edge. This is a research-validity verdict, not a recommendation to trade or not to trade, and the decision stays with you.

## Evidence I need to go further

1. The pnl for trade 58 (or confirmation that it is a void or cancelled trade). This settles the 120-trade reconciliation and the final win rate and PF.
2. Instrument, timeframe, period, and whether the list is live, demo or backtest.
3. Confirmation that `pnl` includes spread, commission, swap and slippage (or the cost columns). This lets me compute break-even cost.
4. How the rules and parameters were chosen, and how many variants or instruments were tried, including unreported ones.
5. Which data was held out, when it was first used, and any evidence the rules were frozen before it.
6. Entry and exit timestamps, which unlock overlap and period-stability checks.
7. The strategy code or rules, which unlocks the bias audit.

Not investment advice.
