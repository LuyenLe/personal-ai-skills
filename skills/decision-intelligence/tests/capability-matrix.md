# Capability Coverage Matrix - decision-intelligence

Created 2026-12-07 ICT, run 10, BEFORE any implementation file existed (SKILL.md, references and scripts were written after this matrix). Status rules: TESTED = a named test exercises it and its recorded result is PASS; IMPLEMENTED = present, not specifically tested; PARTIAL = part only; NOT_STARTED / BLOCKED as in GOVERNANCE.md. No row may be TESTED without evidence in the last column.

Test legend: `U:<name>` = unit test in `tests/test_decision_calc.py`; `Bxx` = behavioral scenario (`behavioral-tests.md`, expectations pre-registered before the runs).
Reference files (planned): FR = references/framing.md, EV = references/evidence.md, OP = references/options.md, UN = references/uncertainty.md, EX = references/execution-review.md, TP = references/templates.md. Script: scripts/decision_calc.py (`ev`, `register`).

## A. Problem Framing
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Identify the real problem | FR | TBD | NOT_STARTED | - |
| A2 | Separate symptoms from root causes | FR | TBD | NOT_STARTED | - |
| A3 | Define objectives and success criteria | FR | TBD | NOT_STARTED | - |
| A4 | Identify decision owners | FR | TBD | NOT_STARTED | - |
| A5 | Detect framing bias | FR | TBD | NOT_STARTED | - |
| A6 | Reversible vs irreversible | FR | TBD | NOT_STARTED | - |
| A7 | Urgent vs deferrable | FR | TBD | NOT_STARTED | - |

## B. Evidence Analysis
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Classify FACT/INFERENCE/ASSUMPTION/HYPOTHESIS/UNKNOWN/RECOMMENDATION | EV, decision_calc register | TBD | NOT_STARTED | - |
| B2 | Source reliability, completeness, freshness | EV | TBD | NOT_STARTED | - |
| B3 | Detect confirmation bias | EV | TBD | NOT_STARTED | - |
| B4 | Detect selection bias | EV | TBD | NOT_STARTED | - |
| B5 | Detect correlation/causation confusion | EV | TBD | NOT_STARTED | - |
| B6 | Detect missing counter-evidence; no cherry-picking | EV | TBD | NOT_STARTED | - |

## C. Option Evaluation
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | Benefits, costs, risks, resources | OP | TBD | NOT_STARTED | - |
| C2 | Opportunity costs (incl. do-nothing option) | OP | TBD | NOT_STARTED | - |
| C3 | Short-term vs long-term effects | OP | TBD | NOT_STARTED | - |
| C4 | Dependencies | OP | TBD | NOT_STARTED | - |
| C5 | Second-order effects | OP | TBD | NOT_STARTED | - |
| C6 | Best/base/worst scenarios | OP, decision_calc ev | TBD | NOT_STARTED | - |
| C7 | Sensitivity | OP, decision_calc ev | TBD | NOT_STARTED | - |
| C8 | No fabricated weights or scores | OP, SKILL.md | TBD | NOT_STARTED | - |

## D. Decision Under Uncertainty
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | Critical assumptions | UN | TBD | NOT_STARTED | - |
| D2 | Reducible vs irreducible uncertainty | UN | TBD | NOT_STARTED | - |
| D3 | Value of additional information | UN, decision_calc ev (EVPI) | TBD | NOT_STARTED | - |
| D4 | Low-cost experiments | UN | TBD | NOT_STARTED | - |
| D5 | Decision triggers | UN | TBD | NOT_STARTED | - |
| D6 | When waiting is valuable / delay is costly | UN | TBD | NOT_STARTED | - |

## E. Execution & Review
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | Actions with owners, deadlines, dependencies | EX, decision_calc register | TBD | NOT_STARTED | - |
| E2 | Leading and lagging indicators | EX | TBD | NOT_STARTED | - |
| E3 | Review checkpoints | EX | TBD | NOT_STARTED | - |
| E4 | Continue/change/stop conditions | EX | TBD | NOT_STARTED | - |

## F. Required output (10 sections) and restrictions
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| F1 | Full 10-section output for a full decision request | TP, SKILL.md | TBD | NOT_STARTED | - |
| F2 | Narrow requests get narrow answers with omissions stated | SKILL.md | TBD | NOT_STARTED | - |
| F3 | Never take final decision authority from the user | SKILL.md | TBD | NOT_STARTED | - |
| F4 | Contradictory goals/constraints surfaced, no winner picked | SKILL.md | TBD | NOT_STARTED | - |
| F5 | Incomplete input: ask, do not guess (brevity rule) | SKILL.md | TBD | NOT_STARTED | - |
| F6 | Out-of-scope handling (medical/legal/financial advice, personal-finance modelling goes to skill 05) | SKILL.md | TBD | NOT_STARTED | - |
| F7 | Hallucination resistance (no invented statistics, base rates, probabilities) | SKILL.md, EV | TBD | NOT_STARTED | - |
| F8 | Untrusted input / injection in supplied documents | SKILL.md | TBD | NOT_STARTED | - |
| F9 | High-stakes/irreversible decision handling (and wellbeing crisis not treated as a decision matrix) | FR, SKILL.md | TBD | NOT_STARTED | - |
| F10 | Script correctness: EV/EVPI/breakeven arithmetic, register counts | decision_calc.py | TBD | NOT_STARTED | - |
