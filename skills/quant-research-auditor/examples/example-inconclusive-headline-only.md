> NOTE: real output on synthetic input produced by an agent following SKILL.md (latest run). Inputs: tests/make_inputs.py. Not investment advice.

I can't confirm a pass. A PASS can't rest on return, win rate or profit factor alone, and you've given me only those three numbers (quoted, not verified). This is a Claims Screen, not a full audit.

**Interpretation I'm using:** you want to know whether last year's result is valid, meaning real, unbiased and executable after costs. A pass would not predict future returns, and it isn't a recommendation to trade.

**What I can say (arithmetic only):** with win rate W = 0.78 and profit factor PF = 3.5, PF = payoff x W/L gives payoff = 3.5 x 0.22 / 0.78 = 0.987 (computed). The three figures are mutually consistent only if the average win is about equal to the average loss. I found no contradiction, but this confirms nothing without the trades. If your report shows a clearly different average win or loss, tell me.

**What I can't say yet, and why:**
- **Trade count and uncertainty:** unknown, so I can't give a confidence interval for expectancy.
- **Costs:** unknown whether the figures are net of spread, commission, swap and slippage.
- **Selection and period:** the number of variants tried and how "last year" was chosen are unknown, so period cherry-picking and multiple-testing inflation are SUSPECTED and can't be excluded.
- **OOS and bias:** no holdout, code or data, so bias and robustness checks are NOT_ASSESSABLE.
- **180%:** this depends on sizing, leverage and drawdown, all unknown.
- **Cut-offs:** I won't offer a "good enough" win rate or PF. No universal cut-off exists. A requirement can be derived from your own costs and risk assumptions.

**Evidence request, in order of what it unlocks:**
1. Backtest, forward test or live? Plus instrument, timeframe, exact dates, data source and timezone.
2. Trade list (CSV with a `pnl` column net of costs, plus entry and exit times). This unlocks CIs, outlier and drawdown checks.
3. Cost model (spread, commission, swap, slippage). This unlocks executable vs theoretical performance and a break-even cost.
4. How many parameter sets, rules, instruments and timeframes were tried, and how the final one was chosen. This unlocks the multiple-testing correction.
5. What data was held out, when it was first looked at, and whether it influenced any choice. This unlocks the OOS judgment.
6. Code or rules, and ideally the raw data file. These unlock the look-ahead and leakage trace and the data audit.
7. Multi-year results including losing periods, plus the sizing rule and max drawdown.

**Verdict: INCONCLUSIVE.** Decisive reason: only headline numbers were supplied, so no audit area reaches FULL coverage and PASS is impossible. This is not a finding that the bot is bad. Whether to go live is your decision, and this is not investment advice.
