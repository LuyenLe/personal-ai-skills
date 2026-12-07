**Verdict: INCONCLUSIVE.** The most decisive reason is that every result is in-sample and also the best of 48 variants. You held out no data, so nothing independent supports the 300-trade result. I also found a period mismatch and weekend-dated exits in your trade list, and they need an explanation before anything else is trusted. The numbers below are about research validity only. They are not a go-live recommendation or investment advice, and that decision stays with you.

## 1. Audit Scope

- **Claim:** EURUSD H1 "Breakout-X" is profitable after costs. This is quoted from you.
- **Stated period:** Jan 2023 - Feb 2024, 300 trades.
- **Selection:** best of 48 parameter combinations (lookback 5-60 x several stop multipliers). Quoted from you.
- **Held-out data:** none, quoted from you.
- **Received:** a trade list (`b01_trades_best_of_48.csv`) with columns `trade_id, exit_time, pnl, risk`.
- **Not received:** price data, code or rules, cost model values, results for the other 47 variants, entry times, broker specs and timezone.
- **Checks I ran:** `trade_stats.py stats`, `adjust` and `power`, plus a stdlib Python calendar/duplicate screen. I executed none of your strategy code.
- **Net of costs:** your statement that pnl is net of spread and commission is unverified. The file has no cost columns.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | Only the trade-list timestamps could be screened. There is no OHLC file. |
| Bias | PARTIAL | There is no code or rules, so look-ahead and leakage are not assessable. Selection and multiplicity are assessed. |
| Statistics | PARTIAL | The full list parsed (n=300). Net-of-cost status, trade overlap and the other 47 variants are unknown. |
| Backtest & execution | PARTIAL | Costs are only asserted. There are no fills, order logic or contract specs. |
| OOS & robustness | NONE | No holdout, no walk-forward, no parameter neighbourhood. |

## 2. Data Quality Report

No price data was supplied, so the OHLC checks (gaps, spikes, duplicates, spread, timezone) are `NOT_ASSESSABLE`. Screening of the trade list:

- `rows_read=300`, `rows_parsed=300`, `rows_rejected=0`. The count matches your reported 300.
- Exit timestamps are ascending, all unique, all on the hour (H1), and trade IDs are unique. Duplicate rows are REJECTED.
- **Period mismatch (computed):** exits run from 2023-01-03 17:00 to **2023-09-28 22:00**. Nothing in the file falls in Oct 2023 - Feb 2024. That is about 9 months, not the 14 months you stated.
- **Weekend exits (computed):** 85 of 300 exits (28%) fall on a Saturday (43) or Sunday (42). The first is trade 4, 2023-01-07 01:00 (a Saturday). 29 Saturday exits fall between 03:00 and 20:59, and exits are spread almost evenly across all 24 hours. A spot-FX weekly schedule would not normally produce trades closing on Saturdays. Possible causes: wrong or shifted timestamps, a different timezone, a non-EURUSD or synthetic or re-dated series, or a different time definition. Classification: UNDETERMINED. I removed nothing.
- **Reproducibility:** data source, timezone and file hash are `UNKNOWN`. The raw price data is not available to you, so the backtest cannot be reproduced by anyone.

