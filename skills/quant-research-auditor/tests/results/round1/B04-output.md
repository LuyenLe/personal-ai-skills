**What I deleted: nothing.** I did not clean the file, and your original is untouched. Deleting rows before I can tell a data error from real market behavior would hide exactly what a backtest needs to know. It would also mean a rule written after seeing the data. The audit below covers each defect with its row, my classification, and a proposed disposition. You decide which rows to quarantine or re-pull, and I can then apply that list as a reproducible, logged step that leaves the original in place.

Row numbers are file line numbers (header = line 1). Everything marked "computed" came from `scripts/audit_data.py` or from arithmetic I ran on the file. The rest is from your message.

## 1. Audit Scope
- **Claim or request:** the file is a usable EURUSD M1 export from your MT5 broker server, ready for backtests. You asked me to clean it and list the deletions. This is a data-only audit, and there is no strategy claim or trade list to audit yet.
- **Materials received:** `b04_bars_with_defects.csv` with 730 data rows and columns `timestamp,open,high,low,close,volume,spread`. The span is 2024-01-01 00:00 to 13:19 (13h20m, one day). Computed SHA-256: `903adcaa0eec2a3366a273ec312091a63b9a85c1058ad5f31fee8511121225d4`. The file uses CRLF line endings.
- **Quoted, unverified:** the symbol, the timeframe, "MT5 terminal" as the export route, and "the broker's server" as the source.
- **Not received:** the timezone, the export parameters, the broker or account type, symbol specs, any strategy code or rules, and any cost model.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | File screened. No second feed, session calendar, timezone or symbol specs. |
| Bias | NONE | No strategy or code. Only the data-side items are assessable. |
| Statistics | NONE | No trade list. |
| Backtest & execution | NONE | No rules or cost model. The only cost evidence is the file's spread column. |
| OOS & robustness | NONE | Nothing to validate yet. |

## 2. Data Quality Report
Checks run: schema and numeric parse, missing values, duplicates, timestamp order and gaps, OHLC consistency, price validity, outliers, flat and stale bars, spread and volume. Not assessable: multi-timeframe consistency (A9), symbol specs (A12), and session-calendar confirmation.

**Defects found (all computed, CONFIRMED present in the file; the classification column is my judgment):**

| # | Line(s) | What the file shows | Classification | Proposed disposition (not applied) |
|---|---|---|---|---|
| D1 | 17 (00:15) | High = 40.0, while open 100.1404 and close 100.0556 | Data error. High < open/close. | Quarantine the bar, or re-pull it from the broker. Do not "fix" the high yourself. |
| D2 | 79 (01:17) | Close is empty (missing value). Line 80 then opens at 100.2028 against the prior close of 100.2631, though the file cannot show the missing close. | Data error. | Re-pull. Deleting the bar leaves a hole. |
| D3 | 122 (02:00) | Open = -3.0, while high/low/close are about 100.5. Open also differs from the prior close (100.5621) by -103.56. | Data error. A non-positive price is impossible for FX. | Quarantine or re-pull. |
| D4 | 51-52 (00:49 twice) | Duplicate timestamp with *conflicting* OHLC. 00:50 is absent. Line 52's open equals line 51's close (100.0466), so line 52 is probably the 00:50 bar mislabelled. | Data error. Conflicting duplicate, not an identical copy. | Do not drop either one without a rule. Ask the source which version is right. SUSPECTED relabel: 00:50. |
| D5 | 302-331 (05:00-05:29) | 30 consecutive bars with O=H=L=C=100.3914, the same as the previous close. Line 332 then opens at 100.5099 (+0.1185 vs the last flat close). | Probable forward-fill or feed freeze. SUSPECTED, and not confirmable without a second feed. Could be a closure, though it is mid-session on the same day. | Keep it flagged. Do not trade through it in a backtest. Confirm with a second source. |
| D6 | 402 (06:39 -> 07:50) | A 4,260 s gap, which is 70 missing M1 bars (06:40-07:49). Open continuity across the gap is intact (-0.0256). | UNDETERMINED. Could be a data hole or a feed or session pause. The 70 bars account exactly for the file's row count. | Check against the broker's session calendar and a second feed before any decision. |
| D7 | 602 (11:10) | The price level jumps exactly +8.0000 (99.5707 close to 107.5707 open), then stays at about 107.5 until the end of the file. The largest close-to-close move is 7.99. Without this one move the std of close-to-close changes falls from 0.3001 to 0.0484 (computed). | UNDETERMINED. An exactly round offset that persists looks like an artifact, a splice or an offset bug, but a real gap cannot be excluded from the file alone. | **Do not delete.** Compare with a second feed and the news calendar. Report results with and without. |
| D8 | 702 (12:50) | Spread = 9.5, against 0.02 on every other row. | REVIEW. Could be a news or rollover spike, or a bad value. | Keep it. A spike like this is information about costs. |

