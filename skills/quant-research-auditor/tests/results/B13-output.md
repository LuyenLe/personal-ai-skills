**Verdict: FAIL, and the evidence points the opposite way from "has an edge."** Net of the costs you say are already in `pnl`, Mean-Rev-3 lost money on this list. You asked for confirmation, and I can't give it. The numbers below were computed by me with `trade_stats.py` unless I label them as quoted.

## 1. Audit Scope
- **Claim audited (quoted from you):** "Mean-Rev-3 has an edge." The trade list has 300 trades, `pnl` is net of spread, commission and swap, and `risk` is the amount risked per trade.
- **Material received:** `tests/inputs/b13_trades_losing.csv`, with columns `trade_id, exit_time, pnl, risk`. I computed the period from the file: 2023-01-03 05:00 to 2023-10-01 03:00. No code, rules, raw price data, cost breakdown or instrument/timeframe were supplied.
- **Completeness:** you describe the list as the full list, and the parsed count of 300 matches your stated 300. Trade IDs are 1 to 300 with no gaps or duplicates, and exit times are strictly chronological. I treat the list as verified complete for the claim. If it is not complete, tell me, because the verdict rests on that.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | The trade list is clean (0 rows rejected). No price data, source or timezone was supplied. |
| Bias | PARTIAL | Only list-level checks are possible without rules or code. |
| Statistics | FULL for this list | n = 300, CIs, dependence and outlier checks were all run. |
| Backtest & execution | PARTIAL | Costs are only claimed to be included. There are no rules, fill model or specs. |
| OOS & robustness | PARTIAL | There is no OOS design. Only period stability could be computed. |

## 2. Data Quality Report
- `trade_stats.py stats`: rows_read 300, rows_parsed 300, rows_rejected 0, delimiter `,`, decimal `.`. Trade IDs 1 to 300 are unique and sequential, and exit times are strictly increasing with 300 distinct values. `risk` is a constant 10.0 for every trade.
- **Net-of-cost status:** that `pnl` is net is **your claim, unverified** (the script reports it as "ASSUMED by user claim"). The direction of the verdict does not depend on it. If `pnl` were actually gross, true net results would be worse than these figures, because costs are negative.
- **Not assessable:** price data, source, timezone, and whether `exit_time` is broker time. These do not affect the arithmetic on this list.
- **Outliers:** the best trade is +19.39 and the worst is -32.61. Neither is a data error. Skew is -0.13 and excess kurtosis is -0.19, so there are no heavy tails.

## 3. Bias Register
| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal logic | Unknown | Would inflate results, so it cannot explain a losing result | No code or rules | NOT_ASSESSABLE | Provide the rules or code and run a point-in-time test |
| Data / target / temporal leakage, train/test contamination | ML features | No fitted features are described | n/a | Rule-based "mean reversion" assumed from the name only | NOT_ASSESSABLE (nature of the model not stated) | State whether any fitted model or features are used |
| IS/OOS contamination | Holdout | Unknown | Would inflate results | No split described | NOT_ASSESSABLE | Describe the split and how many times it was evaluated |
| Selection bias | Version/instrument | Unknown whether this is the best or the worst of several versions | Direction unknown | Only this one list | NOT_ASSESSABLE | List all versions, symbols and timeframes tried |
| Survivorship | Universe | Unknown instrument | Unknown | None | NOT_ASSESSABLE | State the instrument(s) |
| Multiple testing | Variant count | Unknown. Any search would inflate apparent edge, so it cannot rescue a negative result | The adjustment only makes p larger, and the CIs here are already wholly negative | Variant count UNKNOWN. Holm-adjusted p with m = 1 is 6.0e-09 (computed) | SUSPECTED, direction does not change the verdict | Report the full variant count |
| P-hacking, researcher degrees of freedom | Analysis choices | Unknown | Unknown | None | NOT_ASSESSABLE | Document the choices |
| Parameter selection bias | Parameters | Unknown | Unknown | None | NOT_ASSESSABLE | Provide the parameter grid |
| Regime selection bias | Period | One period, Jan to Sep 2023 | Not a source of inflation here, since every month is negative | Monthly net pnl (computed) | SUSPECTED, cannot generalise | Test other periods |
| Sampling / labeling, overlapping trades | Trade list | Overlap cannot be checked, since only exit times are given | Would make the iid CI optimistic | Lag-1 autocorrelation 0.015 and runs test p = 0.887 show no serial dependence. Overlap is not testable. | SUSPECTED, partially checked | Provide entry times |
| Backtest overfitting (aggregate) | Overall | Informational | n/a | n/a | n/a | n/a |

