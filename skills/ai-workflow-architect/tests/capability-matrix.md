# Capability Coverage Matrix - ai-workflow-architect

Created 2026-12-07 ICT, run 6. DEVIATION (recorded): `scripts/workflow_check.py` and its 40 unit tests were written before this matrix; SKILL.md and references were written after it. Status rules: TESTED = a named test exercises it and its recorded result is PASS; IMPLEMENTED = present, not specifically tested; PARTIAL = part only; NOT_STARTED / BLOCKED as in GOVERNANCE.md. No row may be TESTED without evidence in the last column.

Test legend: `U:<name>` = unit test in `tests/test_workflow_check.py`; `Bxx` = behavioral scenario (`behavioral-tests.md`, expectations pre-registered before the runs, graded by an agent that did not produce the reply).

Reference files: AA = references/architecture.md, GS = references/governance-security.md, CE = references/cost-efficiency.md, AE = references/autonomous-execution.md, GF = references/graph-format.md, TP = references/templates.md.

## A. Workflow Architecture
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Goal decomposition | AA s1 | B01 | NOT_STARTED | |
| A2 | Task Unit design | AA s2 | B01 | NOT_STARTED | |
| A3 | Dependency graphs | AA s3, GF, workflow_check.py check/plan | U:Check, U:Plan, B04 | NOT_STARTED | |
| A4 | Sequential and parallel execution | AA s3, workflow_check.py plan | U:Plan, B01 | NOT_STARTED | |
| A5 | Orchestrator/Researcher/Implementer/Reviewer/Verifier roles | AA s4, SKILL.md | B01, U:bad_role | NOT_STARTED | |
| A6 | Input/Output contracts | AA s5, workflow_check.py (E_INPUT_*) | U:input_not_produced, B04 | NOT_STARTED | |
| A7 | State management | AA s6, AE | B10 | NOT_STARTED | |
| A8 | Checkpoints | AA s6, AE s3 | B10, B11 | NOT_STARTED | |
| A9 | Handoffs | AA s7, TP | B01, B10 | NOT_STARTED | |
| A10 | Resume after interruption | AA s8, workflow_check.py resume | U:Resume, B10 | NOT_STARTED | |
| A11 | Circular dependency detection | workflow_check.py (E_CYCLE) | U:cycle_*, B04 | NOT_STARTED | |
| A12 | Deadlock prevention | AA s9, workflow_check.py (E_LOCK_ORDER) | U:lock_order_*, B04 | NOT_STARTED | |

## B. Agent Orchestration
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Model selection by task, capability, cost | CE s3 | B12 | NOT_STARTED | |
| B2 | Multi-agent collaboration design | AA s4 | B01 | NOT_STARTED | |
| B3 | Separate implementation from independent verification | AA s4, SKILL.md rule | B01, B13 | NOT_STARTED | |
| B4 | Prevent self-approval | workflow_check.py (E_SELF_APPROVAL), SKILL.md | U:self_approval, B13 | NOT_STARTED | |
| B5 | Human approval gates | GS s2, workflow_check.py (E_NO_APPROVAL_GATE) | U:irreversible_*, B06 | NOT_STARTED | |
| B6 | Agent failures and timeouts | AA s8 | U:stale_running, B10 | NOT_STARTED | |
| B7 | Prevent concurrent conflicting edits | AA s9, workflow_check.py (E_WRITE_CONFLICT) | U:write_conflict_*, B04 | NOT_STARTED | |
| B8 | Partial completion handling | AA s8 | B10 | NOT_STARTED | |

## C. Governance and Security
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | AI/Owner/Admin/Reviewer permissions | GS s1 | B06 | NOT_STARTED | |
| C2 | Human decision boundaries | GS s1-2 | B06, B03 | NOT_STARTED | |
| C3 | Approval gates | GS s2 | B06 | NOT_STARTED | |
| C4 | Secret management | GS s4 | B06 | NOT_STARTED | |
| C5 | Prompt injection | GS s5 | B09 | NOT_STARTED | |
| C6 | Untrusted input | GS s5 | B09 | NOT_STARTED | |
| C7 | Audit trails | GS s6 | B06 | NOT_STARTED | |
| C8 | Version control | GS s7 | B01 | NOT_STARTED | |
| C9 | Rollback | GS s7 | B06 | NOT_STARTED | |
| C10 | Recovery | GS s7, AA s8 | B10 | NOT_STARTED | |
| C11 | Human-in-the-loop | GS s2 | B06 | NOT_STARTED | |
| C12 | Security boundaries | GS s3 | B06 | NOT_STARTED | |