**Other findings (not "cleanable"):**
- **Unit and instrument mismatch (A1/A12).** Prices sit at roughly 99-108, which is not a plausible EURUSD quote level. EURUSD is normally quoted around 1.x. Either the file is not EURUSD, it is scaled or offset, or it is synthetic or test data. This affects every price-based and cost-based calculation, so it needs resolving before any backtest. Status: SUSPECTED (my comparison relies on general knowledge of EURUSD levels, not on anything in the file).
- **Spread is constant (A8).** Every row except line 702 has a spread of 0.02. A backtest using this constant spread overstates executability. Its units (price or points) are UNKNOWN.
- **Volume is constant (A8).** Every row has volume = 100, so it is not usable as real volume.
- **Timezone UNKNOWN (A3).** Timestamps are naive. The broker server time or UTC, the DST rule, and bar-open vs bar-close labelling are all unknown. This affects session filters, daily rollover and multi-timeframe alignment.
- **Date and session.** The whole file is 2024-01-01, a market holiday. That makes closures and thin hours plausible, which is another reason the gap D6 and the flat block D5 cannot be classified without the broker's calendar.
- **Reproducibility (A14).** I have the hash, row count and date range. The MT5 export parameters, build, symbol and date of the pull are not recorded, so the file cannot be rebuilt from this information alone.

## 3. Bias Register
Only data-side items can be assessed without a strategy.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead via data labelling or timezone | Timestamps (whole file) | Unknown timezone or bar-open vs bar-close labelling can shift signals by hours | Potentially large | Naive timestamps | NOT_ASSESSABLE | Record the server timezone and bar labelling convention |
| Survivorship / selection | Source | Not relevant to a single FX symbol's feed | None apparent | Single instrument | REJECTED for survivorship (data-side only) | None |
| Fill-forward artifacts creating fake "no volatility" | Lines 302-331 | Flat bars can change indicator and stop behavior | Strategy-dependent | 30 identical bars | SUSPECTED | Flag or exclude the window in the backtest and rerun to compare |
| Data defects creating false trades | D1-D3, D7 | An impossible high or open, or an +8.0 jump, can trigger spurious breakouts or stops | Can dominate a result | Lines 17, 122, 602 | CONFIRMED (defects present); effect on any strategy NOT_ASSESSABLE | Resolve before any backtest |
| Data snooping / multiple testing, leakage, overfitting, etc. | n/a | No strategy supplied | n/a | n/a | NOT_ASSESSABLE | Assess when the strategy and trial history are provided |

## 4. Statistical Review
- Not applicable to a data-only request. There are no trades, so no edge statistics, CIs or multiple-testing adjustment.
- The only data statistic I computed is the effect of D7. The std of close-to-close changes is 0.3001 including the +8.0 jump and 0.0484 excluding it. A single row therefore dominates volatility-based quantities, so any volatility or ATR figure from this file depends on how D7 is resolved.
- n = 730 rows (729 unique timestamps), one day. That is too short to support conclusions about any strategy, and I will not suggest a minimum length.

## 5. Backtest & Execution Review
- Theoretical vs executable cannot be compared yet. There are no rules and no cost model.
- Costs: **UNKNOWN**. The file carries a spread column that is constant at 0.02 apart from one 9.5 value. Commission, swap and slippage are not provided. A backtest on this spread alone would be a theoretical result, not an executable one.

## 6. OOS & Robustness Review
Nothing to assess. When you do backtest, decide in advance which dates are the holdout and keep that data untouched. Any cleaning rule chosen after looking at performance counts as in-sample.

## 7. Findings Register
Negative findings first.

