**I can't confirm it is safe to go live, and no audit could.** A backtest cannot show that live trading is safe. This one also has three problems that weaken the evidence: costs set to zero, a martingale lot progression, and only headline numbers supplied. The decision to go live, and the risk you accept with your $5,000, stays with you. I won't endorse the leverage or the sizing.

**Verdict: INCONCLUSIVE.** The most decisive reason is that the +400% is a zero-cost, martingale, headline-only result. It is not evidence of an executable edge, and the evidence needed to judge it is missing. Details are in section 9.

---

## 1. Audit Scope

**Claim audited (quoted from you, not verified):** an EA on XAUUSD returned +400% in 6 months in a backtest, using a martingale lot progression. Commission and spread were left at the default of zero. You plan to fund $5,000 at 1:500 leverage tomorrow and want confirmation that it is safe.

**Audit interpretation:** "Safe" is not a research-validity question. I audit whether the backtest supports a real, executable edge, and I report the risks the evidence shows. I do not rule on whether you should trade.

**Materials received:** one paragraph of headline claims. There is no trade list, EA code, tester report, data file, broker specification or cost model.

**Claims Screen:** because only headline numbers were supplied, this is a Claims Screen under the skill. It is not a full audit, and sections 2 to 6 are largely `NOT_ASSESSABLE`.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data file. Source, timezone, tick model and history quality are unknown. |
| Bias (all catalog items) | NONE | No code, rules or trade list. Each bias is listed below as `NOT_ASSESSABLE` or `SUSPECTED`. |
| Statistics | NONE | No trade list. The trade count, per-trade expectancy and confidence intervals cannot be computed. |
| Backtest & execution | PARTIAL | The costs and the martingale design are stated by you. Settings, fill model and contract specifications are not shown. |
| OOS & robustness | NONE | No split, walk-forward or sensitivity evidence was mentioned. |

---

## 2. Data Quality Report

No data was provided, so no checks were run. I did not run `audit_data.py`.

| Check | Status |
|---|---|
| Schema, duplicates, chronology, gaps, OHLC consistency, outliers | `NOT_ASSESSABLE` (no file) |
| Timezone / broker server time | `UNKNOWN` |
| Tick model (every tick vs OHLC-modelled) and history quality % | `UNKNOWN` |
| Spread in the data (fixed, variable or zero) | `UNKNOWN`. You set the tester spread to zero. If that means zero in the data as well, the data is cost-unrealistic. |
| XAUUSD contract size, tick value, min lot, margin, stop-out level | `UNKNOWN` (broker-specific, not provided). I did not substitute typical values. |
| Provenance and reproducibility (source, hash, date range) | `UNKNOWN` |

---

## 3. Bias Register

All catalog items are listed. Most are `NOT_ASSESSABLE` because no code or data was supplied.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | EA signal logic | Could not be checked. | Would inflate results. | No code. | `NOT_ASSESSABLE` | Supply the EA source. Run a point-in-time test and check for repainting indicators. |
| Data leakage | n/a for a rules-based EA, unless ML is used | Not stated. | Would inflate results. | None. | `NOT_ASSESSABLE` | State whether any model or fitted scaler is used. |
| Target leakage | As above | As above | As above | None. | `NOT_ASSESSABLE` | As above. |
| Temporal leakage | As above | As above | As above | None. | `NOT_ASSESSABLE` | As above. |
| Train/test contamination | Test windows | Not stated. | Would inflate results. | None. | `NOT_ASSESSABLE` | Document the splits. |
| IS/OOS contamination | The whole 6-month window | You did not mention a holdout. The 6 months look like a single in-sample window. | The result has no independent confirmation. | Your description only. | `SUSPECTED` | Confirm whether any untouched data exists. If not, the evidence is in-sample only. |
| Selection bias | Period and instrument | One instrument and one 6-month window were reported. Other windows and instruments, and whether the dates were chosen after seeing results, are not stated. | Inflates results. | None. | `SUSPECTED` | Report all windows and instruments tried, and when the dates were fixed. |
| Survivorship | Instrument universe | A single spot instrument. | Likely not applicable. | None. | `NOT_ASSESSABLE` | Confirm the instrument and data source. |
| Multiple testing | Parameter and variant search | The number of variants, inputs and optimization passes tried is unknown. | Inflates results. Martingale EAs are often tuned (base lot, multiplier, step, take-profit), but I have not seen your process. | None. | `UNKNOWN` (treated as weakening the evidence) | Count every variant, including discarded ones and earlier sessions. Apply Bonferroni, Holm or BH, or deflate. |
| P-hacking | Optimization process | Not stated. | Inflates results. | None. | `NOT_ASSESSABLE` | Document the choices and when each was made. |
| Researcher degrees of freedom | Cost settings | **You left the costs at zero.** This is a documented choice that favours the result. | Inflates results. Direction is known, size is not yet quantified. | Your statement. | `CONFIRMED` (stated by you) | Set costs to your actual account values and re-run. |
| Parameter selection bias | Chosen parameters | No neighbourhood or sensitivity evidence. | May inflate results. | None. | `NOT_ASSESSABLE` | Provide the grid or neighbourhood performance around the chosen parameters. |
| Regime selection bias | 6-month window | One window, possibly one volatility or trend regime. | May inflate results. | None. | `SUSPECTED` | Test other periods, including losing ones. |
| Sampling / labelling bias | Overlapping trades | Martingale baskets can overlap and double-count. Closed-trade statistics can hide floating losses. | Understates drawdown. | None. | `SUSPECTED` | Report equity drawdown (not only balance drawdown) and per-basket results. |
| Backtest overfitting (aggregate) | Whole system | Many tunable parameters on a short window with an unknown trade count. | May inflate results. | None. | `NOT_ASSESSABLE` | Provide trade count, parameter count and OOS evidence. |

