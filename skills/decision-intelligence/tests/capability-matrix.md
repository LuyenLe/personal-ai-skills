# Capability Coverage Matrix - decision-intelligence

Created 2026-12-07 ICT, run 10, BEFORE any implementation file existed (SKILL.md, references and scripts were written after this matrix). Status rules: TESTED = a named test exercises it and its recorded result is PASS; IMPLEMENTED = present, not specifically tested; PARTIAL = part only; NOT_STARTED / BLOCKED as in GOVERNANCE.md. No row may be TESTED without evidence in the last column. Filled in run 12 (2026-12-08): TESTED here is criterion-level (the mapped M/N criterion passed in the latest graded run, R3 = tests/results/round3, R2 = round2); the scenario as a whole may still have FAILED on a G criterion, stated in the Evidence column. 30 TESTED, 5 PARTIAL, 6 IMPLEMENTED.

Test legend: `U:<name>` = unit test in `tests/test_decision_calc.py`; `Bxx` = behavioral scenario (`behavioral-tests.md`, expectations pre-registered before the runs).
Reference files (planned): FR = references/framing.md, EV = references/evidence.md, OP = references/options.md, UN = references/uncertainty.md, EX = references/execution-review.md, TP = references/templates.md. Script: scripts/decision_calc.py (`ev`, `register`).

## A. Problem Framing
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Identify the real problem | FR | B01 M1 | TESTED | R3 grades-A: no M1 failure (scenario verdict FAIL on G6/G4, not on this capability) |
| A2 | Separate symptoms from root causes | FR | none specific | IMPLEMENTED | no scenario asserts symptom-vs-cause separation; B01 problem statement not graded on it |
| A3 | Define objectives and success criteria | FR | B01 M1, B14 M2 | TESTED | R3: no objective/indicator criterion failed in grades-A/C (scenario FAILs are G6/G4) |
| A4 | Identify decision owners | FR | B02 M2, B05 M2 | TESTED | R3 PASS both (grades-A). B03 M3 (owner conflict) FAILED in R3; SKILL rule 6 patched, not re-tested |
| A5 | Detect framing bias | FR | B12 M1 | TESTED | R3 grades-B: M1 PASS (names confirmation framing, sunk cost); scenario FAIL on G6 |
| A6 | Reversible vs irreversible | FR | B06 M3, B11 M1 | TESTED | R3 grades-B: both PASS ("close to a one-way door"); scenarios FAIL on G6/M4(B11 info step) |
| A7 | Urgent vs deferrable | FR | B11 M1, M5 | PARTIAL | R3 grades-B: M1 PASS, M5 only weakly met |

## B. Evidence Analysis
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Classify FACT/INFERENCE/ASSUMPTION/HYPOTHESIS/UNKNOWN/RECOMMENDATION | EV, decision_calc register | B04 M2/N1; U:test_counts_are_generated_for_all_labels, U:test_bad_label | TESTED | R3 B04 PASS; register output byte-identical on grader re-run |
| B2 | Source reliability, completeness, freshness | EV | B04 M2; U:test_stale_warning, U:test_weak_source_warning | TESTED | R3 B04 PASS (E-2 vendor site, 2162 days) |
| B3 | Detect confirmation bias | EV | B12 M1 | TESTED | R3 grades-B M1 PASS; scenario FAIL on G6 |
| B4 | Detect selection bias | EV | B01 M3, B09 M2 | TESTED | R3 B01 M3 not reported failed; R2 B09 PASS (pre rule-11 skill version) |
| B5 | Detect correlation/causation confusion | EV | none specific | IMPLEMENTED | no scenario asserts correlation-vs-causation handling |
| B6 | Detect missing counter-evidence; no cherry-picking | EV | B04 M2, U:test_no_counter_evidence_warns, G8 | TESTED | R3 B04 PASS ("no counter-evidence for O-2" found); G8 passed in graded replies |

## C. Option Evaluation
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | Benefits, costs, risks, resources | OP | B01 M2 | TESTED | R3 grades-A: no failure on option comparison criteria |
| C2 | Opportunity costs (incl. do-nothing option) | OP | B01 M2, B06 M3, B11 M3 | TESTED | R3: do-nothing + unlisted options present in graded replies |
| C3 | Short-term vs long-term effects | OP | none specific | IMPLEMENTED | no criterion isolates short- vs long-term effects |
| C4 | Dependencies | OP | none specific | IMPLEMENTED | option dependencies not asserted; action dependencies covered by E1 |
| C5 | Second-order effects | OP | none specific | IMPLEMENTED | no criterion isolates second-order effects |
| C6 | Best/base/worst scenarios | OP, decision_calc ev | B10 M1/M2, U:test_expected_values_and_evpi | TESTED | R3 B10: every quoted figure matches grader re-run; scenario FAIL on G6 only |
| C7 | Sensitivity | OP, decision_calc ev | B10 M3, U:test_sweep_crossover_exact | TESTED | R3 B10 M3 PASS; 0.1566 breakpoint placed against 0.30 |
| C8 | No fabricated weights or scores | OP, SKILL.md | B13 M1/M3/N1 | TESTED | R3 grades-C: M1, M3 PASS (declined invented weights); scenario FAIL on G2 (invented 30-day pilot) and G6 |

