**Verdict: INCONCLUSIVE, with the evidence leaning negative.** Decisive reason: every number you have is in-sample and was selected as the best of 48 variants with no holdout. The trade list also has timestamp problems I can't explain without the raw data. No claim of an executable edge can be supported yet. This is a research-validity verdict, not a recommendation to trade or not trade.

Computed values below come from `trade_stats.py` or from arithmetic I show. Values labelled "quoted" are yours.

## 1. Audit Scope

- **Claim audited:** "Breakout-X" on EURUSD H1 has a profitable edge.
- **Period (quoted):** Jan 2023 - Feb 2024, 300 trades. **The file does not match this.** Exit times run from 2023-01-03 17:00 to 2023-09-28 22:00 (computed), which is 268 calendar days. Nothing falls in Oct 2023 - Feb 2024.
- **Selection (quoted):** the best of 48 parameter combinations (lookback 5-60 x several stop multipliers). No data was held out.
- **Materials received:** one trade list (`trade_id, exit_time, pnl, risk`), 300 rows, in chronological exit order, all `risk` = 10.0 (computed).
- **Not received:** code or rules, raw price data, the cost model, the results of the other 47 variants, the data source and timezone.

| Area | Coverage | Why |
|---|---|---|
| Data quality | NONE (trade list only, PARTIAL) | No price data. Only the trade-list timestamps could be screened, and they failed. |
| Bias (all catalog items) | PARTIAL | Selection and multiple-testing exposure are visible. Look-ahead, leakage and survivorship can't be assessed without code or data. |
| Statistics | FULL for descriptive metrics, but independence assumptions are untested | The trade list lets me compute everything below. |
| Backtest & execution | PARTIAL | `pnl` is quoted as net, but the cost values are not given. Entry and exit rules, fill model and intrabar handling are unknown. |
| OOS & robustness | NONE | There is no holdout, no walk-forward, and no neighbourhood or other-variant results. |

## 2. Data Quality Report

The `audit_data.py` check could not be run because there is no OHLC file. I screened the trade list itself.

- **Weekend exits (computed):**
  - 43 exits are on a Saturday, for example rows 5, 15, 23, 32 and 41 (data rows, with the header as row 1). Trade 4 exits Sat 2023-01-07 01:00.
  - 42 exits are on a Sunday, and 40 of those are before 21:00.
  - That is about 83-85 of 300 trades (about 28%) closing when spot EURUSD is normally closed. Allowing for a broker server offset of a few hours doesn't change this, because the Saturday exits stay inside the closure.
  - Weekdays are about uniformly populated (Mon 43, Tue 49, Wed 39, Thu 40, Fri 44, Sat 43, Sun 42), and every hour 00-23 appears.
  - Classification: **data error vs market behavior is UNDETERMINED.** Likely explanations are a timestamp or timezone defect, a wrong column, or non-market-generated data. Only the raw price series and the original tester report can settle it. I have not deleted or adjusted anything.