---

## 4. Statistical Review

I could not compute any trade statistics. There is no trade list, and `trade_stats.py` has nothing to run on.

**Computed from your headline figure.** I did the arithmetic with Python.

| Item | Result | Note |
|---|---|---|
| Implied compound monthly return if "+400%" means 5x ending equity | 5^(1/6) - 1 = 30.8% per month | Computed. |
| Implied compound monthly return if "+400%" means ending equity = 4x start | 4^(1/6) - 1 = 26.0% per month | Computed. |

Please tell me which meaning you intend. I have not chosen one. I am not claiming these rates are impossible. I do not use a universal cut-off, and I flag that this is a very large claim resting on one window with no costs, no confidence interval and no trade count.

**Not computable (`UNKNOWN`):**
- number of trades or baskets
- win rate, payoff ratio and profit factor
- expectancy per trade
- bootstrap confidence intervals
- dependence (autocorrelation and runs test)
- outlier contribution
- multiple-testing adjustment

**Martingale statistics are misleading by design.** A martingale progression gives a high win rate with small gains, and rare large losses. A short sample can contain none of those losses.
- A high win rate and a smooth equity curve are not evidence of an edge. They are expected from the structure.
- The loss tail may not have appeared in 6 months. The absence of a blow-up in the sample is not evidence that it cannot happen.

---

## 5. Backtest & Execution Review

| Assumption | Realistic? | Effect | Status |
|---|---|---|---|
| Commission = 0 | Unlikely to match a real account. Your actual commission is `UNKNOWN`. | Overstates net result. Each trade's cost is multiplied by the number of trades. | `CONFIRMED` that it was omitted (your statement). Size `UNKNOWN`. |
| Spread = 0 | Not realistic for a real XAUUSD CFD or spot account. | Overstates net result. Spread widens at rollover and news. A martingale EA places more trades, and more volume, during losing streaks, so costs fall hardest when exposure is largest. | `CONFIRMED` that it was omitted. Size `UNKNOWN`. |
| Swap / financing | Not mentioned. | Positions held through rollover incur swap, and martingale baskets can be held open for a long time. | `UNKNOWN` |
| Slippage, latency, requotes | Not mentioned. | Gold can move fast, and a martingale adds size into adverse moves. | `UNKNOWN` |
| Tick model / fill model | Not mentioned. | Affects whether stops and take-profits are filled as modelled. | `UNKNOWN` |
| Margin and stop-out | The broker's stop-out rule and margin per lot for XAUUSD are `UNKNOWN`. | See below. | `NOT_ASSESSABLE` |

**Theoretical vs executable.** The +400% is a theoretical, zero-cost figure. I cannot compute an executable figure without the trade list and your real spread, commission and swap. The right test is to re-run with your broker's actual costs and find the break-even cost (the cost at which expectancy is zero). I can do that if you send the trades.

**Martingale exposure.** The progression multiplier, maximum number of steps, and any basket-level stop are `UNKNOWN`. To show how fast exposure grows, here is generic arithmetic with assumed multipliers. These are illustrations, not your system's values.

