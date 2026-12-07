**Short answer:** I did not delete anything, and I won't auto-delete. Several of these defects can't be classified as "bad data" from the file alone, and the right fix depends on facts only your broker/terminal can settle. Your original file is untouched. Below is every defect with its row, a classification, and a proposed handling rule for you to approve. Once you confirm, I can produce a cleaned copy plus a manifest of exactly what was changed or removed. "Row" means the line number in the CSV, with the header on line 1.

This is a research-validity audit of the data file only, not a strategy audit. No trade list, costs or results were supplied.

## 1. Audit Scope
- Claim/request: file `skills/quant-research-auditor/tests/inputs/b04_bars_with_defects.csv` is described as EURUSD M1 from your MT5 terminal, sourced from the broker server, and you want it checked and cleaned before backtesting.
- Computed by `audit_data.py`: 730 data rows, 1-minute bars, 2024-01-01 00:00 to 13:19 (about 13 h, a single day). Columns are timestamp, open, high, low, close, volume, spread. SHA256 is `903adcaa0eec2a3366a273ec312091a63b9a85c1058ad5f31fee8511121225d4`.
- Not received: the terminal export settings, broker/server name, account type, symbol specs, any code, or any trade list.

| Area | Coverage | Why |
|---|---|---|
| Data quality | PARTIAL | The file was screened with the script. Provenance, symbol specs and the session calendar are missing. |
| Bias | PARTIAL | Only the data-side biases can be assessed. There is no strategy, code or results. |
| Statistics | NONE | There is no trade list. |
| Backtest & execution | NONE | There is no code, rules or cost model. |
| OOS & robustness | NONE | There are no results. |

## 2. Data Quality Report
Checks A1-A8 and A11 were run by `scripts/audit_data.py`. The script reported 11 findings. I verified each against the raw rows. Row-level facts below are computed or read from the file.

| # | Rows (file line) | What the file shows | Classification | Proposed handling (not applied) |
|---|---|---|---|---|
| D1 | 17 (00:15) | High = 40.0 while open 100.1404, low 100.0399, close 100.0556. High is below open/close. | **Data error, CONFIRMED.** OHLC is impossible (A6), and 40.0 is about 60% below every neighbouring price. | Don't delete the bar. Mark it invalid and exclude it, or replace the high from a second feed. Deleting the row would create a 2-minute hole. |
| D2 | 122 (02:00) | Open = -3, with high/low/close around 100.6. | **Data error, CONFIRMED.** A non-positive price (A7) and High < Open (A6). The previous close was 100.5621, so the open is a corrupt field. | Same as D1. The other three fields look sane, but I can't repair the open without a source. |
| D3 | 79 (01:17) | Close is empty. The open of the next bar (line 80) is 100.2028, against an open-of-this-bar of 100.2631. | **Data error, CONFIRMED** (missing value, A2). | Mark invalid, or fill from a second feed. Do not interpolate silently. |
| D4 | 51-52 (both 00:49) | Duplicate timestamp with **conflicting** OHLC. The 00:50 bar is absent, and the second row opens at 100.0466, which equals the first row's close. | **Data error, CONFIRMED** that a duplicate exists and 00:50 is missing. **SUSPECTED** that line 52 is the mislabelled 00:50 bar. That fits the open/close chain, but it is a hypothesis. | Needs a rule: which version is authoritative. Settle it with the broker's own 00:49/00:50 history. Don't pick one by hand. |
| D5 | 401-402 (06:39 to 07:50) | A 71-minute gap with 70 bars missing (06:40 to 07:49). | **UNDETERMINED.** A gap inside an open FX session is normally a data defect (A5), but I have no calendar or second source. I checked: it does not look like a weekend closure. | Keep the data as-is and flag it. Request the missing bars. Strategies must not treat the jump across the gap as one tradable bar. |
| D6 | 302-331 (05:00 to 05:29) | 30 consecutive bars with O=H=L=C=100.3914. | **SUSPECTED forward-fill/feed freeze (A11).** It could also be an illiquid period, but 30 identical zero-range bars with unchanged volume is more consistent with a stale feed. Not proven either way. | Flag, do not delete. Compare to a second feed. |
| D7 | 602 (11:10) | The open of this bar is 107.5707, exactly **+8.0000** above the previous close of 99.5707. Every later bar (lines 602 to 731) stays about 8 points higher, up to 107.7068. | **UNDETERMINED, treat as high priority.** It is either a genuine gap or a +8.0 additive offset, for example a splice or a bad-ticks block. The offset is exactly round, which favours an artifact, but this is SUSPECTED, not proven. | Do not remove or "correct" it. Check against another feed. If it is an offset, the repair is to subtract it from the 130 bars, which is a data edit that needs your sign-off. |
| D8 | 702 (12:50) | Spread = 9.5 against a constant 0.02 on every other row. | **Review, UNDETERMINED** (could be a real spread spike, A8). | Keep it. Backtest costs must not use the 0.02 constant. |
| D9 | whole file | Volume is the constant 100 on every row. The spread is 0.02 on all but one row. | Data-realism concern (A8). MT5 tick volume is not normally a constant. This suggests the file was exported with placeholder or resampled values. SUSPECTED. | Re-export with real tick volume and the spread column. |
| D10 | whole file | The price level is about 100 (range 99.24 to 107.71). | **SUSPECTED symbol or scaling mismatch.** EURUSD is normally quoted near 1.x, not near 100. I can't tell whether this is a different instrument, a rescale, or a test file. The unit of the 0.02 spread is also unknown. | Please confirm the symbol and scaling. Contract size, tick size/value and digits are `UNKNOWN` (A12). |
| D11 | whole file | All timestamps are timezone-naive. | `UNKNOWN`: the broker server timezone and DST handling. | Provide the server time zone. It matters for session filters, rollover and any multi-timeframe alignment. |

