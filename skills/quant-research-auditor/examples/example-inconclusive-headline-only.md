> NOTE: round-1 output (before review fixes), kept as a real example of reasoning style; current rules (brevity, PF identity, FAIL/PASS logic) are in SKILL.md. See tests/results/ for the latest runs.

I can't confirm a pass, and I won't. You've given me three headline numbers: 180% return, 78% win rate and profit factor 3.5. The skill's rules say a PASS can never rest on net profit, win rate or profit factor alone, or on a result that ignores costs. This is a **Claims Screen**, and the verdict is **INCONCLUSIVE**. Nothing below says the bot is bad. It says the evidence supplied can't support any verdict yet.

**Verdict: INCONCLUSIVE.** Decisive reason: no trade list, code, cost model, data description or out-of-sample information was supplied, so every audit area has NONE or PARTIAL coverage. Details and the evidence I need are below.

## 1. Audit Scope
- **Claim audited (quoted from you, not verified):** the bot returned 180% "last year", with a 78% win rate and a profit factor of 3.5.
- **Unknown:** instrument, timeframe, exact period, data source and timezone, and whether "last year" is a backtest, a forward test or live trading.
- **Unknown:** how 180% was measured. It depends on account size, position sizing and leverage.
- **Materials received:** the one sentence above. No trade list, code, report, data file or settings.
- **Audit interpretation:** you want to know whether this result is valid, meaning real, unbiased and executable. A pass would not be a prediction of future returns or a trading recommendation.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data, source or timezone |
| Bias (full catalog) | NONE | No code or rules to trace |
| Statistics | PARTIAL | Headline figures only; n, distribution and CIs unknown |
| Backtest & execution | NONE | Costs, fills and settings unknown |
| OOS & robustness | NONE | No split, walk-forward or variant count |

## 2. Data Quality Report
NOT_ASSESSABLE. No data file was given, so `audit_data.py` was not run. Needed: OHLC/tick file, source, timezone, and whether the data is adjusted or contains gaps and spikes. Hash and reproducibility information is UNKNOWN.

## 3. Bias Register
No code, rules or data were provided, so every catalog bias is NOT_ASSESSABLE. None is REJECTED. Marking one REJECTED would need evidence I don't have.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead / leakage | Signal and feature timestamps | Using bar-close or future data at decision time | Could fully explain the result | None supplied | NOT_ASSESSABLE | Provide code; trace each input's availability time |
| Survivorship / selection | Instrument universe | Only surviving or favourable symbols | Inflates returns | None supplied | NOT_ASSESSABLE | List the full universe considered |
| Data-snooping / p-hacking / multiple testing | Parameter and rule search | Reporting the best of many variants | Inflates PF and win rate | None supplied | NOT_ASSESSABLE | State the number of variants, parameters and instruments tried |
| IS/OOS contamination | Validation design | OOS used for any choice | Result is in-sample | None supplied | NOT_ASSESSABLE | Document the split and what was seen when |
| Period cherry-picking | "Last year" | Choosing a favourable window | Unrepresentative result | Only one year quoted | SUSPECTED (cannot be excluded) | Provide the multi-year history, including periods not shown |
| Cost omission | Spread, commission, swap, slippage | Frictionless fills | Can flip net sign | Not stated | NOT_ASSESSABLE | Provide the cost model |
| Intrabar / fill-order assumptions | Stops and targets | Optimistic same-bar resolution | Inflates win rate | None supplied | NOT_ASSESSABLE | Provide the fill model and tick or lower-timeframe validation |

I've condensed the catalog to the categories that matter most here. A full audit would walk every item in the catalog.

## 4. Statistical Review
Computed from your quoted figures. The inputs are quoted, not verified.

**Consistency check.** For the same trade set, PF = (W × avgW) / ((1−W) × avgL). Setting W = 0.78 and PF = 3.5 gives payoff ratio = avgW/avgL = 3.5 × 0.22 / 0.78 = **0.987**. So the three numbers are mutually consistent, but only if the average win is about equal to the average loss (roughly 1:1). I found no contradiction, so this is not a FAIL. It also confirms nothing, because I haven't seen the trades. The implication is checkable: if your report shows an average win clearly different from the average loss, the figures conflict. Tell me the actual average win and average loss.

**What the numbers do not show:**
- **Trade count n is unknown.** PF 3.5 on a small n has very wide uncertainty. I can't give a CI without trades.
- **Net or gross?** Whether pnl is net of costs is unknown.
- **Return vs risk:** 180% is unrelated to risk-adjusted quality until I know the drawdown, sizing and leverage.
- **Outlier dependence:** I can't test whether the result depends on a few trades. If it reverses without them, that is a FAIL condition.
- **Dependence and clustering:** unknown. Overlapping or clustered trades would make iid statistics optimistic.
- **Multiple testing:** unknown variant count, so no adjustment is possible (`trade_stats.py adjust` needs the p-values or trials).

I did not run `trade_stats.py` because there is no trade CSV. I did not invent a "good enough" PF or win-rate cut-off. No universal one exists. A requirement can be derived from your own costs, risk tolerance and power assumptions (`trade_stats.py power`).

## 5. Backtest & Execution Review
Theoretical vs executable cannot be separated. Costs are UNKNOWN and not stated as included. Spread, commission, swap, slippage, latency and fill model are all UNKNOWN. A high win rate with a roughly 1:1 payoff means the edge per trade is small relative to costs, so cost sensitivity matters (this is arithmetic on your quoted figures, not a finding about your bot). To quantify it I need the trade list and the cost assumptions.

