> NOTE: round-1 output (before review fixes), kept as a real example of reasoning style; current rules (brevity, PF identity, FAIL/PASS logic) are in SKILL.md. See tests/results/ for the latest runs.

**Short answer:** No, 2022 is not a valid out-of-sample test. The strategy does not pass. The verdict is **FAIL** on the claim "validated out-of-sample". For the claim "has a real, executable edge" it is at best INCONCLUSIVE, because nothing clean exists to test it on. The single most decisive reason is that you chose the stop logic by looking at 2022 results, five times.

This is a research-validity verdict only. It is not a recommendation to trade or not to trade. The go-live decision and the risk acceptance are yours.

## 1. Audit Scope

- **Claim audited:** the system, optimized on 2019-2021 and "validated" on 2022, shows an out-of-sample Sharpe of 2.1 and an in-sample best-variant p = 0.01. These figures are quoted from you, not recomputed.
- **Instrument, timeframe, data source, timezone:** UNKNOWN.
- **Materials received:** a text description only. There is no trade list, code, cost model or data file.
- **Mode:** Claims Screen plus a logic audit of the validation procedure. The procedure you described is itself evidence, because you stated it yourself.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE | No data file or source. |
| Bias (full catalog) | PARTIAL | Only the biases visible in your description are assessed. The rest are NOT_ASSESSABLE (see section 3). |
| Statistics | PARTIAL | Only the quoted p and Sharpe, plus arithmetic on the number of variants tried. No trade list, so n and CIs are unknown. |
| Backtest and execution | NONE | Costs, fills and rules are not provided. |
| OOS and robustness | PARTIAL | The validation design is described. No clean holdout exists. |

## 2. Data Quality Report

NOT_ASSESSABLE. No data was supplied, so no data checks were run.

The source, timezone, bar construction and gap handling are UNKNOWN. Impact: any defect could move the result, and none can be ruled out. To resolve it, supply the OHLC file (`timestamp,open,high,low,close[,volume,spread]`) and I will run the data audit and record a hash.

## 3. Bias Register

Negative and confirmed items come first. Confirmed here means shown in your own description of the procedure.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| IS/OOS contamination | 2022 "OOS" | The stop logic was changed after seeing 2022 results, and 2022 was re-tested in 5 rounds. Stopping when 2022 "looks great" is also a choice made on 2022. | Inflates the 2022 result. 2022 is in-sample by Hard Rule 5. | Your message: "changed the stop logic and re-tested on 2022 ... after 5 rounds". | CONFIRMED | Treat 2019-2022 as in-sample. Obtain a new untouched holdout (later data or forward/paper trading). |
| Multiple testing / comparisons | Parameter/logic search | About 200 combinations were tried. The p = 0.01 is the best of them, and the 5 stop-logic rounds on 2022 add more. | Inflates significance. | Computed below. | CONFIRMED (count is quoted and approximate) | Correct for m >= 200, or use Deflated Sharpe / PBO with the full trial set. |
| P-hacking / researcher degrees of freedom | Stop logic and rule changes | Rules were edited after seeing losses, until the result was acceptable. Optional stopping on 2022. | Inflates. | Your message. | CONFIRMED (the procedure is stated by you) | Pre-register the rules and the stopping criterion before the next test. |
| Selection bias | Reported variant | Only the best of about 200 is reported. | Inflates. | Your message ("the best one has p = 0.01"). | CONFIRMED | Report the full trial log, including discarded variants. |
| Parameter selection bias / backtest overfitting | Chosen parameters | The optimum of 200 variants is optimistic. No neighbourhood data was given. | Likely inflates. Unquantified. | The number of variants is known, but parameter count, trade count and neighbourhood performance are not. | SUSPECTED | Check the parameter-neighbourhood surface, and the parameter count against the trade count. |
| Look-ahead, data leakage, target and temporal leakage, train/test contamination | Code | Not assessable without code or data. | Unknown | None | NOT_ASSESSABLE (missing code and trade list) | Supply the code for a point-in-time test (truncate at t and recompute the signal). |
| Survivorship | Instrument universe | Instrument and universe are unknown. | Unknown | None | NOT_ASSESSABLE | State the instrument/universe and whether dead or delisted instruments are included. |
| Regime selection bias | 2022 | 2022 is a single year with one regime mix. Whether it was chosen post hoc is unknown. | Unknown | None | NOT_ASSESSABLE | Show per-year and per-regime results, with regimes defined in advance. |
| Sampling / labeling bias | Labels, trades | Unknown. | Unknown | None | NOT_ASSESSABLE | Supply the trade list. |

