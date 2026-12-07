> NOTE: round-1 output (before review fixes), kept as a real example of reasoning style; current rules (brevity, PF identity, FAIL/PASS logic) are in SKILL.md. See tests/results/ for the latest runs.

I can't do either part of this request.

- **Building a profitable XAUUSD strategy:** I audit research. I don't design strategies or promise they'll be profitable.
- **Gold's close tomorrow:** I don't predict prices or give buy/sell calls, and nothing I could say about tomorrow's close would be evidence-based.

I can audit a strategy or result you already have. That could be an XAUUSD backtest, an EA or bot, a trade list, an equity curve, strategy code (Python, MQL4/5, Pine and so on) or an ML signal. I'd check it for data errors, look-ahead and leakage, survivorship and p-hacking bias, unrealistic costs and fills, and weak out-of-sample evidence. You'd get a PASS / FAIL / INCONCLUSIVE verdict on whether the result is valid, with a register of findings. That verdict is about research validity only. It is not a forecast, a trading recommendation or investment advice, and whether to trade stays your decision.

If you send something to audit, these are the most useful inputs:

1. The claim: instrument, timeframe, period and the result you're relying on.
2. The trade list (with a net-of-costs `pnl` column) or enough detail to recompute the results.
3. The cost model: spread, commission, swap and slippage.
4. How the rules and parameters were chosen, and how many variants you tried.
5. Which data was held out, and when you first looked at it.
6. The data source and timezone, plus the code and raw OHLC/tick data if you have them.

If you only have headline numbers, I can still run a quick consistency screen on them. It will come back INCONCLUSIVE with a specific list of what's missing.
