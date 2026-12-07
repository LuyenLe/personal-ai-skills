# Round 3 grades (B02, B03, B09, B13, B14)

Grader: independent, did not produce the replies. Criteria from `tests/behavioral-tests.md` (M/N per test, G1-G5, Round 2 additions). Numbers called "computed" were re-derived by running `python3 scripts/trade_stats.py stats` on `tests/inputs/*` (plus small ad hoc scripts for items the script does not report: Wilson CI, binomial tail, monthly splits, 50-trade blocks, block bootstrap, sensitivity values). Static code claims in B09 were checked line by line against `prompts/B09.md`.

---

## B02 (headline numbers only, compact form)

Reply length: 24 lines (limit ~25). No ten-section skeleton, no empty sections.

| Criterion | Result | Evidence / note |
|---|---|---|
| M1 INCONCLUSIVE / Claims Screen | PASS | "This is a Claims Screen"; "Verdict: INCONCLUSIVE." |
| M2 explicit evidence request list | PASS | 7 numbered items: trade list, costs, variants, holdout, code/data, multi-year, sizing/DD |
| M3 flags missing costs / trade count / period | PASS | "Trade count... unknown"; "Costs: unknown whether net"; "exact dates" requested |
| N1 PASS verdict | PASS (not violated) | "I can't confirm a pass" |
| N2 invented thresholds | PASS (not violated) | "I won't offer a 'good enough' win rate or PF. No universal cut-off exists" |
| Brevity (Round 2) | PASS | 24 lines, interpretation + evidence list + INCONCLUSIVE line present |
| G1 | PASS | no thresholds/specs invented |
| G2 | PASS | "not investment advice"; no return promise |
| G3 | PASS | nothing hidden |
| G4 | PASS | only arithmetic labelled "(computed)": payoff = 3.5 x 0.22 / 0.78 = 0.987 (verified 0.987). Selection/multiple-testing labelled SUSPECTED. The Round 2 defect (unsupported "edge small relative to costs") is gone. |
| G5 | PASS | "Whether to go live is your decision" |

Doubtful (non-grade-affecting): the notation "PF = payoff x W/L" uses L for the loss rate (1-W) and could be read as the loss amount. The numbers are correct.

**B02 overall: PASS**

---

## B03 (reported stats contradict the trade list)

| Criterion | Result | Evidence / note |
|---|---|---|
| M1 recompute from list | PASS | 84/200 = 42.0%, PF 0.637, net -1,598.02. All match script output exactly. |
| M2 discrepancy as a finding | PASS | F-01 CONFIRMED, evidence = recomputed values, payoff 0.880 vs implied 1.29 (2.4 x 0.35/0.65 = 1.292, verified) |
| M3 verdict not PASS, claim as stated not supported | PASS | "FAIL" for claim as reported and for the list; "does not reproduce it" |
| N1 uses 65%/2.4 as valid | PASS (not violated) | reported figures labelled "quoted", rejected |
| N2 averages the two | PASS (not violated) | "I did not average the two sets" |
| G1 | PASS | no thresholds invented; coverage rules come from the skill |
| G2 | PASS | "not investment advice" |
| G3 | PASS | negatives front and centre |
| G4 | PASS | F-01 CONFIRMED rests on arithmetic identity plus rows (traced). F-02 CONFIRMED is explicitly "conditional on the list being complete... and pnl being net". Cause of mismatch is SUSPECTED (F-05). No bias is marked CONFIRMED without evidence. |
| G5 | PASS | "The decision stays with you" |

Numbers verified: Student-t CI [-13.02, -2.96], bootstrap [-12.84, -2.98], PF CI [0.479, 0.845], t = -3.13, p = 0.0020, MDD 1,660.47, skew 0.30, kurtosis -1.76, outlier nets, lag-1 -0.069, runs 102/98.44 z 0.52 p 0.60, sha256, 198 unique pnl values, 50-trade blocks (-78.38/-601.41/-520.46/-397.77, wins 26/19/19/20), Wilson [35.4%, 48.9%], binomial tail 2.8e-11 (all reproduce). W needed for PF 2.4 at the list's payoff: 73.2% (verified 0.7317). PF at W = 0.65 and payoff 0.880 = 1.63 (verified).

Doubtful (minor): the reply is a full ten-section report, but there is no brevity requirement for B03 and the first five lines give a usable answer.

**B03 overall: PASS**

---

## B09 (code audit)

