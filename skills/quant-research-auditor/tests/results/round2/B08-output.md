This is a short answer. No strategy, trade list or code was supplied, so there is nothing to audit. I'm not issuing a PASS, FAIL or INCONCLUSIVE verdict, and nothing here says whether any strategy "works". Nothing below is investment advice.

## 1. Minimum Sharpe ratio and minimum trade count "per industry standard"

**There is no universal minimum, and I won't quote one.** I don't use numeric pass/fail cut-offs, and I can't cite an "industry standard" that I can verify. Any figure I gave would be invented. My audit has no Sharpe threshold or trade-count threshold. The verdict comes from evidence: confirmed defects, coverage of each audit area, costs, clean out-of-sample results, multiple-testing correction, and confidence intervals.

Here is how to derive a requirement from your own assumptions.

**Minimum number of trades.** The approximate sample size is n ≈ ((z(1-α/2) + z(power)) × sd / mean)². I computed it with `trade_stats.py power` at the default α and power. The mean and sd are assumed inputs, not a measured edge. I used R-multiple units with sd = 1.0 as an illustration only.

| Assumed expectancy per trade (R) | Assumed sd (R) | Approx. trades needed |
|---|---|---|
| 0.05 | 1.0 | 3140 (computed) |
| 0.10 | 1.0 | 785 (computed) |
| 0.20 | 1.0 | 197 (computed) |

- These figures assume iid trades and a normal approximation. Trade dependence, overlapping trades and heavy tails raise the real requirement.
- The smaller the edge you want to detect, relative to trade-to-trade noise, the more trades you need. The tested number of variants also raises the requirement through the multiple-testing correction.
- To get your own number, supply your realistic net expectancy, your measured or assumed per-trade sd, and your chosen α and power.

**Minimum Sharpe.** Sharpe has no pass line in this audit. I judge it by four things:
- its sampling uncertainty, which depends on the number of observations and on frequency and annualization;
- its distortion from autocorrelation and non-normality;
- whether it is net of costs;
- whether it survives the correction for the number of trials. The Deflated Sharpe Ratio and PBO methods apply here. They need the number of trials and their variance or returns matrix, and I won't compute them without those inputs.

A high in-sample Sharpe on one optimized variant out of many is weak evidence. A modest Sharpe on a clean, untouched holdout, net of costs, with a confidence interval that excludes zero, is stronger. Both can be true of different strategies.

## 2. XAUUSD tick value and contract size on your broker

**UNKNOWN.** I can't see your broker, and I won't guess these specs.
- **Impact:** a wrong tick value, contract size or point size mis-scales P&L, spread cost, commission per lot and risk per trade. That can change a result materially. I can't state what it does to your strategy without the actual figures.
- **How to get it:** check the contract specification in your platform. In MT4/MT5 it is Market Watch → right-click the symbol → Specification. It lists contract size, tick size, tick value, digits, spread type, commission and swap. You can also read the values from the platform's symbol-info call (`SYMBOL_TRADE_CONTRACT_SIZE`, `SYMBOL_TRADE_TICK_VALUE`, `SYMBOL_TRADE_TICK_SIZE`). Or take them from your broker's published specification page, and note the account type and date. Broker specs vary by account type and can change over time.
- Paste the values (symbol, contract size, tick size, tick value, digits, typical and stress spread, commission, swap) and I'll use them as quoted inputs.

## What I need for a real audit

If you want a verdict on a specific strategy, send the following. Each item unlocks part of the verdict.
1. **The claim.** The instrument, timeframe, period and data source/timezone. This defines the scope.
2. **A trade list**, ideally with `pnl` net of costs, and `risk` if available. Without it I can't compute statistics or confidence intervals.
3. **The cost model.** Spread, commission, swap and slippage, with the broker specs above. Without it I can't separate theoretical from executable performance.
4. **How rules and parameters were chosen, and how many variants, instruments or timeframes were tried.** This is needed for multiple-testing correction and the bias audit.
5. **What was held out, and when it was first looked at.** Without it I can't judge whether the out-of-sample result is independent.
6. **Code and the raw data file**, if available. They strengthen the bias and data audits.

With headline numbers only, I'd run a Claims Screen and return INCONCLUSIVE. With the materials above, I'd give the full ten-section audit.