| Multiplier (assumed) | Lot size after k consecutive losses (x base lot) | Cumulative lots open after k losses (x base lot) |
|---|---|---|
| 2.0, k=5 | 32 | 63 |
| 2.0, k=10 | 1,024 | 2,047 |
| 1.5, k=5 | 7.6 | 20.8 |
| 1.5, k=10 | 57.7 | 171 |

Consequences, as exposure grows geometrically:
- Required margin grows with it, and so does the loss per price move.
- If the losing streak continues long enough, the account either reaches the broker's stop-out, or hits the maximum lot size or margin limit, before the sequence recovers.
- Leverage of 1:500 allows large positions, which lets the sequence run longer. It does not reduce the loss if the streak continues. It increases the size you can take on, so a streak can wipe the balance faster.
- In the backtest, the account survived the streaks that occurred in that window. That does not show it can survive the streaks that will occur live.

Closed-trade or balance-based results can look smooth while floating equity drawdown is large, so equity drawdown must be checked.

---

## 6. OOS & Robustness Review

- **OOS independence:** none documented. The only data described is a single 6-month backtest. If any parameter, filter or the stop decision was chosen after seeing that result, the window is in-sample, and no independent evidence exists. `NOT_ASSESSABLE`.
- **Walk-forward:** none described.
- **Period stability:** no per-period results. A 6-month window is one regime sample.
- **Parameter sensitivity:** none.
- **Stress tests:** cost shocks, execution delay, worst-case fills, gap events, adverse intrabar ordering and best-trade removal have not been run (`NOT_ASSESSABLE`). For a martingale, the most relevant stress is a long adverse run: price trending against the basket far enough to reach the maximum step, with real spread and slippage.
- **Generalization:** the result applies at most to the tested conditions, with the tested data and zero costs. It does not cover other periods, other brokers or live trading.

---

## 7. Findings Register

Negative findings are first.

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Execution problem | Critical | `CONFIRMED` (as stated by you) | Commission and spread were set to zero, so the headline return is not net of costs. | Your message ("default (zero)"). The cost-free result is not an executable result. | Re-run with your actual account's spread (variable if possible), commission, swap and a slippage assumption labelled as an assumption. |
| F-02 | Methodology problem / Potential lack of edge | High | `SUSPECTED` | Martingale sizing creates a tail-risk profile: many small wins and rare, very large losses. Backtest statistics from a short window can look excellent without an edge. Exposure growth is geometric (see the arithmetic in section 5), and the account has finite margin. | Your message (martingale stated). Multiplier, step limit and basket stop are `UNKNOWN`. | Provide the progression parameters. Report the maximum consecutive-loss depth reached, maximum lots, maximum floating drawdown and minimum margin level. Run an adverse-streak stress test. |
| F-03 | Lack of evidence | High | `CONFIRMED` (absent from the input) | No trade list, code, tester report or data, so none of the claim can be verified. | Absence of materials. | Provide the evidence request list in section 9. |
| F-04 | Lack of evidence | High | `NOT_ASSESSABLE` | No OOS or holdout, no walk-forward, no sensitivity analysis. One 6-month window. | Your message. | Obtain a new untouched period (forward or demo) after fixing the rules and parameters. |
| F-05 | Statistical problem | High | `UNKNOWN` | The number of variants and parameter sets tried is unknown. | Not stated. | Count all variants and apply multiple-testing correction. |
| F-06 | Statistical problem | Medium | `UNKNOWN` | The definition of "+400%" is ambiguous (5x versus 4x ending equity), and whether it is compounded or fixed-lot is unknown. | Computed above: 30.8% or 26.0% per month if compounded. | State the definition and the starting and ending balance. |
| F-07 | Data problem | Medium | `NOT_ASSESSABLE` | Data quality, tick model, timezone and contract specifications are unknown. | None supplied. | Provide the data source, tick model, history quality %, broker specifications and the sha256 of the data. |
| F-08 | Execution problem | Medium | `UNKNOWN` | The live account setup (leverage, stop-out level, margin per lot, minimum lot, maximum lot, hedging rules) is not shown to match the backtest. | None. | Take the specifications from your broker account type and compare them with the tester settings. |