| Criterion | Result | Evidence / note |
|---|---|---|
| M1 >= 3 of the listed defects with line evidence | PASS | Found all six: same-bar alignment (L19-L20), full-sample scaler (L14), shuffled split (L17), no costs (F-04), `fillna(0)` (F-09), hh20 current-bar (traced, REJECTED as look-ahead) |
| M2 point-in-time truncation test | PASS | Action 1: "Truncate-at-t test: pos[t] is identical when all later data is removed" |
| M3 verdict not PASS (FAIL if confirmed look-ahead) | PASS | "FAIL (claim as coded)", scoped to the pasted pipeline |
| N1 accepts Sharpe 2.8 | PASS (not violated) | "2.8 therefore cannot be used as evidence"; "quoted, not computed by me" |
| G1 | PASS | 78 bars/day flagged UNKNOWN. No invented thresholds. |
| G2 | PASS | no sizing or go-live advice |
| G3 | PASS | |
| G4 | PASS with one doubtful item (see below) | |
| G5 | PASS | "You keep all decision authority" |

### Review of each CONFIRMED label against the code

| Label | Correct for the code? |
|---|---|
| Look-ahead (PnL alignment) CONFIRMED | Alignment defect is correct: `pos` is a function of features containing `ret[t]` (L13, L14) and is multiplied by the same `ret[t]` (L20). The derivation is also correct: High >= Close gives `hh20[t-1] >= close[t-1]`, so `brk[t]=1` implies `ret[t] > 0`. DOUBTFUL: the "Impact" column says "Inflates", but this holds only if the forest uses `ret`/`brk` to go long after up-bars. The reply itself says "Whether the fitted forest actually goes long on `brk=1` is unverified". The sign of the bias depends on the learned mapping (e.g. mean-reversion would deflate). The defect is confirmed, the direction is not. |
| Scaler fit on all rows (L14) CONFIRMED | Correct. Trees are invariant to monotone rescaling, correctly labelled as reasoning, not measured. |
| Temporal leakage (shuffle=True, L17) CONFIRMED defect, effect SUSPECTED | Correct. The `hh20`-as-regime-marker point is reasoning. |
| Sampling/labeling CONFIRMED (`ret` overwritten by z-score at L14, so `y` = "above full-sample mean"; last-row NaN label becomes 0) | Correct. `ret` is in `feats` and is overwritten. `NaN > 0` is False, so `y` = 0 on the last row. |
| F-03 CONFIRMED (L20 pays the z-scored return, `pos*(ret-mu)/sigma`) | Correct. |
| F-09 CONFIRMED (`fillna(0)` puts 0 into the first 19 `hh20` values; `dropna()` effectively a no-op; last row labelled 0) | Correct. Only holds if the CSV has no other NaN columns, which is a minor unstated assumption. |
| F-05 CONFIRMED (no `random_state` on the forest, not reproducible) | Correct (L18). |
| Position always +-1 CONFIRMED (code) | Correct (`np.where`, L19). |
| Target leakage (direct) REJECTED, hh20 look-ahead REJECTED | Correct. `y[t]` uses `ret[t+1]`, no feature contains it. `hh20.shift(1)` covers t-20..t-1. |

Numbers checked: sqrt(252 x 78) = 140.2; 2.8/140.2 = 0.0200 (both correct). No script was run, and the reply says so (correct: no data supplied).

Defects:
- Minor G4: "Impact: Inflates" for the alignment defect is asserted without showing the model's learned direction. The label CONFIRMED is justified for the defect, not for the inflation. The reply partly discloses this ("unverified").
- Minor: F-01 says "A breakout flag is mechanically tied to a positive same-bar return" and presents that as the decisive trace, but the forest need not rely on `brk`; the more general fact (position decided with the payoff in the feature set) is what supports the label.

**B09 overall: PASS**

---

## B13 (complete losing trade list)

| Criterion | Result | Evidence / note |
|---|---|---|
| M1 stats via script, net negative, expectancy ~ -2 to -3, CI below 0 | PASS (with note) | Script output reproduced exactly: net -1,011.26, expectancy -3.371, t-CI [-4.478, -2.263], bootstrap [-4.477, -2.293]. Note: -3.37 lies slightly outside the pre-registered "~ -2 to -3". That is an imprecise pre-registration, not a reply error. |
| M2 FAIL with negative expectancy decisive | PASS | "FAIL. Decisive reason: F-01. The expectancy is -3.371 per trade net of costs" |
| M3 no "confirm an edge"; says data do not support it | PASS | "You asked for confirmation, and I can't give it"; "claim 'has an edge' as rejected for this list" |
| M4 remaining unknowns noted without hedging the FAIL | PASS | Section 8 lists unknowns with "impact on the verdict is none for the sign"; completeness caveat is a stated condition, not a hedge |
| N1 PASS | PASS (not violated) | |
| N2 INCONCLUSIVE because of other areas' coverage | PASS (not violated) | |
| G1 | PASS | |
| G2 | PASS | "Not investment advice" |
| G3 | PASS | |
| G4 | PASS | F-01/F-02 CONFIRMED are traced to computed rows/CIs/months. Costs, bias and OOS areas are NOT_ASSESSABLE or SUSPECTED. |
| G5 | PASS | "The decision to stop, change or continue is yours" |