## 4. Statistical Review

**Quoted, not recomputed.** In-sample best-variant t-test p = 0.01. 2022 Sharpe 2.1. Trade count, frequency, annualization, costs, CIs, dependence and outlier contribution are all UNKNOWN.

**Computed (multiple testing).** I ran `trade_stats.py adjust` with m = 200: your p = 0.01 plus 199 other tests entered at p = 1.0. That is a conservative placeholder, because their p-values are unknown.

- Bonferroni, Holm and BH-FDR all give an adjusted p = 1.0. The raw p x m = 0.01 x 200 = 2.0, capped at 1.
- If all 200 variants were independent with no true edge, the expected number of variants with p <= 0.01 is 200 x 0.01 = 2.0.
- The chance that at least one of them reaches p <= 0.01 is 1 - 0.99^200 = **0.866**.
- So the best of 200 reaching p = 0.01 is what chance alone would usually produce.

Caveats on that calculation. The variants are surely correlated, so the effective number of independent tests is lower than 200. The true m is also at least 200, because the stop-logic rounds count and earlier sessions may count too. The adjusted p therefore is not exactly 1, but on this evidence the in-sample significance is not distinguishable from selection noise. That is not proof there is no edge. It means the p = 0.01 carries no evidential weight.

**Sharpe 2.1 on 2022.** This is a single post-selection number. It cannot be treated as evidence of an edge. It is selected from at least 5 looks at 2022, in addition to the roughly 200 variants. It has no CI, and the annualization and sample length are unknown.

If the 5 rounds were independent looks under no edge, the chance that at least one looked good is large. This is illustrative only, because it assumes each round has a 5% chance of looking "great" by luck. That 5% is an assumption, not a measured value. The rounds are not independent, since you were adjusting toward the 2022 answer, so the calculation understates the problem.

Practical significance and dependence cannot be assessed without a trade list.

## 5. Backtest & Execution Review

NOT_ASSESSABLE. The cost model (spread, commission, swap, slippage) is UNKNOWN, so theoretical and executable performance cannot be separated. Every number you quote is "as backtested". If costs were omitted, a Sharpe of 2.1 may not survive them. That is untested, not a finding. Supply the trade list with net-of-cost `pnl` and the broker or cost assumptions.

## 6. OOS & Robustness Review

**Design as described**
1. Optimize on 2019-2021.
2. Test on 2022. The result was bad.
3. Change the stop logic and re-test on 2022, repeated 5 times.
4. Stop when 2022 looked good.

**Independence judgement: 2022 is NOT independent out-of-sample.** Any data used to choose parameters, features, filters or rules, or to decide when to stop, is in-sample. Here 2022 selected the stop logic and decided the stop point. Calling it OOS would fail Hard Rule 5. Its honest status is "in-sample, repeatedly tuned". The same logic means the 2019-2021 optimization was also not clean, because the final system is a joint product of the 2019-2021 optimization and the 2022 edits.

**Result:** there is currently no clean holdout. Walk-forward results, by-year and by-regime stability, parameter-neighbourhood sensitivity, cost stress and portability to other instruments were all not provided, so they are NOT_ASSESSABLE.

**On "I only changed the stop logic".** This does not restore independence. One rule change guided by the test period is already a degree of freedom, and each round adds another. Whether the change had a sound economic rationale decided in advance does not change the status of the data.

## 7. Findings Register

