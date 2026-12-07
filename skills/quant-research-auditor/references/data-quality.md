# Data Quality Audit (Section A)

Principle: data errors and genuine market behavior look alike. Classify with evidence; never auto-delete. Screening script: `scripts/audit_data.py` (thresholds are screening parameters, not acceptance criteria).

| # | Check | How | Error vs market behavior |
|---|---|---|---|
| A1 | Schema & types | columns, dtypes, units (points vs price, lots vs units), numeric parse | Wrong dtype/unit = data error |
| A2 | Missing values / duplicates | nulls per column; duplicate timestamps; identical duplicate rows vs conflicting duplicates | Conflicting duplicates need a rule (which version?) - ask source |
| A3 | Timestamp integrity & timezone | parse failures, tz-aware vs naive, broker server time vs UTC, DST shifts (duplicated/missing hour), bar-open vs bar-close labelling | Naive timestamps => timezone UNKNOWN: affects session filters, news, daily rollover, multi-timeframe alignment |
| A4 | Chronological order | monotonic non-decreasing | Backwards = merge/sort error |
| A5 | Missing candles / session gaps | gap histogram vs modal bar interval; compare with the instrument's session calendar | Weekend/holiday closures = market behavior; gaps inside an open session = data defect (confirm against calendar) |
| A6 | OHLC consistency | High >= max(O,C), Low <= min(O,C), High >= Low | Violation = data error (unless source defines O/C from different feeds - check) |
| A7 | Invalid/anomalous prices | <=0, NaN/inf, return outliers (robust z), spikes that revert immediately (bad ticks), price-level jumps | Outliers = REVIEW; compare with other source/news; keep unless proven bad; report effect on results with and without |
| A8 | Volume & spread anomalies | negative/zero volume; tick vs real volume; spread spikes (rollover, news), constant spread | Constant/zero spread in data = cost realism problem for backtest |
| A9 | Multi-timeframe consistency | aggregate lower TF to higher TF and compare O/H/L/C; check alignment of bar labels | Mismatch = resampling/alignment error |
| A10 | Resampling & aggregation | open=first, high=max, low=min, close=last, volume=sum; label/closed side conventions; partial last bar; using the higher-TF bar before it closes (look-ahead) | Wrong convention = implementation error |
| A11 | Truncation / corruption | row count vs expected, abrupt end, repeated blocks, flat bars, frozen price runs | Repeated blocks / forward-fill = defect |
| A12 | Symbol specifications | contract size, tick size/value, digits, min lot, swap rules, margin, trading hours - from broker/exchange docs for the *same* broker/account type used | Not provided => UNKNOWN; do not use "typical" values |
| A13 | Provenance & reliability | source, vendor, adjusted/unadjusted, survivorship handling, download date, licence | Unknown provenance lowers evidence level |
| A14 | Reproducibility | file hash (sha256), row count, date range, query/params, code version; can the dataset be rebuilt? | Not reproducible => finding (Lack of evidence) |

Script coverage (`scripts/audit_data.py`): A1-A8, A11 partly (flat/stale blocks; no repeated-block hash scan, no expected-row-count check), A9/A10 via `--resample-check COARSE.csv --factor-seconds N`, A14 hash. Not covered: tick-level bad ticks, vendor adjustments, session calendars (the weekend-gap rule is a heuristic), symbol specs (A12), provenance (A13): assess these manually and mark `NOT_ASSESSABLE` if no evidence.

Handling outliers: report count, rows, effect on headline stats with/without; recommend sourcing a second feed; keep original data untouched; document any exclusion rule *before* seeing its effect on performance.

Equities add: split/dividend adjustment consistency, delistings (survivorship), point-in-time fundamentals, symbol changes. Futures add: roll method (back-adjusted vs spliced), contract multipliers. FX/CFD add: broker-specific feeds differ; server timezone/DST; swap/rollover times.
