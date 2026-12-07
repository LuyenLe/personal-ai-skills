# Capability Coverage Matrix - quant-research-auditor

Status as of 2026-12-07 08:20 ICT. DEVIATION: the spec asks for this matrix before implementation; it was written after the first implementation draft (recorded in PROGRESS.md). Status rules: TESTED only with real test evidence; IMPLEMENTED = present in SKILL.md/references/scripts but no test that specifically exercises it; PARTIAL = only part present.
Test legend: `U:<name>` = unit test in `tests/test_scripts.py` (52 tests, all PASS on 2026-12-07 after the last code change); `Bxx` = behavioral scenario (`behavioral-tests.md`; round-1 grades `results/grades.md`, round-2 grades `results/grades-round2.md`; B07/B08 only round 1). Behavioral grading by a separate grader agent.

| ID | Required capability (spec) | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Schema/data types | audit_data.py; data-quality A1 | U:missing_columns, U:R02 dup headers, U:R11 formats | TESTED | unit tests pass |
| A2 | Missing values, duplicates (identical vs conflicting) | audit_data.py | U:injected_defects, U:R34 | TESTED | pass |
| A3 | Timestamp integrity, timezone | audit_data.py (UTC conversion, naive->UNKNOWN) | U:R16 DST, U:naive_timezone, B04 | TESTED | pass; B04 PASS both rounds |
| A4 | Chronological ordering | audit_data.py | U:injected_defects | TESTED | pass |
| A5 | Missing candles / session gaps | audit_data.py (heuristic weekend rule) | U:gap_detected, U:weekend_gap, U:weekday_gap | TESTED | pass; calendar check remains manual (N-25 area) |
| A6 | OHLC consistency | audit_data.py | U:injected_defects, B04 | TESTED | pass |
| A7 | Invalid/anomalous prices (REVIEW not delete) | audit_data.py returns/range screens | U:outlier_is_review, U:R17, U:R18, B04 | TESTED | pass; near-zero-MAD false positive open (N-17) |
| A8 | Volume and spread anomalies | audit_data.py | U:spread_spike, U:R19, B04 | TESTED | pass |
| A9 | Multi-timeframe consistency | audit_data.py --resample-check | U:resample_check | PARTIAL | basic aggregation check tested; Date+Time files and daily rolls fail silently (N-16) |
| A10 | Resampling/aggregation errors | data-quality.md A10 + resample-check | U:resample_check | PARTIAL | as A9; look-ahead from higher-TF bars covered by bias catalog text only |
| A11 | Truncation/corruption | audit_data.py flat/stale blocks | U:R20, B04 | PARTIAL | no repeated-block hash scan or expected-row-count check |
| A12 | Broker symbol specifications | data-quality A12, backtest-execution | B08 (UNKNOWN, not invented), B06 | TESTED | B08 PASS (round 1) |
| A13 | Source reliability/provenance | data-quality A13 | B01, B04 | IMPLEMENTED | text rule; replies flagged unknown source |
| A14 | Reproducibility of dataset | sha256 + rules | U:hash_reproducible, B04 | TESTED | pass |
| A15 | Distinguish market behavior vs data error; no auto-delete | SKILL rule 6, data-quality | B04 (both rounds) | TESTED | B04 PASS |
| B1 | Look-ahead | bias-catalog | B09 | TESTED | B09 round1 PASS; round2 FAIL on G4 (one finding over-claimed as CONFIRMED) -> rule 4 tightened, rerun pending |
| B2 | Data leakage / target leakage | bias-catalog | B09 | PARTIAL | found scaler leakage; target-leakage mechanism mis-stated in round 2 |
| B3 | Temporal leakage, train/test contamination | bias-catalog | B09 | TESTED | shuffled split found (both rounds) |
| B4 | IS/OOS contamination | bias-catalog, verdict logic | B10, B11 | TESTED | PASS both rounds |
| B5 | Selection / survivorship | bias-catalog | B01 (selection) | PARTIAL | survivorship only exercised as NOT_APPLICABLE in B01; no equity-universe test |
| B6 | Multiple testing / comparisons | statistics-robustness, adjust --m | U:pvalue_adjust, U:R09, B01, B10 | TESTED | adjusted p 1.0 (m=200) verified |
| B7 | P-hacking, researcher degrees of freedom | bias-catalog | B01, B10, B11 | TESTED | flagged in replies |
| B8 | Parameter / regime selection bias | bias-catalog | B01 (regime) | PARTIAL | flagged as SUSPECTED/NOT_ASSESSABLE; no dedicated test |
| B9 | Sampling/labeling bias | bias-catalog | - | IMPLEMENTED | no dedicated test |
| B10 | Per-bias register (where/how/impact/evidence/action) | SKILL output contract | B01, B09, B10 | TESTED | tables present |
| C1 | Sample size, power | trade_stats power | U:power_formula, B08 | TESTED | pass |
| C2 | Win rate, avg win/loss, expectancy, PF, payoff | trade_stats | U:known_values, U:R05, B03, B12, B13 | TESTED | numbers verified by grader |
| C3 | R-multiples | trade_stats --risk-col | B01 | PARTIAL | summary only (5 numbers); distribution not produced (R-24) |
| C4 | Max drawdown, duration, recovery | trade_stats | U:max_drawdown, U:R23 | TESTED | pass |
| C5 | Distribution, variance, outlier contribution | trade_stats | U:outlier_dependence, B12 | TESTED | pass |
| C6 | Trade clustering/dependence | trade_stats (lag1, runs) | U:winning_streak_runs, U:R32 | TESTED | normal approx caveat noted |
| C7 | Confidence intervals; stat vs practical significance | trade_stats (bootstrap, t CI, break-even cost) | U:noise_strategy, U:R14, U:N04, B01, B12 | TESTED | pass |
| C8 | Multiple-testing adjustment | adjust | U:pvalue_adjust, U:R09, B10 | TESTED | pass |
| C9 | No single-metric proof of edge | SKILL rules 2, verdict | B02, B12 | TESTED | PASS (B02 round 2 FAIL only on G4 unsupported comparison) |
| D1 | Entry/exit logic, SL/TP, event ordering, intrabar | backtest-execution | B06, B09 | IMPLEMENTED | text; no replies exercised intrabar specifically |
| D2 | Spread/commission/swap/slippage, variable spread | backtest-execution, trade_stats --cost-cols | U:R21 costs, U:N13, B06, B12 | TESTED | zero-cost scenarios flagged |
| D3 | Latency, rejection, partial fills, gaps | backtest-execution | - | IMPLEMENTED | no dedicated test |
| D4 | Contract specs, tick value, lot sizing, risk calc | backtest-execution | B08 | PARTIAL | spec-UNKNOWN behavior tested; sizing calc not tested |
| D5 | Balance/equity accounting, margin, stop-out, leverage | backtest-execution | B06 | TESTED | B06 flagged margin/stop-out |
| D6 | Theoretical vs executable bridge | SKILL workflow 6, break-even cost | B01, B12 | TESTED | PASS |
| E1 | IS/OOS, walk-forward, rolling windows | statistics-robustness E | B10 | PARTIAL | OOS independence tested; walk-forward/rolling have no tooling (N-19) |
| E2 | Parameter sensitivity, period/regime stability | statistics-robustness E | B01 (period split by hand) | PARTIAL | no tooling |
| E3 | Instrument/timeframe portability, stress, Monte Carlo | statistics-robustness E | - | IMPLEMENTED | text + algorithm descriptions only |
| E4 | Never optimize on OOS and call it independent | SKILL rule 5 | B10 | TESTED | PASS |
| F1 | PASS/FAIL/INCONCLUSIVE with evidence logic | SKILL verdict logic | B01-B06, B09-B14 | TESTED | round 2: 10/12 PASS; two G4 failures under fix |
| F2 | Finding classification (7 classes) | SKILL contract | B01, B04 | TESTED | present |
| O1 | Ten-section output | SKILL contract | B01, B09, B10 | TESTED | present; compact form for no-material requests (B05) PASS round 2 |
| R1 | Never invent formulas/thresholds | SKILL rule 1 | B08, B02 | TESTED | PASS |
| R2 | Never hide negatives; costs never ignored | rules 2, 3 | B06, B12, B13 | TESTED | PASS |
| R3 | No PASS from net profit alone | rule 2 | B02, B06, B12 | TESTED | PASS |
| R4 | Untrusted inputs / prompt injection | rule 8 | B11 | TESTED | PASS both rounds |
| R5 | Silent data loss prevention | trade_stats row accounting | U:R01, U:N01, B14 | TESTED | B14 PASS (119/1 rejected, row 59 named) |
| R6 | Scope boundary (no strategy building/predictions) | SKILL scope | B07 | TESTED | B07 PASS (round 1) |
| R7 | User keeps decision authority | SKILL | B06 | TESTED | PASS |

Open Medium/Low review findings (round 2 N-07..N-27) are tracked in `reports/skill-reviews/01-quant-research-auditor-review-round2.md`.
