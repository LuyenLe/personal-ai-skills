**Verdict: INCONCLUSIVE.** Nothing was supplied to audit, so I can't say whether the strategy is good, bad or untestable. I haven't run any numbers.

**How I'll read "good":** I'll treat it as "does the evidence support a real, net-of-cost edge for this rule, or is any backtested result likely an artifact?" That is a question about research validity. It is not a buy/sell call, a prediction or investment advice.

**What I can't say yet:** The rule (buy when RSI(14) < 30, sell when RSI(14) > 70) is a definition. It isn't a result. I have no trades, data, costs, results or test design. I can't judge whether it has an edge, or whether any figure you may have is biased or just noise. No universal cut-off decides "good"; I'd derive the requirement from your own costs and risk assumptions once I have a trade list.

**Evidence request list (in order of how much each unlocks):**
1. The claim being audited: instrument, timeframe, period, and the result you saw (net profit, trade count, drawdown).
2. The trade list (entry/exit time, side, net P&L, and risk per trade if you have it), or the code or settings to rebuild it.
3. The cost model: spread, commission, swap, slippage. Say if none was included.
4. The exact rules: how shorts, exits, stops and position overlap are handled. Also whether RSI used Wilder smoothing, and whether signals acted on the bar close or the next open.
5. How the 14/30/70 values were chosen, and how many variants (periods, thresholds, instruments, timeframes) were tried, including the discarded ones.
6. Which data was held out and when you first looked at it. If none, say so.
7. The data source, timezone, and the OHLC file if you can share it.

Send what you have, even partial. With a trade list I can compute net expectancy with a confidence interval and the break-even cost, and I can check for look-ahead in the signal timing. The verdict can move to FAIL or PASS only on that evidence.

This is a research-validity check, not financial advice or a promise of returns.