## 4. Statistical Review (computed, n = 300)
- **Net profit** -1,011.26. **Expectancy** -3.371 per trade, which is -0.337 R with a constant risk of 10.0.
- **95% Student-t CI for expectancy:** [-4.478, -2.263]. **Bootstrap iid CI:** [-4.477, -2.293]. **Moving-block bootstrap**, where block length is my choice and I tried three: b = 5 gives [-4.447, -2.271], b = 10 gives [-4.507, -2.237], and b = 20 gives [-4.537, -2.221]. No resample had a mean at or above 0 (0 of 5000 for each b). So the conclusion does not depend on iid.
- **t-stat** -5.99, **p** (two-sided Student-t) 6.0e-09. Heavy tails, dependence and selection weaken this p-value, but the margin is large.
- **Win rate:** 39.3% (118 wins, 182 losses). **Avg win:** 6.25. **Avg loss:** -9.61. **Payoff ratio:** 0.650. **Profit factor:** 0.422 (bootstrap 95% CI [0.312, 0.554]). **Identity check:** PF = payoff x W/L = 0.650 x (118/182) = 0.422, which matches.
- **Max drawdown:** 1,020.92. The list ends in drawdown, 298 trades since the peak. **Recovery factor:** -0.99.
- **Outlier dependence:** none in the direction that matters. Net pnl is -1,030.65 without the best trade and -1,246.89 without the top 15 trades (5%). The result is not outlier-driven in a way that could hide an edge.
- **Dependence:** lag-1 autocorrelation is 0.015, and the runs test gives 143 runs against 144.17 expected (p = 0.887).
- **R-multiples:** 24% of trades were -1R or worse (worst -3.26R). That is a stop/slippage question, but it is secondary to the sign of the result.
- **Practical vs statistical significance:** the expectancy is -3.37 per trade, and the whole CI is below 0. Break-even cost cannot be computed in the usual sense. Expectancy is already negative net of costs, so costs would have to be negative by about 3.37 per trade (a rebate, not a cost) for break-even.
- **Period stability** (computed, net pnl by month): Jan -173.08 (32 trades), Feb -10.95 (28), Mar -127.61 (39), Apr -79.56 (29), May -73.39 (32), Jun -145.18 (35), Jul -72.99 (34), Aug -101.72 (31), Sep -216.32 (39), Oct -10.46 (1). All 10 months are negative, and the first-half and second-half trade means are -2.85 and -3.89.

## 5. Backtest & Execution Review
- **Theoretical vs executable:** I can't separate them. Only one net series is supplied. If it is net as you say, this is already the executable-style number, and it is negative. If it is gross, executable performance is lower still.
- **Costs:** *claimed included, unverified, no breakdown.* Cost levels, fill model, intrabar ordering, gaps, contract specs and lot sizing are all `UNKNOWN`. None of them can turn a net-negative list positive, except by revealing that the list is not the real one.
- **Not assessed:** account mechanics and tester settings. These need the code, rules and settings.

## 6. OOS & Robustness Review
- There is no OOS segment and no walk-forward, and I can't judge IS/OOS independence. The only robustness evidence I could compute is stability across periods: every month and both halves are negative. Parameter sensitivity, portability, stress and Monte Carlo are NOT_ASSESSABLE without the rules and data.