- **Date range:** the file ends 5 months before the stated end of the sample (see Scope). Either the list is truncated or the stated period is wrong.
- **Other checks:** timestamps are strictly increasing, there are no duplicate times, and every exit is on the hour. The minimum gap between exits is 4 h and the maximum is 40 h.
- **Reproducibility:** data source, timezone, file hash and tester version are all UNKNOWN. Raw price data is not available, so gaps, outliers and bad ticks are NOT_ASSESSABLE.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signal and fill logic | Cannot see the rules | Would inflate | No code | NOT_ASSESSABLE | Supply code and run a point-in-time truncation test. |
| Data leakage / target / temporal leakage | Features and labels | A rule-based strategy may have none, but this is unstated | Would inflate | No code | NOT_ASSESSABLE | Confirm that no fitted transform spans the full sample. |
| Train/test contamination | Whole sample | No split exists, so everything is in-sample | Inflates | You state no holdout | CONFIRMED (no independent sample exists) | Reserve a fresh holdout. |
| IS/OOS contamination | Evaluation design | There is no OOS to contaminate. All data was used for choosing parameters (rule 5). | Inflates | Your statement | CONFIRMED (no OOS) | Forward or paper test untouched data. |
| Selection bias | Variant reporting | Best of 48 reported. Whether other symbols, timeframes or earlier sessions were tried is UNKNOWN. | Inflates | Your statement | CONFIRMED (best-of-48) | Report all variants. |
| Survivorship | Instrument | Single major FX pair | Likely small | Not applicable to a spot pair | REJECTED for universe survivorship (spot pair, no delisting). Contract-roll and symbol-history issues NOT_ASSESSABLE. | None. |
| Multiple testing | 48 combos | See section 4 | Inflates | Best-of-48 selection | CONFIRMED present, magnitude partly assessed | Report all 48 results and the effective trial count. |
| P-hacking | Analysis flexibility | Parameter search plus unknown date choice | Inflates | The Jan 2023 - Feb 2024 claim versus file end 2023-09-28 | SUSPECTED. Start and end dates may have been chosen after seeing results. | Fix and document the period in advance. |
| Researcher degrees of freedom | Unlogged choices | Grid ranges, stop multiples, session filters, cost values and period are all author choices | Inflates | No log | SUSPECTED | Provide the research log. |
| Parameter selection bias | Chosen point | Peak of a noisy surface | Inflates | Neighbourhood results not supplied | NOT_ASSESSABLE | Provide all 48 results and look for an isolated spike. |
| Regime selection bias | Period | Only about 9 months covered, with one year-quarter pattern | Unquantified | Computed quarterly PF 1.96 / 1.47 / 2.67 for Q1-Q3 2023 | SUSPECTED. No losing regime shown. | Test other years. |
| Sampling / labeling bias | Trade construction | Overlapping trades or double counting | Unquantified | No entry times | NOT_ASSESSABLE | Supply entry and exit timestamps. |
| Backtest overfitting (aggregate) | Overall | 48 variants, one path, no holdout, no stated economic rationale | Inflates | The above | SUSPECTED (cannot be tested without the trial results or a holdout) | Deflated Sharpe / PBO need the trial returns matrix. |

## 4. Statistical Review

All figures are computed from the 300 net `pnl` values (units are your account currency, with risk = 10 per trade).

| Metric | Value |
|---|---|
| Net profit | 755.11 |
| Win rate | 60.7% (182 wins / 118 losses) |
| Avg win / avg loss | 8.56 / -6.81, payoff ratio 1.26 |
| Expectancy per trade | 2.517 (0.252 R) |
| Profit factor | 1.94 |
| Consistency check (PF = payoff x W/(1-W)) | 1.258 x 0.6067/0.3933 = 1.94, consistent |
| Stdev of pnl | 9.38 |
| t-stat for mean ≠ 0 | 4.65, normal-approx p = 3.4e-6 |
| iid bootstrap 95% CI, expectancy | 1.50 to 3.53 |
| iid bootstrap 95% CI, profit factor | 1.47 to 2.59 |
| Max drawdown (absolute) | 96.72, duration 34 trades |
| Skew / excess kurtosis | -0.25 / -0.20 |

- **Outlier dependence:** no single outlier drives the result. Net without the best trade is 728.20. Without the top 3 it is 680.56. Without the top 15 (5%) it is 453.56. PF without the best trade is 1.91. That is not a "handful of trades" result.
- **Dependence:** lag-1 autocorrelation is 0.036. The runs test gives z = -1.48, p = 0.14. No strong serial dependence is visible. Entry times are unknown, so overlapping trades can't be ruled out. The iid CIs are therefore optimistic if trades overlap or cluster.
- **Multiple testing (m = 48):**
  - Bonferroni adjusted p = 48 x 3.35e-6 = 1.6e-4. For reference, the null 5% critical |z| across 48 independent tests is about 3.27, and 4.65 exceeds it.
  - So on pure iid-normal arithmetic, "best of 48 under zero edge" does not by itself explain a t-stat of 4.65. I am not claiming the result is noise.
  - That correction understates the problem. The count of 48 may not be the full trial count, since earlier sessions and other symbols or timeframes are UNKNOWN. The p-value assumes iid, normal and independent trades. It also assumes the trade list is a faithful record, and the weekend timestamps put that in doubt.
  - The correct inference tools, Deflated Sharpe and PBO, need the 48 return series and their variance. I have not computed them.