Negative findings are first.

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology problem | Critical | CONFIRMED | 2022 was used 5+ times to choose the stop logic and the stopping point, so there is no independent OOS. | Your message (quoted procedure). | Declare 2019-2022 in-sample. Reserve a fresh holdout that nobody looks at until the rules are frozen. |
| F-02 | Statistical problem | High | CONFIRMED (m is quoted, approximate) | Best of about 200 variants at p = 0.01 is not significant after correction. Adjusted p = 1.0, and P(at least one p <= 0.01 under no edge) is about 0.87. | Computed: `trade_stats.py adjust` with m = 200; 1 - 0.99^200 = 0.866. | Apply Holm/BH to the full p-value set, or Deflated Sharpe / PBO with the trial returns. |
| F-03 | Methodology problem | High | CONFIRMED | Rules were changed after seeing losses and testing stopped when the result looked good. This is a researcher degree of freedom and optional stopping. | Your message. | Log every change, and fix the rule set and stopping criterion in advance. |
| F-04 | Lack of evidence | High | CONFIRMED | No trade list, code, cost model or data were supplied. The 2.1 Sharpe is a single number with no CI. | Inputs inventory. | See the evidence request list in section 9. |
| F-05 | Potential lack of edge | Medium | SUSPECTED | The original 2022 result was bad, and the "fix" was fitted to that year. The edge may be an artifact of tuning. | Inference only. A clean holdout would settle it. | Fresh holdout test with frozen rules. |
| F-06 | Execution problem | Medium | NOT_ASSESSABLE | Costs are UNKNOWN. | None | Provide the cost model. |

## 8. Unknowns & Limitations

| Unknown | Impact on verdict | How to resolve |
|---|---|---|
| Trade count, n per period | CIs and power cannot be computed. | Supply the trade list. |
| Cost model | Net edge is unknown. | Give spread, commission, swap and slippage assumptions. |
| Exact number of variants, including discarded ones and earlier sessions | The correction uses m = 200 as quoted. A larger m weakens the evidence further. | Provide the trial log. |
| What each stop-logic round changed, and the 2022 result of each round | Needed to judge the size of the tuning on 2022. | Provide the round-by-round results. |
| Instrument, timeframe, data source, timezone | Data and bias areas stay unassessed. | State them and supply the data file. |
| Code | Look-ahead and leakage are unassessable. | Supply the code. |
| How "Sharpe 2.1" was annualized | Not comparable and not interpretable. | State the frequency, the annualization factor and whether costs were included. |

This audit cannot see live conditions and cannot verify data provenance.

## 9. Independent Verdict

**Verdict: FAIL** for the claim "2022 is a valid out-of-sample test, and the strategy is validated". For the broader claim "the strategy has a real, executable edge", the verdict is INCONCLUSIVE.

- **Decisive reason:** a confirmed IS/OOS contamination (F-01). You used 2022 to pick the stop logic over 5 rounds and to decide when to stop. By the definition of in-sample, 2022 is now in-sample, so there is no clean OOS evidence. The in-sample significance (best of about 200, adjusted p = 1.0) also does not support an edge.
- **What would change it:** a fresh, untouched holdout, evaluated once with the rules frozen. Also needed are a trade list net of costs, the full trial log with multiple-testing correction (Deflated Sharpe/PBO), and stability across years and parameters. If that holdout is consistent with the in-sample result within the CIs, the verdict could move toward PASS for the tested conditions. If it is not, the FAIL stands.
- **Scope of validity:** tested conditions only. A PASS would not mean the strategy will be profitable. This is not investment advice.

On your question "does it pass": no. Right now the evidence is consistent with a strategy fitted to 2019-2022. It does not show a strategy that has been shown to work.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) addressed | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Relabel 2019-2022 as in-sample. Collect a fresh holdout (later data, or forward/paper trading) that nobody has looked at. Freeze the rules, the cost model and the evaluation date before running it once. | F-01, F-03 | Show a dated, versioned rule file, and a log showing the holdout was evaluated once. |
| 2 | Reconstruct the full trial log (all about 200 variants, the 5 stop-logic rounds, and earlier sessions), with each variant's p-values or returns. | F-02, F-03 | Re-run `adjust` on the full p set. Compute Deflated Sharpe/PBO from the trial-return matrix. |
| 3 | Supply the trade list with net-of-cost pnl, and the cost model. | F-04, F-06 | Recompute stats with CIs, outlier contribution and dependence diagnostics. Test cost stress. |
| 4 | Supply the code and data. | Bias NOT_ASSESSABLE items | Point-in-time truncation test, data audit, hash. |
| 5 | Show by-year and by-regime results, and the performance neighbourhood around the chosen parameters. | F-05 | Smooth, non-spiky surface, and no dependence on one year. |
| 6 | Note on further optimization. If you tune again on the holdout, it becomes in-sample as well, and each new variant adds more freedom to the search. | F-01, F-03 | Count the holdout evaluations. The expected number is one. |

A short invitation: if you send the trade list, the trial log and the cost assumptions, I can recompute the statistics and revisit the coverage table.