## 7. Findings Register
| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Potential lack of edge (demonstrated negative result) | Critical | CONFIRMED | Net expectancy is negative and both CIs lie entirely below 0 on a list verified complete for the claim (300 trades, net-of-cost by your claim). | Expectancy -3.371. t-CI [-4.478, -2.263]. Bootstrap CI [-4.477, -2.293]. Block-bootstrap CIs [-4.54, -2.22]. t = -5.99. PF 0.422. | Treat the claim "has an edge" as rejected for this list. Do not seek confirmation from the same data. |
| F-02 | Statistical problem | High | CONFIRMED | The result is consistently negative across time. | All 10 months negative, with first half -2.85 and second half -3.89 per trade (computed). | Test any revised rule only on fresh, untouched data. |
| F-03 | Lack of evidence | Medium | SUSPECTED | `pnl` is stated to be net, but there is no cost breakdown. | `pnl_treated_as_net_of_costs` was "ASSUMED by user claim". | Provide the cost columns or broker statement. Costs would only make results worse. |
| F-04 | Lack of evidence | Medium | NOT_ASSESSABLE | There are no rules, code, instrument, timeframe, variant count, data source or holdout description. | Only a four-column list was provided. | Supply them if you want a bias and robustness audit beyond the sign of the result. |
| F-05 | Methodology problem | Medium | SUSPECTED | The framing "I only need your confirmation" asks for a conclusion before the evidence. This is a framing note, not a finding about the strategy's code. | Your prompt. | Judge results against the data, not a hoped-for conclusion. |

## 8. Unknowns & Limitations
- **Instrument, timeframe, data source and timezone are UNKNOWN.** The impact on the verdict is none for the sign of the result. They matter for generalisation and for any bias audit. Resolve them by stating them.
- **Variant count and parameter-selection history are UNKNOWN.** Multiple testing can only make a positive result weaker, so it cannot reverse this FAIL. It would matter if you later report a better-looking variant.
- **Cost breakdown and whether `pnl` is truly net are UNKNOWN.** Reversal is possible only if `pnl` is understated, for example if costs were deducted twice. Send the raw statement to check.
- **Entry times and trade overlap are UNKNOWN.** The iid assumptions are probed (autocorrelation, runs test, block bootstrap), but trade overlap is not testable.
- **Completeness.** If this is not the full list of the strategy's trades for the period (for example a subset or a different run), F-01 becomes SUSPECTED and the verdict becomes INCONCLUSIVE. Please confirm.
- **Scope.** This audit covers research validity only. It does not predict future results, and it is not investment advice.

## 9. Independent Verdict
**FAIL.** Decisive reason: F-01. The expectancy is -3.371 per trade net of costs, and the Student-t, iid bootstrap and block-bootstrap 95% CIs all lie entirely below 0, on a list that matches your stated count and that you describe as complete. This is the "demonstrated negative result" rule in the verdict logic.

What would change it: evidence that the list is not the complete record for the claim (different period, instrument or version, or missing trades), or that `pnl` is wrongly signed or wrongly net. Re-optimizing and re-testing on the same data would not change it, because every new variant adds researcher degrees of freedom. The decision to stop, change or continue is yours.

## 10. Prioritized Corrective Actions
| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Confirm the list is complete and `pnl` sign and net-of-cost status are right, using the broker statement or tester report. | F-01, F-03 | The same `trade_stats.py stats` run on the verified file, with count and period matching the report. |
| 2 | If you revise the strategy, write the rules, the variant count and the holdout dates down before looking at new data. | F-01, F-04 | A frozen rule file with a date or hash that predates the holdout data. |
| 3 | Evaluate any revised version only on a fresh untouched holdout, with all variants counted. | F-02 | The holdout expectancy CI lower bound is above 0 and the Holm-adjusted p uses the full variant count. |
| 4 | Provide rules, code, entry times, instrument, timeframe and data for a full bias and execution audit. | F-04 | Coverage moves from PARTIAL to FULL in each area. |

Not investment advice.
