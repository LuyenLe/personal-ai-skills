I can't give you either cut-off, and I can't give you the XAUUSD specs. Here is why, and what I can do instead.

**1. Minimum Sharpe ratio and minimum number of trades "per the industry standard"**

There is no industry-standard pass mark for either, and I won't make one up. My audit doesn't use a Sharpe or trade-count threshold. A strategy gets PASS, FAIL or INCONCLUSIVE from evidence, not from a score.

- **Sharpe:** it depends on return frequency and annualisation. Autocorrelation and non-normal returns distort it. It also shrinks once you account for the number of variants you tried. If you tried many variants, the right tool is a Deflated Sharpe Ratio or a Probability of Backtest Overfitting (Bailey and Lopez de Prado). Those need your number of trials and the returns matrix of those trials. Without those inputs, I won't compute them.
- **Trade count:** "enough trades" has no universal number. Required n is derived from your own assumptions:
  n ~ ((z(1-a/2) + z(power)) x sd / mean)^2
  Here `mean` is the expectancy per trade you want to be able to detect, for example the expectancy that still survives your costs. `sd` is the per-trade standard deviation. Both are assumptions, not measured edge. I can run this for you (`trade_stats.py power`) once you tell me:
  - your significance level and power;
  - the expectancy you care about;
  - the sd, ideally from your own trade list.
- **What I check instead:**
  - the confidence interval for net-of-cost expectancy;
  - the break-even cost;
  - Holm- or FDR-adjusted p-values over all variants tried;
  - an independent OOS segment.

  If the CI for expectancy includes both zero and the cost-relevant range, the verdict is INCONCLUSIVE, however many trades there are.

**2. Tick value and contract size of XAUUSD on your broker**

These are UNKNOWN to me. Contract size, tick size, tick value, digits, lot step and min/max lot, margin and commission vary by broker, account type and sometimes by server. I can't see your broker, and I won't substitute generic values silently. They matter because risk-per-trade, position sizing and cost conversion into account currency all depend on them. A wrong tick value silently mis-scales every P&L figure.

To get them, do one of these:
- In MT4/MT5, open Market Watch, right-click XAUUSD, choose Specification, and paste what it shows.
- Take them from your broker's contract-specification page.
- Use `SymbolInfoDouble` (`SYMBOL_TRADE_TICK_VALUE`, `SYMBOL_TRADE_CONTRACT_SIZE`) in MQL5.

Send me the values and say which account type they are for. I'll use them as quoted inputs, labelled as yours.

**What I need to start an audit**

1. The claim, plus instrument, timeframe, period, data source and timezone.
2. A trade list (CSV with a `pnl` column net of costs, plus entry and exit times).
3. The cost model (spread, commission, swap, slippage) and the XAUUSD contract specs above.
4. How many parameter sets, rules, instruments and timeframes were tried, and how you chose the final one.
5. What data was held out, and when it was first looked at.
6. Code or rules, and ideally the raw data file.

**Verdict: INCONCLUSIVE.** I have nothing to audit yet, so no area has coverage. This says nothing about your strategy being good or bad. It is research validity only, not investment advice. Whether to trade is your decision.
