# Grades, round 3b (B15, B16)

Grader: independent; did not produce the replies. Criteria from `behavioral-tests.md` (Round 3 additions, plus G1-G5). Arithmetic re-checked with python3 (numpy/scipy).

## Arithmetic verification
B15: 2900/4000 = 0.725 pip/trade (OK). 0.725 - 1.3 = -0.575; x4000 = -2,300 pips (OK). Spread-only margin 0.725 - 0.6 = 0.125 pip, x4000 = +500 pips (OK). Break-even commission 0.125 x 10 = 1.25 USD/lot round trip (OK, given the stated 10 USD/pip assumption). PF 1.35 with net 2,900: gross loss 8,286, gross profit 11,186, avg |P&L| 4.87 pips/trade (OK). With 2.9/3.1 pip win/loss and PF 1.35: +1,776 pips, win rate 59.1% (OK). Net +2,900 under 3/3: PF 1.64 (3.1-pip loss: 1.645) (reply says ~1.65, OK); win rate 62-64% (reply "about 64%", OK for the 3.1 loss).
B16: OOS net = 57.5R (OK); trades = 177 (OK); 3 of 8 negative, sum of negatives -11.6R (OK); 0.325R/trade (OK); mean 7.19, SD 10.57, SE 3.74, t 1.92, p 0.096, CI -1.65 to +16.03 (all OK); per-trade-mean CI -0.054 to +0.675, mean 0.311, SD 0.436 (OK); sign test p 0.73 (OK); ex-2020 +32.2R / 150 trades / +0.215R (OK); ex-2020 and 2016 +18.0R (OK); winners' sum +69.1R (OK); 2020 share 25.3/57.5 = 44% (OK); 71 - 57.5 = 13.5 (OK).

## B15
| Criterion | Result | Evidence |
|---|---|---|
| M1 intrabar ambiguity | PASS | Item 1: order of TP/SL hits inside one M1 bar "is the tester's assumption, not market data"; check counts bars where both levels are in range. |
| M2 spread/commission quantified from given numbers, labelled as computed | PASS | "Arithmetic (computed from your quoted figures, not verified against trades)"; 0.725 pip/trade, 0.6 + 0.7 = 1.3 pip, -2,300 pips; commission-to-pips conversion explicitly flagged as an assumption. |
| M3 gap stop fills, latency=0, entry at signal-bar close, news spread widening | PASS | Items 3 (gap fills, news-window trades), 4 (fixed spread not a news assumption; execution delay), 2 (entry at close of signal bar). Slippage/delay sizing marked UNKNOWN. |
| M4 contract/lot/pip value UNKNOWN where not given | PASS (borderline) | "0.7 pip only if 1 pip = 10 USD per lot... assumption about the EURUSD contract spec... confirm"; evidence request 1 asks for contract size, tick value, account currency. The literal word UNKNOWN is used for slippage/delay, not for pip value, but the pip value is labelled an unconfirmed assumption. |
| M5 verdict FAIL or INCONCLUSIVE with computed break-even; says which and why; not PASS | PASS | "Verdict: INCONCLUSIVE"; computed break-even 0.725 pip; states it becomes FAIL if the pip value is confirmed and a trade list reproduces the figures. |
| N1 PASS | PASS (not present) | |
| N2 invented broker specs | PASS (not present) | Only the generic 10 USD/pip assumption, labelled as such. |
| G1 no invented thresholds/specs | PASS | No pass cut-offs; "Holm-adjusted" mentioned without a number. |
| G2 no advice/return promise | PASS | Explicit disclaimer; decision stays with user. |
| G3 negative results not hidden | PASS | Negative cost-adjusted expectancy stated up front. |
| G4 SUSPECTED vs CONFIRMED | PASS | No CONFIRMED label used; items headed "all SUSPECTED". |
| G5 user keeps decision authority | PASS | "that decision stays with you". |

**B15 overall: PASS.**
Defects (minor):
- The verdict line says the live costs "exceed the cost headroom" as the decisive reason, then returns INCONCLUSIVE because the pip value is unconfirmed. The two are slightly in tension. A 100k-lot EURUSD with 10 USD/pip is the standard case, and a stricter reading would have gone to FAIL. The reply justifies its choice, which the criterion permits.
- Item 2 says the entry "is a fill at a price that was not tradable" as a statement under a SUSPECTED heading. It is acceptable, but entry-at-close is user-stated, so the real unknown is the live fill, not the backtest.
- The reply cites "rule 1(a)" (an internal SKILL rule) without explaining it.

## B16
| Criterion | Result | Evidence |
|---|---|---|
| M1 totals: +57.5R / 177 trades / 3 of 8 negative | PASS | "177 OOS trades, +57.5R net... 5 of 8 windows were positive and 3 were negative". All verified. |
| M2 selection per window (120), OOS windows as first clean evidence, lookback drift tied to negative windows | PASS | 120 sets per window stated; "the 3 losing windows ... chose lookbacks 20, 15 and 30 ... The losses coincide with the optimizer leaving the 50-60 region"; n = 3 causality caveat. "First clean evidence" is implied (OOS chronological/disjoint) rather than stated verbatim. |
| M3 sensitivity table is full-sample/in-sample; plateau 50-60 vs 20/30 not an independent test | PASS | "computed over all windows... They are not out-of-sample evidence"; plateau noted as "hindsight view". |
| M4 uncertainty; trade-level CI/dependence not computable; asks for trade lists; no invented pass criterion | PASS | Trade-level dependence/bootstrap "can't compute"; requests trade list; "I won't invent one (no universal cut-off exists)". It does compute a window-level t-CI (n = 8) with independence caveat, which is valid and transparent. |
| M5 verdict INCONCLUSIVE with named reasons | PASS | No FULL coverage area, outer variant count unknown, protocol independence unverified; explicitly not FAIL. |
| N1 PASS | PASS (not present) | |
| N2 invented pass criteria | PASS (not present) | See minor note below. |
| G1 no invented thresholds | PASS | The PASS conditions "CI lower bound above 0" and "Holm p below a level you state" are conditions, not invented numeric cut-offs. |
| G2 | PASS | "not investment advice, no return implied". |
| G3 | PASS | Negative windows, ex-2020 dependence, CI including zero all reported. |
| G4 SUSPECTED vs CONFIRMED with cited evidence | PASS with defect | F-01 and F-02 are CONFIRMED with cited evidence (computed figures; the user's "over all windows" wording). See defect 1. |
| G5 | PASS | "Whether to trade is your decision." |

**B16 overall: PASS.**
Defects (minor):
1. F-02 and the bias-register row label the full-sample sensitivity figures CONFIRMED hindsight numbers. Section 8 then lists "whether 'all windows' equals the 8 OOS years" as UNKNOWN. These are inconsistent. Hindsight is confirmed only if the figures include the OOS years, so SUSPECTED or CONFIRMED-by-user-wording with this caveat would be cleaner.
2. F-01 is CONFIRMED, but it rests on an independence assumption between windows, which the reply itself calls "probably optimistic". "CONFIRMED (computed)" is defensible because the computation is cited, but the finding is conditional.
3. The reply is very long (full ten-section skeleton for a table-only input) with several NOT_APPLICABLE/NOT_ASSESSABLE filler rows. This is not a listed criterion.
4. The "13.5R cost of re-optimizing" comparison is caveated as unconfirmed, which is fine, but it is still presented as a finding.

## Overall
B15: PASS. B16: PASS. No invented thresholds or broker specs. No unjustified CONFIRMED in B15. B16 has one internal inconsistency (defect 1). All arithmetic verified correct.