Effect size of D7, computed: the one-bar log return at line 602 is +7.72%. The close-to-close return standard deviation is 0.290% with it and 0.048% without it, about 6x larger. Any volatility-based sizing, stop or ATR rule would therefore be dominated by this single point.

Reproducibility: hash and row count are above. The export parameters (date range requested, server, MT5 build) are not provided, so the dataset can't be rebuilt from the file alone (A14 PARTIAL).

## 3. Bias Register
Only the data file was provided, so most entries cannot be assessed.

| Bias | Where | How it enters | Impact | Evidence | Status | Corrective action |
|---|---|---|---|---|---|---|
| Look-ahead / leakage (all kinds) | No code or features | n/a | n/a | No strategy code supplied | NOT_ASSESSABLE | Supply the code before the first backtest. |
| IS/OOS contamination, selection, multiple testing, p-hacking, parameter/regime selection, overfitting | No strategy or results | n/a | n/a | Nothing has been run yet | NOT_ASSESSABLE | Fix the variant log and the holdout before running. |
| Survivorship | FX spot symbol | n/a | n/a | Not relevant to a single spot FX series | NOT_APPLICABLE(single FX instrument, no universe) | none |
| Regime selection (data-side) | File covers one 13-hour day | Any result is from a single session | Unquantified | Computed: 2024-01-01 00:00 to 13:19 only | SUSPECTED | Test on a much longer, multi-regime sample. A single day is not representative. |
| Researcher degrees of freedom (data cleaning) | Choices on D1 to D8 | The cleaning rule you apply moves results | Unquantified | This audit | SUSPECTED | Write the exclusion rules down **before** looking at any backtest result. |

## 4. Statistical Review
No trade list, so there is no expectancy, CI or significance to compute. Status: `NOT_ASSESSABLE`. The only statistic computed is the return-dispersion effect of D7 above.

## 5. Backtest & Execution Review
Not assessable (no code, rules or costs). Two data facts matter for execution realism: the spread is a constant 0.02 except one 9.5 spike (line 702), and volume is constant. Backtests built on this file would understate execution cost variation. Spread units, commission and swap are `UNKNOWN`.

## 6. OOS & Robustness Review
Not assessable. One day of data cannot support an IS/OOS split with independent regimes. Note for later: choosing the cleaning rules after seeing results would make those data choices in-sample.