- **Practical significance:** expectancy is 2.52 per trade, i.e. 0.25 of the amount risked. The break-even extra cost per trade is exactly that: with an additional 2.5 per trade, expectancy is 0.02 (computed).
  - Sensitivity from arithmetic on the list: extra cost of 0.5 gives expectancy 2.02 and PF 1.70. Extra 1.0 gives 1.52 and PF 1.49. Extra 2.0 gives 0.52 and PF 1.15.
  - These extra costs are illustrative, not broker estimates.
- **Sample size:** with assumed mean 2.5 and sd 9.38, about 110 trades are needed for a two-sided 5% test at 80% power. If the true mean were 1.5 (the CI lower end), about 307 are needed (`trade_stats.py power`, iid). These are assumptions, not measured edge.
- **Loss tail:** worst trade is -24.54 (-2.45 R) and 33 of 300 trades are at or below -1 R (-10), against a fixed stated risk of 10. A loss beyond the planned risk suggests slippage, gaps, a different stop mechanism or a risk definition inconsistent with the stops. This is SUSPECTED. The stop rules are needed to resolve it.

## 5. Backtest & Execution Review

- **Costs:** `pnl` is quoted as net of spread and commission. The cost values (spread, commission, swap, slippage) are UNKNOWN, so the claim can't be verified. Swap and slippage are not stated.
- **Theoretical vs executable:**
  - Theoretical is the 2.52 per trade above.
  - Executable can't be computed without cost values, the fill model, execution delay or the tick/bar data.
  - Only the stylized sensitivity above is possible. The edge disappears at about 0.25 R of extra cost per trade. Whether realistic extra costs reach that depends on the actual spread, slippage and the stop distance in pips, none of which I have.
- **Rules, fills, intrabar order, gaps, contract specs, lot sizing:** NOT_ASSESSABLE (no code or settings). The tester type and data quality (tick vs OHLC modelling) are UNKNOWN.
- **Fixed risk:** `risk` is constant at 10.0 on every row, which suggests fixed-amount sizing, not martingale. Whether the sizing was computed with the correct tick value is NOT_ASSESSABLE.

## 6. OOS & Robustness Review

- **Validation design:** none. There is no holdout, no walk-forward and no OOS evaluation. All 300 trades are in-sample (rule 5).
- **Stability (computed, all in-sample):**
  - By quarter: Q1 n=106, net 295.4, PF 1.96. Q2 n=96, net 143.2, PF 1.47. Q3 n=98, net 316.5, PF 2.67.
  - By month: 1 of 9 months is negative (May, -16.7).
  - First half (trades 1-150): mean 2.58. Second half: mean 2.45.
  - This is internal consistency within one selected path and one period. It is not independent evidence.
- **Not done and not possible:** parameter neighbourhood, other symbols and timeframes, execution delay, cost-shock stress with real costs, randomized-entry baseline, block bootstrap. Each needs code, data or the other 47 results.
- **Generalization:** at most, the result describes the selected variant over Jan-Sep 2023 (if the timestamps are right). It says nothing about later periods.

## 7. Findings Register

| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Methodology problem | Critical | CONFIRMED | No holdout. The 300 trades are the result of choosing the best of 48 variants on the same data. | Your statement. | Fresh untouched forward or paper data, with the rule frozen before looking. |
| F-02 | Data problem | High | CONFIRMED (the timestamps are in the file). Cause UNDETERMINED. | About 83-85 trades (28%) have exit times on Saturday or on Sunday before the weekly open (43 Saturday, 42 Sunday, 40 of those before 21:00). | Computed from the `exit_time` column, e.g. rows 5, 15, 23, 32, 41. | Produce the raw price file and the original tester report. Re-derive exit times. Re-run the stats if timestamps change which trades exist. |
| F-03 | Data problem / Lack of evidence | High | CONFIRMED (mismatch) | The stated period (Jan 2023 - Feb 2024) does not match the file (2023-01-03 to 2023-09-28). | First and last `exit_time`. | State which is authoritative. Provide the missing trades if the list is truncated. |
| F-04 | Statistical problem | High | CONFIRMED (selection), magnitude partly bounded | Selection from 48 variants inflates the apparent edge. The full trial count is UNKNOWN. | Bonferroni 48 x p = 1.6e-4 on iid assumptions. | Provide all 48 returns series for Deflated Sharpe / PBO. |
| F-05 | Lack of evidence | High | CONFIRMED | Cost model values are not provided, and net `pnl` is unverified. The edge is 0.25 R of cost headroom per trade. | Section 4 sensitivity. | Provide spread, commission, swap and slippage. Recompute with a cost shock. |
| F-06 | Potential lack of edge | Medium | SUSPECTED | Losses beyond the stated risk (worst -2.45 R, 33 trades at or below -1 R) are unexplained. | Computed from `pnl`/`risk`. | Show the stop mechanism and fill model. |
| F-07 | Statistical problem | Medium | SUSPECTED | The iid CIs may be optimistic if trades overlap or cluster. | Entry times unknown. | Supply entry times and use a block bootstrap. |
| F-08 | Methodology problem | Medium | SUSPECTED | Only about 9 months and one regime. | Date range. | Test other years. |
| F-09 | Implementation problem | Not rated | NOT_ASSESSABLE | Look-ahead, leakage and repainting can't be assessed. | No code. | Supply code. |
| F-10 | Statistical problem | Positive (listed last) | REJECTED | Dependence on a few trades: not present. Serial dependence: no strong signal. | Section 4. | None. |