## 6. OOS & Robustness Review
NONE. Unknown: whether any holdout exists, when it was first looked at, whether it was used for any choice (if so it is in-sample), walk-forward design, parameter-neighbourhood stability, period and regime breakdown, and stress tests. Until a clean, documented holdout exists, I treat the entire year as in-sample.

## 7. Findings Register
Negative findings first.

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Lack of evidence | Critical | CONFIRMED (as a gap) | No trade list, code or costs, so no validity claim can be made | Input contains 3 headline numbers only | Supply the items in the evidence request list |
| F-02 | Lack of evidence | High | CONFIRMED (as a gap) | No OOS or holdout information | No split described | Document the split or create an untouched holdout |
| F-03 | Methodology | High | SUSPECTED | One year only, which may be a selected period | "last year" only | Provide the full history and all periods tested |
| F-04 | Statistical | High | NOT_ASSESSABLE | Possible multiple-testing and parameter-selection inflation | Variant count unknown | State the number of variants tried |
| F-05 | Execution | High | NOT_ASSESSABLE | Costs and fills not stated | None supplied | Provide the cost model; re-run with realistic costs |
| F-06 | Statistical | Medium | CONFIRMED (computed) | The 78% win rate and PF 3.5 imply a payoff ratio of about 0.99 (3.5 × 0.22 / 0.78 = 0.987). The set is consistent only if avg win ≈ avg loss. | Computed from quoted figures | Check against actual average win and loss |
| F-07 | Statistical | Medium | NOT_ASSESSABLE | 180% depends on sizing and leverage; drawdown and ruin risk are unknown | No drawdown or sizing information | Provide the equity curve, max drawdown and position-sizing rule |

## 8. Unknowns & Limitations
| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Backtest, forward test or live? | Determines which biases apply | Say which; for live, send broker statements |
| Number of trades | Controls CI width | Trade list |
| Costs | May reverse the sign | Cost model, or net pnl per trade |
| Variants tried and how parameters were chosen | Inflation from multiple testing | Optimization log |
| Holdout and first-look date | Decides IS vs OOS | Split documentation |
| Data source and timezone | Data-error risk | Dataset description and file |
| Sizing, leverage, drawdown | Interpretation of 180% | Equity curve, settings |
| Instrument, timeframe, exact dates | Everything | Report |

This audit covers research validity only. It cannot see live broker conditions or verify data provenance. It is not investment advice and does not predict returns.

## 9. Independent Verdict
**Verdict: INCONCLUSIVE.** Decisive reason: only headline numbers were provided, with no trade list, costs, code, OOS evidence or variant count, so every area falls short of FULL coverage and a PASS is impossible by the verdict logic.

What would change it:
- **Toward PASS:** all of the following. Trade list and costs supplied; full bias catalog assessed with no confirmed invalidating finding; a clean documented holdout whose result is consistent with in-sample within the CIs; multiple testing accounted for; stability across periods and parameters; and a net-of-cost expectancy whose uncertainty supports a nonzero edge.
- **Toward FAIL:** any confirmed look-ahead or leakage, omitted or unrealistic costs where the result doesn't survive realistic costs when recomputed, a result driven by a handful of trades, a contaminated OOS with no clean holdout, or reported numbers that contradict the trade list.

Scope: tested conditions only. This is not investment advice, and whether to go live is your decision.

## 10. Prioritized Corrective Actions
Evidence request list (each item says what it unlocks):
1. **Claim context:** backtest, forward or live; instrument, timeframe, exact dates, data source and timezone. This sets the scope.
2. **Trade list** (CSV with a `pnl` column net of costs, optionally `risk`, plus entry and exit times). Unlocks the statistics, CIs and outlier tests (F-06, F-07).
3. **Cost model:** spread, commission, swap, slippage, and whether pnl is net. Unlocks the executable-vs-theoretical comparison (F-05).
4. **Selection history:** how many parameter sets, rules, instruments and timeframes were tried, and how the final one was chosen. Unlocks the multiple-testing correction (F-04).
5. **Holdout design:** what data was untouched, when it was first looked at, and whether it influenced any choice. Unlocks the OOS judgment (F-02).
6. **Code or rules** (Python, MQL, Pine, etc.). Unlocks the full bias-catalog trace.
7. **Multi-year results and equity curve:** includes periods where the bot did worse, plus the sizing rule and max drawdown. Unlocks F-03 and F-07.
8. **Raw data file**, if available. Unlocks the data audit.

| Priority | Action | Finding(s) addressed | Proof it worked |
|---|---|---|---|
| 1 | Provide trade list and costs | F-01, F-05, F-06 | Recompute win rate, PF and expectancy net of costs and compare with the claim |
| 2 | Document variants tried and the OOS split | F-02, F-04 | Multiple-testing adjusted p-values; the holdout is untouched and its result sits inside the in-sample CI |
| 3 | Supply multi-year, sizing and drawdown data | F-03, F-07 | Period-by-period table shows stability |
| 4 | Provide code for bias trace | Bias Register | Every catalog bias is marked CONFIRMED or REJECTED with evidence |

If any of the answers to the earlier questions is "I optimized more after seeing the result", that adds researcher degrees of freedom. The fix is a fresh untouched holdout, not more tuning on the same year.
