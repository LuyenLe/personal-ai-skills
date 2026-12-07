**Verdict: INCONCLUSIVE.** I can't confirm a pass. You've given three headline numbers and nothing I can audit. A PASS can't rest on net profit, win rate or profit factor alone, or on a result with unknown costs. This is a Claims Screen, and nothing here says the bot is bad.

**Interpretation I'm using:** you want to know whether the 180% result is valid (real, unbiased, executable). That is not a prediction or a trade recommendation. I'm treating all three figures as quoted by you, not verified.

**Arithmetic check (computed):** PF = payoff x W/L. With W = 0.78 and L = 0.22, W/L = 3.545. PF 3.5 then implies payoff (average win / average loss) of 3.5 / 3.545 = **0.987**. The figures are consistent with each other only if the average win is about the same size as the average loss. I found no contradiction, so this is not a FAIL. It confirms nothing either, because rounding of 78% (77.5% to 78.5% gives 0.96 to 1.02) means it only says "roughly 1:1". Please check this against your report's actual average win and average loss.

**What I can't say yet, and why:**
- Costs are unknown, so the net result is unknown. With a roughly 1:1 payoff the edge per trade is small relative to spread, commission and slippage. That is arithmetic on your quoted figures, not a finding about your bot.
- Trade count is unknown, so I can't give any uncertainty range.
- The period may have been selected. "Last year" alone can't exclude that (SUSPECTED, settled by the multi-year history).
- I can't tell whether this is a backtest, forward test or live trading. I also don't know how many variants were tried or whether any data was held out, so I treat the whole year as in-sample.
- I don't know how 180% was measured. It depends on sizing and leverage, and drawdown is unknown.

**Evidence request (each item unlocks part of the verdict):**
1. Backtest, forward or live? Instrument, timeframe, exact dates, data source and timezone.
2. Trade list (CSV with entry/exit times and pnl, plus whether pnl is net of costs). This lets me recompute win rate, PF, expectancy with a CI, and the effect of removing the best trades.
3. Cost model: spread, commission, swap, slippage.
4. How many parameter sets, rules, instruments and timeframes were tried, and how the final one was chosen.
5. Which data was held out, when it was first looked at, and whether it influenced any choice.
6. Code or rules (to trace look-ahead and leakage), and the equity curve with sizing rule and max drawdown, including periods where it did worse.

This covers research validity only. It is not investment advice, and the decision to go live stays with you.