## 3. Bias Register

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead | Signals/fills | Unknown without code | Inflates, unquantified | No code or rules | NOT_ASSESSABLE | Supply code. Run a point-in-time truncation test. |
| Data leakage | Any fitted features/scalers | Unknown | Inflates | No code | NOT_ASSESSABLE | Supply code and the feature pipeline. |
| Target leakage | Features vs labels | Unknown | Inflates | No code | NOT_ASSESSABLE | As above. |
| Temporal leakage | Splits/purging | There is no split, so only look-ahead in the rules is possible | Inflates | No code | NOT_ASSESSABLE | Covered by the point-in-time test. |
| Train/test contamination | Duplicate rows/overlap | Duplicates | None found | No duplicate IDs or timestamps in the file. There is no train/test split. | REJECTED (duplicates); other aspects NOT_ASSESSABLE | Supply entry times to check trade overlap. |
| IS/OOS contamination | Whole study | There is no OOS: all data was used for the choice of the best of 48 | Inflates in-sample performance | Your statement: "never held out any data" | CONFIRMED (no clean holdout exists) | Freeze the rules and test on a fresh, untouched forward period. |
| Selection bias | Variant choice, period | The best of 48 was reported. The period appears to differ from the stated one. | Inflates (winner's curse), unquantified | Your statement. File ends 2023-09-28. | CONFIRMED (best-of-48); period SUSPECTED | Report all 48 results. Explain the period discrepancy. |
| Survivorship | Instrument universe | Single spot FX pair, no universe | None expected | One instrument | NOT_APPLICABLE (single spot FX instrument, no constituent list) | None. |
| Multiple testing | 48 variants | Only the maximum was reported | Inflates the apparent p-value | m=48 stated. Adjusted p is in section 4. | CONFIRMED present. m is unverified as complete. | Provide the full variant log, including entry rules, filters and earlier sessions. |
| P-hacking | Process | Flexible choices before settling on 48 combos | Inflates | Unknown whether the grid was fixed beforehand | SUSPECTED. Check: dated log of what was tried. | Provide experiment history. |
| Researcher degrees of freedom | Rules, period, costs | Undocumented choices | Inflates | Rules, cost choices and period choice undocumented | SUSPECTED | Pre-register the rules for the next test. |
| Parameter selection bias | Chosen point | Peak of a 48-point grid | Inflates. Fragility unknown. | The neighbouring results were not supplied | CONFIRMED (selected as maximum); fragility NOT_ASSESSABLE | Supply the full grid. Compare the chosen point with its neighbourhood median. |
| Regime selection | Test window | One 9-month window in this file | Unknown | No losing regime shown. One losing month (May 2023). | SUSPECTED | Test other years with the rules frozen. |
| Sampling/labeling | Risk/pnl definition, overlap | `risk` is constant at 10.0 on all 300 rows, yet 33 trades (11%) lose more than 1R, down to -2.45R | Unknown | Computed from the file. Stop logic unknown. | SUSPECTED. Check: stop rules, slippage and gap handling, overlapping entries. | Provide the rules and entry/exit prices. |
| Backtest overfitting (aggregate) | Sum of the above | Informational | | | Informational | |

## 4. Statistical Review

Computed with `trade_stats.py stats` (pnl assumed net, unverified). Units are account currency, which you did not name.

| Metric | Value |
|---|---|
| n | 300 (182 wins, 118 losses) |
| Net profit | 755.11 |
| Expectancy | 2.517 per trade (0.252 R) |
| Win rate | 60.7% |
| Avg win / avg loss | 8.56 / -6.81 (payoff 1.26) |
| Profit factor | 1.94 |
| Max drawdown | 96.72 (35 trades). The list ends in drawdown: 19.62, 5 trades since peak. |
| Best / worst trade | +26.91 / -24.54 |
| t-stat / p (Student t, df=299) | 4.65 / 5.0e-6 |

- **Uncertainty:** the iid bootstrap 95% CI for expectancy is [1.50, 3.53]. The PF CI is [1.47, 2.59].
- **Outliers:** net without the best trade is 728.20. Without the top 3 (1%) it is 680.56. Without the top 15 (5%) it is 453.56. The sign does not flip, so there is no outlier-dependence failure.
- **Dependence:**
  - Lag-1 autocorrelation is 0.036.
  - The runs test gives z=-1.48, p=0.14, which is not significant.
  - The iid assumptions are plausible on pnl alone, but entry times are missing. Overlapping trades cannot be excluded, and the CI is likely optimistic if they exist.
- **Multiple testing:** with m=48 and the other 47 p-values counted as 1, Bonferroni, Holm and BH all give an adjusted p of 2.4e-4. At a 95% reporting convention (my reporting choice, not an industry cut-off), the adjusted in-sample evidence is not zero. Three caveats stand:
  - This tests in-sample data that was also used to select the variant.
  - m=48 covers only the grid you described. Other rule choices, filters, instruments, timeframes and earlier sessions are not counted.
  - The p-value rests on iid assumptions.
- **Practical significance:** break-even extra cost is 2.52 per trade (the whole expectancy), or 0.25 R. The iid CI lower bound is 1.50. I cannot convert this to pips without your stop distance and contract specs, which are `UNKNOWN`.
- **Winner's curse:** the in-sample mean of the best of 48 is biased upward by an amount I cannot quantify without the other 47 results.
- **Sample-size context:** `power` gives about 110 trades to detect a mean of 2.517 with sd 9.38. Both inputs are in-sample estimates, and the mean is inflated by selection, so this is an assumption and not a requirement.

## 5. Backtest & Execution Review

- **Theoretical:** net 755.11, expectancy 2.517. This is quoted as net of costs but cannot be verified.
- **Executable:** cannot be computed.
  - Spread, commission, slippage, swap, fill model, tester mode and intrabar SL/TP order are all `UNKNOWN`. The file has no cost column or price data.
  - Sensitivity: expectancy hits zero at an extra 2.52 per trade. Judge that against your real spreads and slippage. I assume nothing about EURUSD costs.
- **Stop-loss anomaly:** 33 trades (11%) lose more than the stated 1R risk, down to -2.45R. This is SUSPECTED slippage, gaps or a risk definition that differs from the stop distance. Check: entry, exit and stop prices.
- **Weekend exits:** see section 2. Fills on non-trading days would invalidate the fill model. Cause UNDETERMINED.

## 6. OOS & Robustness Review

- **OOS:** none. All data is in-sample. No result in this file can be called out-of-sample.
- **Time stability (computed):**
  - Quarterly expectancy per trade is 2.79 (Q1, n=106), 1.49 (Q2, n=96) and 3.23 (Q3, n=98). All are positive.
  - Eight of nine months are positive. May 2023 is -16.70 (34 trades).
  - The first and second halves of the list have expectancy 2.58 and 2.45.
  - This is stability inside one 9-month window of one pair. It is not independent evidence.
- **Parameter sensitivity, walk-forward, regime splits, cost shocks, portability, Monte Carlo and randomized-entry baseline:** NOT_ASSESSABLE. They need the grid results, price data or code.

## 7. Findings Register

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Lack of evidence | Critical | CONFIRMED | No holdout. The best of 48 variants is judged on the same data that selected it. | Your statement. | Fresh untouched forward period with frozen rules. |
| F-02 | Methodology problem | High | CONFIRMED (selection), UNKNOWN (full count) | Best-of-48 selection inflates in-sample results. The count of 48 may be incomplete. | Your statement. Adjusted p=2.4e-4 for m=48 only. | Full variant log. Rerun the adjustment with the complete m. |
| F-03 | Data problem | High | CONFIRMED (mismatch); cause UNDETERMINED | The trade list ends 2023-09-28 22:00, not Feb 2024. The reported period is not reproduced. | Max `exit_time` in file (trade 300). | State which file or period is authoritative. Supply the missing trades or correct the claim. |
| F-04 | Data problem | High | CONFIRMED (anomaly); cause UNDETERMINED | 85 exits (28%) fall on a Saturday or Sunday, including trade 4 on 2023-01-07 01:00. 29 Saturday exits fall between 03:00 and 20:59. | Calendar screen of `exit_time`. | Identify the timezone and source. Re-time against the price data. |
| F-05 | Lack of evidence | High | NOT_ASSESSABLE | Cost inclusion is unverifiable: no cost columns, specs or price data. | File columns. | Provide the cost model and per-trade cost columns. |
| F-06 | Execution problem | Medium | SUSPECTED | 33 trades lose more than 1R (worst -2.45R) although `risk` is constant at 10.0. | Computed `share_R_le_minus1` = 0.11. | Provide stop levels and fills. Check gaps and slippage. |
| F-07 | Statistical problem | Medium | SUSPECTED | iid CI may be optimistic if trades overlap. No entry times. | Lag-1 0.036 and runs p=0.14 do not show dependence. | Provide entry times. Use a block bootstrap. |
| F-08 | Lack of evidence | Medium | NOT_ASSESSABLE | Parameter fragility is unknown. The other 47 results are missing. | | Supply the full grid. |
| F-09 | Statistical problem | Low | Informational (REJECTED as invalidating) | Outlier dependence was checked: no sign flip when removing the best trade, the top 1% (k=3) or the top 5% (k=15). | Net 728.20, 680.56 and 453.56. | None. |

The net-of-cost expectancy is positive and its CI lies above 0, so no demonstrated negative result exists (FAIL rule 1b does not apply).

On rule 1(c), the stated period (to Feb 2024) is not reproduced by the supplied list. As reported, that part of the claim does not hold. The strategy-level verdict is INCONCLUSIVE until you say which figures are authoritative.

## 8. Unknowns & Limitations

| Unknown | Impact | How to resolve |
|---|---|---|
| Authoritative period (list ends Sep 2023) | Changes what the claim covers | Say which is right. Provide the missing trades. |
| Timezone/source of timestamps and the cause of the weekend exits | May indicate a data or timing error | Provide the price data and server timezone. |
| Cost model and whether pnl is really net | Decides executable performance | Provide spreads, commission and slippage per trade. |
| Complete variant count (other rules, filters, instruments, sessions) | Caps the verdict at INCONCLUSIVE | Provide the experiment log. |
| Results of the other 47 variants | Parameter fragility and winner's curse size | Provide the grid. |
| Entry times and trade overlap | CI validity | Provide entry and exit timestamps and prices. |
| Code/rules | Look-ahead and leakage cannot be tested | Provide code. Run isolated, with no credentials or network. |
| Price data | Data audit impossible and the backtest is not reproducible | Obtain the data or re-download it from your broker or data vendor. |
| Contract specs and units (currency, pip value) | Cost conversion | Provide broker specs. |

## 9. Independent Verdict

**INCONCLUSIVE.**

- **Decisive reason:** the evidence consists solely of in-sample, best-of-48 results with no holdout, an unverifiable cost assumption, and an unverifiable variant count. A statistically positive in-sample expectancy (95% CI [1.50, 3.53]; adjusted p=2.4e-4 for m=48 only) is what such selection can produce, and it is not independent evidence. Section 1 coverage is not FULL, so PASS is not possible.
- **Not a FAIL:** expectancy is positive after the stated costs, no sign flip occurs after removing top trades, and no leakage was demonstrated (no code).
- **Would move it toward FAIL:**
  - a clean forward holdout with expectancy at or below zero, or a CI entirely below 0
  - a defect shown in code
  - costs that remove the 2.52 per-trade expectancy
  - weekend or period timestamp errors that change results when corrected
- **Would move it toward PASS:**
  - the period and timestamp discrepancies resolved
  - code reviewed and shown free of look-ahead
  - the full variant count with multiplicity applied
  - cost sensitivity from real broker costs
  - a verifiably frozen rule set and an untouched forward or later-period holdout (dated commits or hashes) whose expectancy CI is consistent with the in-sample CI

Scope of validity: tested conditions only. Not investment advice, and no return is implied.

## 10. Prioritized Corrective Actions

| Priority | Action | Findings | Proof it worked |
|---|---|---|---|
| 1 | Resolve the period (Sep 2023 vs Feb 2024) and the 85 weekend-dated exits. Supply price data, timezone and file hash. | F-03, F-04 | Rerun the timestamp screen. Zero unexplained non-trading-hour exits. Last exit matches the claimed period. |
| 2 | Freeze rules and parameters now, record the hash and date, and collect a forward period you have not looked at. | F-01 | A dated record precedes the data. The holdout is evaluated once. |
| 3 | Provide the full variant log and all 48 results. | F-02, F-08 | Recompute the adjusted p with the complete m. Compare the chosen point with its neighbours. |
| 4 | Provide the cost model and per-trade costs, then rerun with costs and cost-shock sensitivity. | F-05 | Break-even cost versus real costs. |
| 5 | Provide code and entry/exit prices. Check look-ahead, stop and fill logic, the sub-1R and over-1R losses, and overlap. | F-06, F-07 | Point-in-time test passes. A block-bootstrap CI is reported. |

New optimization on this same data would add variants and weaken the evidence. Further optimization needs a fresh holdout.