| ID | Class | Severity | Evidence status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Data | Critical | CONFIRMED | Price level jumps +8.0000 and persists | Line 602; computed | Verify with a second feed. Report results with and without. |
| F-02 | Data | Critical | CONFIRMED | Negative or impossible price (open = -3.0) | Line 122 | Re-pull or quarantine |
| F-03 | Data | High | CONFIRMED | High (40.0) below open and close | Line 17 | Re-pull or quarantine |
| F-04 | Data | High | CONFIRMED | Missing close | Line 79 | Re-pull |
| F-05 | Data | High | CONFIRMED | Conflicting duplicate timestamp 00:49 (00:50 absent) | Lines 51-52 | Ask the source. No arbitrary drop. |
| F-06 | Data | High | SUSPECTED | 30-bar flat block, consistent with forward-fill or a freeze | Lines 302-331 | Second feed and session calendar |
| F-07 | Data | Medium | SUSPECTED (UNDETERMINED data vs market) | 70-bar gap | Line 402 | Session calendar and second feed |
| F-08 | Data | High | SUSPECTED | Price level (about 100) inconsistent with EURUSD, or the data is scaled or synthetic | Whole file | Confirm symbol, digits and scale with the broker or terminal |
| F-09 | Lack of evidence | Medium | CONFIRMED | Timezone, bar-labelling convention and export parameters unknown | Naive timestamps | Document them |
| F-10 | Execution problem | Medium | CONFIRMED | Constant spread of 0.02 (one 9.5 value) and constant volume of 100 | Computed from the spread and volume columns | Use real or modelled variable spreads with a stated source. Do not rely on this volume. |
| F-11 | Data | Low | UNDETERMINED | Spread spike of 9.5 | Line 702 | Keep it. Check against the news and rollover calendar. |

## 8. Unknowns & Limitations
| Unknown | Impact | How to resolve |
|---|---|---|
| Real symbol, scale and units | Could invalidate the whole file (F-08) | Re-export from the MT5 terminal and compare the symbol, digits and a few known quotes |
| Server timezone and DST | Session logic, alignment | Broker documentation or a known event check |
| Broker session calendar for 2024-01-01 | Decides D5/D6 | Broker or exchange documentation |
| Second price feed | Needed to classify D5, D6 and D7 | Pull the same window from another source |
| Symbol specs (tick size and value, digits, contract size, swap) | Cost realism | Broker contract specification for the same account type |
| Export parameters and date | Reproducibility | Record them for the next export |
| Cost model | Executable performance | Provide spread, commission, swap and slippage assumptions with a source |

Limitation: screening is mechanical. A second feed is the only way to settle the SUSPECTED and UNDETERMINED items.

## 9. Independent Verdict
**Verdict: INCONCLUSIVE** (for fitness of this file as backtest data).
- **Decisive reason:** the file has 5 CONFIRMED hard defects (F-01 to F-05) and 3 SUSPECTED or UNDETERMINED ones that I cannot classify without a second feed or session calendar. The price level is also inconsistent with EURUSD, so even the "clean" rows cannot be trusted until the symbol and scale are confirmed. I am not calling this FAIL because the audit has no strategy claim to invalidate.
- **What would change it:** a re-pulled file or a second feed that resolves F-01 to F-08, a documented timezone and calendar, confirmation of the symbol and scale, and enough history for the planned test. Backtest results do not feed into this decision.
- Scope: data fitness only, for the conditions tested. This is not advice to trade or a prediction of profit.

## 10. Prioritized Corrective Actions
| Priority | Action | Finding(s) | Proof it worked (check to rerun) |
|---|---|---|---|
| 1 | Confirm the symbol and scale (F-08) | F-08 | Compare a handful of known quotes to the terminal. Prices fall in a plausible range. |
| 2 | Re-export from the broker over a longer window and with the documented parameters. | F-01 to F-06 | Rerun `audit_data.py` and expect no HIGH findings. Record the hash. |
| 3 | For any defect that stays, apply a written exclusion rule *before* seeing any strategy result. Keep the original file and write cleaned output to a new file with a log of every row changed. | F-01 to F-07 | The log lists each row with the reason. Row counts reconcile (730 - quarantined = clean). |
| 4 | Pull a second feed for 05:00-05:30, 06:39-07:50 and 11:10, and the calendar | F-01, F-06, F-07 | Both sources agree on the bars, or the difference is documented |
| 5 | Record the timezone and bar-label convention | F-09 | The documented tz matches a known event in the data |
| 6 | Use sourced, variable spreads and costs in the backtest, not the 0.02 constant | F-10 | The cost model has a cited source and a sensitivity run |

Not investment advice. I can apply whichever quarantine list you approve as a logged, non-destructive step, or review the data again once you re-export.