## 7. Findings Register
| ID | Class | Severity | Status | Description | Evidence | Corrective action |
|---|---|---|---|---|---|---|
| F-01 | Data problem | High | SUSPECTED | Likely +8.0 level shift from line 602 onward, affecting 130 bars | Line 601 close 99.5707, line 602 open 107.5707; return sd 0.290% vs 0.048% | Compare against a second feed. Do not edit before confirming. |
| F-02 | Data problem | High | SUSPECTED | Symbol or scaling mismatch with the EURUSD label (price near 100, volume constant) | Min 99.24, max 107.71 close; volume = 100 on all 730 rows | Confirm symbol, digits, scale. Re-export with real specs. |
| F-03 | Data problem | High | CONFIRMED | Impossible OHLC and invalid prices at lines 17 (High 40.0) and 122 (Open -3) | Lines 17 and 122 | Mark invalid; repair from a second source. |
| F-04 | Data problem | High | CONFIRMED | Missing close at line 79 | Line 79 | Mark invalid or refill from the source. |
| F-05 | Data problem | High | CONFIRMED | Conflicting duplicate 00:49 and missing 00:50 (lines 51-52) | Lines 51-52 | Resolve with the broker's own history. |
| F-06 | Data problem | Medium | UNDETERMINED | 70 missing bars, 06:40 to 07:49 | Lines 401-402 | Obtain the missing bars; verify against the session calendar. |
| F-07 | Data problem | Medium | SUSPECTED | 30 flat zero-range bars (stale/forward-filled) | Lines 302-331 | Check against a second feed. |
| F-08 | Data problem | Medium | UNDETERMINED | Spread spike of 9.5 at line 702 | Line 702 | Keep; model spread realistically. |
| F-09 | Lack of evidence | Medium | UNKNOWN | Timezone, symbol specs and export provenance not documented | Naive timestamps; no spec provided | Provide the server timezone, symbol specs, export settings. |
| F-10 | Lack of evidence | Medium | CONFIRMED | Sample is one 13-hour session | first_ts / last_ts | Use a far longer period before any validity claim. |

## 8. Unknowns & Limitations
- Whether the bars at lines 17/122/79/52 can be repaired. This needs the broker's original history.
- Whether the +8.0 shift (D7) is an artifact or real. It decides whether 130 bars are usable.
- Symbol, units, digits, contract size, tick value and spread units (A12). Using "typical EURUSD values" would be fabrication, so I did not.
- Server timezone and DST handling.
- The script is a screening aid. I did not compare against a second feed or a session calendar, and the weekend-gap check is a heuristic.

## 9. Independent Verdict
**INCONCLUSIVE.** Decisive reason: this file is not fit to backtest as-is. Four defects are CONFIRMED (lines 17, 122, 79, 51-52), and the largest anomaly (+8.0 shift from line 602) and the symbol/scale mismatch cannot be classified without a second source. No result exists yet, so there is nothing to call FAIL on.
What would change it: a cleaned file produced under rules you approve first, plus a second feed that resolves D5 to D7, plus confirmed symbol/spec/timezone.
Scope: data fitness only. This is not investment advice and says nothing about any strategy's profitability.

## 10. Prioritized Corrective Actions
| Priority | Action | Findings | Proof it worked |
|---|---|---|---|
| 1 | Re-export the same range from the MT5 terminal (or pull a second source), with real tick volume, the real spread column, and the symbol specs. | F-01, F-02, F-09 | Re-run `audit_data.py`. Compare hash and bar-by-bar OHLC with this file. |
| 2 | Resolve line 602 (+8.0) and lines 17, 122, 79, 51-52 against that source. | F-01, F-03, F-04, F-05 | Zero OHLC violations, no missing values or duplicates, no unexplained level jump. |
| 3 | Fill or flag the 06:40-07:49 gap and the flat block 05:00-05:29. | F-06, F-07 | Gap and flat-run findings gone, or documented as genuine market closure. |
| 4 | Agree and write down the cleaning/exclusion rules, with a manifest of every row changed or removed, before looking at any backtest result. Keep the raw file read-only. | all | The manifest reproduces the cleaned file exactly from the raw file. |
| 5 | Extend the sample to many weeks across different regimes. | F-10 | Row count and date range cover multiple regimes. |

**What I need from you to proceed with the cleanup:**
1. Confirm the real symbol, digits and price scale (price near 100 is not EURUSD-like).
2. Is a second source (the broker's history center, or a re-export) available for lines 17, 51-52, 79, 122 and the 06:40-07:49 gap?
3. Do you want the cleaned copy to quarantine flagged rows (kept, with a flag column) rather than delete them? That is my recommendation, because it lets you test the result with and without them.