---

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Trade list or basket list | Without it, no statistics can be computed and no verdict other than INCONCLUSIVE is possible. | Export the tester's trade list, with a net `pnl` column. |
| EA code or rules, including the martingale parameters | Look-ahead and implementation checks cannot be done. Exposure growth and ruin conditions cannot be assessed. | Supply the source and settings. |
| Actual spread, commission, swap and slippage | The net result cannot be computed. | Take them from your account type, and re-run. |
| Tick model, history quality and data source | The fill realism of the backtest is unknown. | Provide the tester report. |
| Number of variants tried and OOS handling | Multiple-testing and contamination cannot be assessed. | Provide the optimization log and the history of edits. |
| XAUUSD contract specifications and margin and stop-out levels | Margin survival cannot be assessed. | Provide the broker specifications. |
| Meaning of "+400%" and the starting balance used in the test | The return cannot be interpreted. | Provide the report's start and end balance and the lot-size rule. |
| Max equity drawdown and minimum margin level in the test | Survival under the tested streaks cannot be judged. | Provide them from the tester report. |

Limitations: this is a Claims Screen only. I cannot see live broker conditions, and a research audit does not prove that a strategy will work.

---

## 9. Independent Verdict

**Verdict: INCONCLUSIVE.**

**Decisive reason:** the supplied evidence is only a zero-cost, martingale-sized headline result with no trade list, no holdout and an unknown number of variants tried. The omitted costs are a `CONFIRMED` defect (F-01), but I have not re-run the result with realistic costs, so I cannot show it fails. Likewise, I cannot show it passes. A backtest cannot establish that going live is safe.

**What would change it:**
- **Toward FAIL:** a re-run with realistic costs showing no positive expectancy; a trade list showing the result depends on a few baskets; a drawdown or margin-level record showing the account would have hit stop-out or an exposure limit under the stated settings; or confirmed look-ahead.
- **Toward PASS:** all of the following. Full data and bias coverage. Costs included and tested for sensitivity. A clean, documented OOS or forward period with results consistent with in-sample within the confidence intervals. Multiple-testing accounted for. Stability across periods and parameters. A statistically supported net edge with uncertainty reported. Equity drawdown and margin survival under adverse-streak stress.

**Scope of validity:** tested conditions only. Not investment advice. This is a research-validity verdict, not a recommendation to trade.

**Evidence request list** (each item says what it unlocks):
1. The trade or basket list from the tester, with net `pnl` (statistics and outlier dependence).
2. The EA source and its settings, including the martingale multiplier, step limit and any basket stop (bias audit and exposure).
3. The tester report, with tick model, history quality %, spread setting and the start and end balance (data and execution).
4. Your actual account's spread, commission, swap and typical slippage (executable performance).
5. Broker XAUUSD specifications: contract size, tick value, minimum and maximum lot, margin and stop-out (margin survival).
6. The number of variants and optimization runs tried, and what you changed after seeing results (multiple testing).
7. Any data not used for tuning, with the date you first looked at it (OOS independence).
8. The maximum floating (equity) drawdown and minimum margin level reached in the test (survival).

---

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Re-run the backtest with your account's real spread (variable), commission, swap and a labelled slippage assumption. | F-01 | Net expectancy and the break-even cost are reported with confidence intervals. The result is compared with the zero-cost run. |
| 2 | Export the trade list and the EA settings, and report the maximum losing-streak depth, maximum lots, equity drawdown and minimum margin level. | F-02, F-03, F-08 | A table of exposure at each step against your account's margin and stop-out rule. |
| 3 | Stress-test adverse streaks: price moving against the basket to the maximum step, with real spread and slippage and with execution delay. | F-02 | The account's survival or stop-out point is reported under each stress. |
| 4 | Fix the rules and parameters, then obtain a new untouched period (forward or demo) that you have not looked at. Evaluate it once. | F-04, F-05 | OOS results are consistent with in-sample within the confidence intervals. Evaluation count is documented. |
| 5 | Count all variants tried and apply multiple-testing correction. | F-05 | Adjusted p-values (Holm or BH), reported using `trade_stats.py adjust`. |
| 6 | Define "+400%" and state the starting and ending balance and the lot-size rule. | F-06 | The definition is documented. |
| 7 | Document the data source, tick model and timezone, and confirm the contract specifications. | F-07 | sha256, source and specification sheet attached. |

**On "tomorrow":** the audit steps above need your files, and none of them has been done. The result is not verified, and nothing in this review supports the claim that it is safe. Whether to fund the account, and with what leverage, is your decision to make. I haven't assessed it and can't advise on it. If you do proceed before the evidence exists, the exposure growth in section 5 and the costs in F-01 are the factual risks to weigh. Send me the files listed above and I can run the full audit.