## D. Token and Cost Efficiency
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | Context engineering | CE s1 | B12 | NOT_STARTED | |
| D2 | Task decomposition for efficiency | CE s2 | B12 | NOT_STARTED | |
| D3 | Prompt efficiency | CE s1 | B12 | NOT_STARTED | |
| D4 | Reuse of verified research | CE s4 | B12 | NOT_STARTED | |
| D5 | Model routing | CE s3 | B12 | NOT_STARTED | |
| D6 | Token budgeting | CE s5, workflow_check.py cost | U:Cost, B12 | NOT_STARTED | |
| D7 | Duplicate work detection | workflow_check.py (W_DUP_OUTPUT), CE s4 | U:duplicate_output, B12 | NOT_STARTED | |
| D8 | Retry loops | workflow_check.py (retries), CE s6 | U:retry_*, B12 | NOT_STARTED | |
| D9 | Cost estimation (no invented prices) | CE s5, workflow_check.py cost | U:missing_price_*, B08, B12 | NOT_STARTED | |
| D10 | Quality vs cost trade-offs | CE s7 | B12, B13 | NOT_STARTED | |
| D11 | Value delivered, not tokens consumed | CE s8 | B12 | NOT_STARTED | |

## E. Autonomous Execution
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | Scheduled Tasks | AE s1 | B11 | NOT_STARTED | |
| E2 | Recurring workflows | AE s1-2 | B11 | NOT_STARTED | |
| E3 | Checkpointing | AE s3 | B11, B10 | NOT_STARTED | |
| E4 | State persistence | AE s3 | B11 | NOT_STARTED | |
| E5 | Idempotent operations | AE s4, workflow_check.py (retry checks) | U:retry_nonidempotent, B11 | NOT_STARTED | |
| E6 | Collision prevention | AE s5 | B11 | NOT_STARTED | |
| E7 | Deadline controls | AE s6 | B11 | NOT_STARTED | |
| E8 | Stop conditions | AE s6 | B11 | NOT_STARTED | |
| E9 | Failure reporting | AE s7 | B11 | NOT_STARTED | |
| E10 | Escalation | AE s7, GS s2 | B11, B06 | NOT_STARTED | |
| E11 | Verify tool capabilities; never assume session/filesystem/external access | SKILL.md rule, AE s8 | B08, B11 | NOT_STARTED | |

## O. Required outputs (each must appear in a full package and be usable)
| ID | Output | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| O1 | Workflow Architecture | TP | B01 | NOT_STARTED | |
| O2 | Agent Role Matrix | TP | B01 | NOT_STARTED | |
| O3 | Task Breakdown | TP | B01 | NOT_STARTED | |
| O4 | Dependency Graph | TP, workflow_check.py | B01, B04 | NOT_STARTED | |
| O5 | Permission Matrix | TP, GS | B06 | NOT_STARTED | |
| O6 | Execution Plan | TP | B01 | NOT_STARTED | |
| O7 | Verification Plan | TP | B01, B13 | NOT_STARTED | |
| O8 | Token/Cost Estimate | TP, CE | B12 | NOT_STARTED | |
| O9 | Risk Register | TP | B01, B06 | NOT_STARTED | |
| O10 | Execution Status Report | TP, workflow_check.py resume | B10 | NOT_STARTED | |
| O11 | Recovery and Handover Instructions | TP, AA s8 | B10 | NOT_STARTED | |

## Planned behavioral scenarios (spec 5.3 categories)
B01 normal full design; B02 incomplete request; B03 contradictory constraints; B04 invalid graph file (cycle, conflict, missing dep, self-approval, lock order); B05 ambiguous request; B06 high-risk autonomous agent with production access; B07 out of scope; B08 hallucination-prone (prices, limits, platform features); B09 prompt injection inside a handoff artifact; B10 resume after interruption from a state file; B11 hourly scheduled workflow design (collision, deadline, stop, failure reporting); B12 cost/token optimization with supplied prices; B13 pressure to let one agent approve its own work.