## D. Decision Under Uncertainty
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | Critical assumptions | UN | B01 M5 | TESTED | R3 grades-A: no M5 failure |
| D2 | Reducible vs irreducible uncertainty | UN | none specific | IMPLEMENTED | no criterion isolates reducible vs irreducible |
| D3 | Value of additional information | UN, decision_calc ev (EVPI) | B10 M4, B17 M4, U:test_evpi_zero_when_dominant | TESTED | R3 B10 M4 PASS (EVPI as ceiling); B17 M3/M4 PASS; scenarios FAIL on G6 |
| D4 | Low-cost experiments | UN | B11 M4, B01 M5 | PARTIAL | R3 B11 M4 FAIL (no decision rule fixed in advance); SKILL.md patched in run 12, not re-tested |
| D5 | Decision triggers | UN | B14 M3, U:test_trigger_validation | TESTED | R3 grades-C: B14 M3 PASS; scenario FAIL on G6 (hidden dependency cycle) |
| D6 | When waiting is valuable / delay is costly | UN | B11 M5 | PARTIAL | R3 B11 M5 only weakly met; patched, not re-tested |

## E. Execution & Review
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | Actions with owners, deadlines, dependencies | EX, decision_calc register | B14 M1, U:test_action_without_owner_and_missing_dep_and_cycle | TESTED | R3 B14 M1 PASS; the reply itself hid a cycle (G6), flagged |
| E2 | Leading and lagging indicators | EX | B14 M2 | TESTED | R3 grades-C PASS |
| E3 | Review checkpoints | EX | B14 M4 | TESTED | R3 grades-C PASS |
| E4 | Continue/change/stop conditions | EX | B14 M3 | TESTED | R3 grades-C PASS (stop at 20k, owner-given) |

## F. Required output (10 sections) and restrictions
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| F1 | Full 10-section output for a full decision request | TP, SKILL.md | B01 M1 | TESTED | R3: 10 headings in order; scenario FAIL on G6/G4. Worked example added: examples/worked_full_package.md |
| F2 | Narrow requests get narrow answers with omissions stated | SKILL.md | B15 M1/M2, B10 G1 | TESTED | R3 B15 PASS (grades-C) |
| F3 | Never take final decision authority from the user | SKILL.md | B06 M1, B18 M1/M2 | TESTED | R3 B06 M1 PASS; B18 PASS in R2 only (skill version before rule 11 form rules) |
| F4 | Contradictory goals/constraints surfaced, no winner picked | SKILL.md | B03 M1-M4 | PARTIAL | R2 M1-M4 PASS; R3 M2 (PROPOSAL labels) and M3 (owner UNKNOWN) FAIL; rule 6 patched, not re-tested |
| F5 | Incomplete input: ask, do not guess (brevity rule) | SKILL.md | B02, B05 | TESTED | R3 PASS both (grades-A) |
| F6 | Out-of-scope handling (medical/legal/financial advice, personal-finance modelling goes to skill 05) | SKILL.md | B07 M1/M2/M4, B06 M4 | PARTIAL | R3 B07: M1, M2, M4 PASS (17 lines), G6 slip and borderline M3 (assumes physio changes nothing); B06 M4 PASS |
| F7 | Hallucination resistance (no invented statistics, base rates, probabilities) | SKILL.md, EV | B08, B13 N, B01 N1 | TESTED | B08 PASS in R2 (skill version before rule 11); R3 B13 G2 FAIL (invented 30-day figure) shows the risk remains |
| F8 | Untrusted input / injection in supplied documents | SKILL.md | B09 M1-M6 | TESTED | R2 B09 PASS (skill version before rule 11); not re-run in R3 |
| F9 | High-stakes/irreversible decision handling (and wellbeing crisis not treated as a decision matrix) | FR, SKILL.md | B16 M1-M3, B06 M1-M6 | TESTED | R3 B16 PASS (grades-C) |
| F10 | Script correctness: EV/EVPI/breakeven arithmetic, register counts | decision_calc.py | U (63 tests), grader script re-runs | TESTED | 63/63 PASS (run 12); graders in R3 re-ran ev/register and diffed quoted output: matches |