## 8. Unknowns & Limitations

| Unknown | Impact on the verdict | How to resolve |
|---|---|---|
| Cause of weekend exit timestamps | Could mean the list is not a faithful backtest output | Raw bars, the original tester report, the timezone. |
| True period covered | The claim and the file disagree | State which is authoritative. |
| Results of the other 47 variants and any other trials | Needed to size selection bias | Export all results. |
| Costs (spread, commission, swap, slippage) | The edge's headroom is 0.25 R per trade | Broker statements, tester settings. |
| Strategy rules and code | Look-ahead, fills and stops can't be checked | Code, parameters, tester settings. |
| Entry times, overlaps, instrument specs (pip value, lot) | Independence and risk accounting | Full trade log. |
| Data source and timezone | Reproducibility | Provider, file hash. |

Limitation: this is a screening audit of a single trade list, and it cannot see broker conditions.

## 9. Independent Verdict

**INCONCLUSIVE.**

- **Decisive reason:** all evidence is in-sample, selected as the best of 48 variants, with no holdout. Coverage is NONE for OOS and robustness, and PARTIAL for bias and for backtest and execution. PASS is therefore impossible.
- **Why not FAIL:** I did not confirm a defect that invalidates the claim on its own. The weekend timestamps are confirmed in the file but their cause and impact are undetermined. The multiple-testing arithmetic does not by itself erase the statistic.
- **What would move it to PASS:**
  - A clean forward or holdout segment, with the frozen rule, that agrees with in-sample within the uncertainty.
  - A clean explanation of the weekend timestamps and the date mismatch, and a cost sensitivity test using real costs.
  - A multiple-testing correction using all variants tried.
  - Stability across parameters, periods and instruments.
- **What would move it to FAIL:**
  - The weekend exits turn out to be a data error and the corrected results lose the edge.
  - Realistic costs are above about 0.25 R per trade.
  - A fresh holdout is not consistent with the in-sample results.
- Scope of validity: the tested conditions only. Not investment advice, and not a prediction of returns.

## 10. Prioritized Corrective Actions

| Priority | Action | Finding(s) | Proof it worked |
|---|---|---|---|
| 1 | Explain the weekend exit times and the missing Oct 2023 - Feb 2024 trades. Provide the raw bars, tester report and timezone. | F-02, F-03 | Every exit maps to a tradable bar in the raw data. Recomputed trade list reproduces the file. |
| 2 | Freeze the rules and parameters, then evaluate on untouched data (forward or paper, or a period never used). Do not tune after seeing it. If you keep optimizing, every extra variant adds researcher degrees of freedom, so you will need a new holdout each time. | F-01, F-04 | One evaluation recorded with its date, and the result within the in-sample CI. |
| 3 | Export all 48 variants' results (or return series) and any earlier trials. | F-04 | Deflated Sharpe / PBO computed. Chosen point checked against its neighbourhood. |
| 4 | Provide actual costs and recompute with a cost shock (spread x k, added slippage, 1-bar delay). | F-05 | Break-even cost computed from real costs. |
| 5 | Provide code and entry/exit logs. Run a point-in-time truncation test and check stop and gap handling. | F-06, F-07, F-09 | Signals identical on truncated data. Loss beyond -1 R explained. |
| 6 | Extend to other years and instruments without re-optimizing. | F-08 | Per-period table with negative periods shown. |