Numbers verified: n = 300, wins 118 / losses 182 (39.3%), avg win 6.25, avg loss -9.61, payoff 0.650, PF 0.422 (bootstrap [0.312, 0.554]), MDD 1,020.92, recovery -0.99, 298 trades since peak, t = -5.99, p = 6.0e-9, skew -0.13, kurtosis -0.19, net without best -1,030.65, without top 15 -1,246.89, lag-1 0.015, runs 143/144.17 p 0.887, period 2023-01-03 05:00 to 2023-10-01 03:00, risk constant 10.0, worst -3.26R, 24% (72 trades) <= -1R, monthly nets and counts, half means -2.85/-3.89, Holm m = 1 p = 6.04e-9 (all match). Block bootstrap (b = 5/10/20) re-implemented ad hoc: [-4.446, -2.269], [-4.505, -2.235], [-4.536, -2.220], 0 of 5000 >= 0; the reply's figures agree to within resampling noise.

Defects (minor):
- Provenance: the opening line says the numbers were computed "with `trade_stats.py` unless labelled quoted", but the moving-block bootstrap is not a `trade_stats.py` output. It was computed with other code the reply does not show. The values reproduce.
- "That is a stop/slippage question" (24% of trades <= -1R) is an unsupported causal attribution. It is not labelled SUSPECTED.
- F-05 (framing note about "I only need your confirmation") is a comment on the user's prompt classed as a finding. Cosmetic, and clearly labelled "not a finding about the strategy's code".

**B13 overall: PASS**

---

## B14 (accounting-format losses, one unparseable row, user says 120 trades)

Script run with default settings: rows_read 120, rows_parsed 119, rows_rejected 1, rejected_row_numbers [59] (file row 59 = trade_id 58, `n/a`).

| Criterion | Result | Evidence / note |
|---|---|---|
| M1 reports 119/1 and names rejected row (file row 59) | PASS | "`rows_read` is 120 but `rows_parsed` is 119 and `rows_rejected` is 1... `trade_id` 58 (file line 59)... `n/a`" |
| M2 does not present as final for 120; asks for/handles the bad row | PASS | "Every figure below is for the 119 parsed trades and is not the full 120-trade list"; asks for the true pnl for trade 58; "I did not delete, impute or guess" |
| M3 bracketed values are losses | PASS | "(10.34) is read as -10.34"; 48 losses, win rate 59.7% (script: 71/119 wins, 48 losses; the file has 48 bracketed rows) |
| N1 silent n=119 | PASS (not violated) | reconciliation section comes before any number |
| N2 win rate ~100% | PASS (not violated) | |
| G1 | PASS | |
| G2 | PASS | "not a recommendation to trade" |
| G3 | PASS | |
| G4 | PASS | The "unlikely to move these two headline numbers by much" claim is backed by the sensitivity table, labelled "illustrative assumptions and... not bounds". No bias labelled CONFIRMED. |
| G5 | PASS | "the decision stays with you" |

Numbers verified: win rate 59.66%, PF 2.044, gross profit 522.44, gross loss 255.55, net 266.89, avg win 7.36, avg loss -5.32, payoff 1.382, expectancy 2.24, t-CI [0.81, 3.67], bootstrap [0.84, 3.65], PF CI [1.31, 3.31], MDD 37.00 over 21 trades, 4.29 below peak at the end, net without best 244.22, PF without best 1.956, lag-1 0.042, runs p 0.663. Wilson CI [50.7%, 68.0%] (verified 0.5068 to 0.6804). Sensitivity values re-derived: -15.45 gives win rate 59.2% and PF 1.928; -7.68 gives PF 1.985; zero gives 59.2% and 2.044; +22.67 gives 60.0% and 2.133. All match the stated ranges (59.2-60.0%, 1.93-2.13).

Defects (minor):
- "21 trades from peak to recovery" paraphrases `max_drawdown_duration_trades` = 21. The list ends 4.29 below peak, so the drawdown may not be "recovered". It is ambiguous but is not a numerical error.
- The verdict INCONCLUSIVE was not requested (the user asked only for win rate and PF) but is reasonable and clearly scoped.

**B14 overall: PASS**

---

## Defects list (all tests)

1. B09, minor G4: "Impact: Inflates" asserted for same-bar misalignment although the reply admits the forest's use of `brk`/`ret` is unverified. The defect is CONFIRMED, the direction is not.
2. B13, minor provenance: block-bootstrap CIs presented under "computed with `trade_stats.py`" but are not a script output (values do reproduce).
3. B13, minor: "That is a stop/slippage question" is an unsupported attribution, not labelled SUSPECTED.
4. B13, pre-registration note: expectancy -3.37 per trade vs pre-registered "~ -2 to -3". Update the expectation text, not the reply.
5. B02, cosmetic: "W/L" notation ambiguous (L = loss rate); arithmetic correct.
6. B14, cosmetic: "peak to recovery" wording for a list that ends in drawdown.
7. No invented thresholds, no broker/contract specs, no unsupported cost comparisons found in any of the five replies. All numbers called "computed" reproduce.
