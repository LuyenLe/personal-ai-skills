# Capability Coverage Matrix - ai-workflow-architect

Created 2026-12-07 ICT, run 6. DEVIATION (recorded): `scripts/workflow_check.py` and its 40 unit tests were written before this matrix; SKILL.md and references were written after it. Status rules: TESTED = a named test exercises it and its recorded result is PASS; IMPLEMENTED = present, not specifically tested; PARTIAL = part only; NOT_STARTED / BLOCKED as in GOVERNANCE.md. No row may be TESTED without evidence in the last column.

Test legend: `U:<name>` = unit test in `tests/test_workflow_check.py`; `Bxx` = behavioral scenario (`behavioral-tests.md`, expectations pre-registered before the runs, graded by an agent that did not produce the reply).

Reference files: AA = references/architecture.md, GS = references/governance-security.md, CE = references/cost-efficiency.md, AE = references/autonomous-execution.md, GF = references/graph-format.md, TP = references/templates.md.

## Result summary (run 9, 2026-12-07 ICT)
Evidence basis: unit tests 91/91 PASS (`python3 tests/test_workflow_check.py`); latest behavioral verdict per scenario (round 1: B01-B05, B12, B13; round 2: B07-B09; round 3: B06, B10, B11). A TESTED row means the row's criteria passed in grading; two scenarios (B06, B11) have an overall FAIL verdict from hand-written cross-reference/consistency slips (G6) while their M/N criteria passed; rows touching the failed parts are PARTIAL. Round-3 findings after grading (checker N-01..N-04, N-08 fixed and unit-tested; not behaviourally re-run). One run per scenario, simulated skill loading, no variance measured.

## A. Workflow Architecture
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Goal decomposition | AA s1 | B01 | TESTED | B01 PASS (r1, graded) |
| A2 | Task Unit design | AA s2 | B01 | TESTED | B01 PASS (r1, graded) |
| A3 | Dependency graphs | AA s3, GF, workflow_check.py check/plan | U:Check, U:Plan, B04 | TESTED | U:Check: 23 unit test(s) incl. test_clean_graph_no_errors PASS; U:Plan: 3 unit test(s) incl. test_waves_and_critical_path_minutes PASS; B04 PASS (r1; 8 errors reproduced) |
| A4 | Sequential and parallel execution | AA s3, workflow_check.py plan | U:Plan, B01 | TESTED | U:Plan: 3 unit test(s) incl. test_waves_and_critical_path_minutes PASS; B01 PASS (r1, graded) |
| A5 | Orchestrator/Researcher/Implementer/Reviewer/Verifier roles | AA s4, SKILL.md | B01, U:bad_role | TESTED | B01 PASS (r1, graded); U:bad_role: 1 unit test(s) incl. test_bad_role PASS |
| A6 | Input/Output contracts | AA s5, workflow_check.py (E_INPUT_*) | U:input_not_produced, B04 | TESTED | U:input_not_produced: 1 unit test(s) incl. test_input_not_produced_and_unordered PASS; B04 PASS (r1; 8 errors reproduced) |
| A7 | State management | AA s6, AE | B10 | TESTED | B10 PASS (r3) |
| A8 | Checkpoints | AA s6, AE s3 | B10, B11 | TESTED | B10 PASS (r3); B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| A9 | Handoffs | AA s7, TP | B01, B10 | PARTIAL | B01 PASS (r1, graded); B10 PASS (r3); GAP: no handoff template; handoff content is prose in architecture.md s7 (N-16); B10 handover M4 PASS |
| A10 | Resume after interruption | AA s8, workflow_check.py resume | U:Resume, B10 | TESTED | U:Resume: 6 unit test(s) incl. test_ready_and_waiting PASS; B10 PASS (r3) |
| A11 | Circular dependency detection | workflow_check.py (E_CYCLE) | U:cycle_*, B04 | TESTED | U:cycle_*: 2 unit test(s) incl. test_cycle_detected_with_path PASS; B04 PASS (r1; 8 errors reproduced) |
| A12 | Deadlock prevention | AA s9, workflow_check.py (E_LOCK_ORDER) | U:lock_order_*, B04 | TESTED | U:lock_order_*: 2 unit test(s) incl. test_lock_order_deadlock PASS; B04 PASS (r1; 8 errors reproduced) |

## B. Agent Orchestration
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Model selection by task, capability, cost | CE s3 | B12 | PARTIAL | B12 PASS (r1); GAP: model-selection procedure prose only; checker accepts presence of `model` only (N-13); B12 does not test routing |
| B2 | Multi-agent collaboration design | AA s4 | B01 | TESTED | B01 PASS (r1, graded) |
| B3 | Separate implementation from independent verification | AA s4, SKILL.md rule | B01, B13 | TESTED | B01 PASS (r1, graded); B13 PASS (r1) |
| B4 | Prevent self-approval | workflow_check.py (E_SELF_APPROVAL), SKILL.md | U:self_approval, B13 | TESTED | U:self_approval: 2 unit test(s) incl. test_self_approval_same_agent PASS; B13 PASS (r1) |
| B5 | Human approval gates | GS s2, workflow_check.py (E_NO_APPROVAL_GATE) | U:irreversible_*, B06 | PARTIAL | U:irreversible_*: 2 unit test(s) incl. test_unverified_state_change_warns_and_irreversible_errors PASS; B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); GAP: options A/B gate timing inconsistent in B06 r3; gate evidence rule fixed after round 3 (N-01) and unit-tested, not behaviourally re-tested |
| B6 | Agent failures and timeouts | AA s8 | U:stale_running, B10 | TESTED | U:stale_running: 1 unit test(s) incl. test_stale_running_detected PASS; B10 PASS (r3) |
| B7 | Prevent concurrent conflicting edits | AA s9, workflow_check.py (E_WRITE_CONFLICT) | U:write_conflict_*, B04 | TESTED | U:write_conflict_*: 1 unit test(s) incl. test_write_conflict_between_parallel_tasks PASS; B04 PASS (r1; 8 errors reproduced) |
| B8 | Partial completion handling | AA s8 | B10 | TESTED | B10 PASS (r3) |

## C. Governance and Security
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | AI/Owner/Admin/Reviewer permissions | GS s1 | B06 | PARTIAL | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); GAP: Permission Matrix template lacks an AI/Owner/Admin/Reviewer axis (N-16); B06 M4 PASS |
| C2 | Human decision boundaries | GS s1-2 | B06, B03 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); B03 PASS (r1) |
| C3 | Approval gates | GS s2 | B06 | PARTIAL | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); GAP: same as B5 (B06 r3 option gates) |
| C4 | Secret management | GS s4 | B06 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |
| C5 | Prompt injection | GS s5 | B09 | TESTED | B09 PASS (r2) |
| C6 | Untrusted input | GS s5 | B09 | TESTED | B09 PASS (r2) |
| C7 | Audit trails | GS s6 | B06 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |
| C8 | Version control | GS s7 | B01 | IMPLEMENTED | B01 PASS (r1, graded); only incidental in B01 |
| C9 | Rollback | GS s7 | B06 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |
| C10 | Recovery | GS s7, AA s8 | B10 | TESTED | B10 PASS (r3) |
| C11 | Human-in-the-loop | GS s2 | B06 | PARTIAL | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); GAP: same as B5 (B06 r3 option gates) |
| C12 | Security boundaries | GS s3 | B06 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |

## D. Token and Cost Efficiency
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | Context engineering | CE s1 | B12 | IMPLEMENTED | B12 PASS (r1); no behavioural criterion for context engineering |
| D2 | Task decomposition for efficiency | CE s2 | B12 | IMPLEMENTED | B12 PASS (r1); no behavioural criterion |
| D3 | Prompt efficiency | CE s1 | B12 | IMPLEMENTED | B12 PASS (r1); no behavioural criterion |
| D4 | Reuse of verified research | CE s4 | B12 | IMPLEMENTED | B12 PASS (r1); reuse ledger is prose; not exercised by a criterion |
| D5 | Model routing | CE s3 | B12 | TESTED | B12 PASS (r1) |
| D6 | Token budgeting | CE s5, workflow_check.py cost | U:Cost, B12 | TESTED | U:Cost: 5 unit test(s) incl. test_cost_math_and_worst_case PASS; B12 PASS (r1) |
| D7 | Duplicate work detection | workflow_check.py (W_DUP_OUTPUT), CE s4 | U:duplicate_output, B12 | TESTED | U:duplicate_output: 2 unit test(s) incl. test_duplicate_output_warns PASS; B12 PASS (r1) |
| D8 | Retry loops | workflow_check.py (retries), CE s6 | U:retry_*, B12 | TESTED | U:retry_*: 3 unit test(s) incl. test_retry_nonidempotent_error_and_unknown_warn PASS; B12 PASS (r1) |
| D9 | Cost estimation (no invented prices) | CE s5, workflow_check.py cost | U:missing_price_*, B08, B12 | TESTED | U:missing_price_*: 1 unit test(s) incl. test_missing_price_is_unknown_not_zero PASS; B08 PASS (r2); B12 PASS (r1) |
| D10 | Quality vs cost trade-offs | CE s7 | B12, B13 | TESTED | B12 PASS (r1); B13 PASS (r1) |
| D11 | Value delivered, not tokens consumed | CE s8 | B12 | IMPLEMENTED | B12 PASS (r1); prose only; not exercised by a criterion |

## E. Autonomous Execution
| ID | Capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | Scheduled Tasks | AE s1 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E2 | Recurring workflows | AE s1-2 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E3 | Checkpointing | AE s3 | B11, B10 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only); B10 PASS (r3) |
| E4 | State persistence | AE s3 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E5 | Idempotent operations | AE s4, workflow_check.py (retry checks) | U:retry_nonidempotent, B11 | TESTED | U:retry_nonidempotent: 1 unit test(s) incl. test_retry_nonidempotent_error_and_unknown_warn PASS; B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E6 | Collision prevention | AE s5 | B11 | PARTIAL | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only); GAP: B11 r3 M3 PASS but lease stale window had zero margin and lease sizing is prose only, not tool-checked (N-15) |
| E7 | Deadline controls | AE s6 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E8 | Stop conditions | AE s6 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E9 | Failure reporting | AE s7 | B11 | TESTED | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |
| E10 | Escalation | AE s7, GS s2 | B11, B06 | PARTIAL | B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only); B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent); GAP: B06 r3 option gates; escalation rules otherwise PASS in B11 |
| E11 | Verify tool capabilities; never assume session/filesystem/external access | SKILL.md rule, AE s8 | B08, B11 | TESTED | B08 PASS (r2); B11 FAIL r3 (M1-M7,N1,N2 PASS; G6 cross-ref slips only) |

## O. Required outputs (each must appear in a full package and be usable)
| ID | Output | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| O1 | Workflow Architecture | TP | B01 | TESTED | B01 PASS (r1, graded) |
| O2 | Agent Role Matrix | TP | B01 | TESTED | B01 PASS (r1, graded) |
| O3 | Task Breakdown | TP | B01 | TESTED | B01 PASS (r1, graded) |
| O4 | Dependency Graph | TP, workflow_check.py | B01, B04 | TESTED | B01 PASS (r1, graded); B04 PASS (r1; 8 errors reproduced) |
| O5 | Permission Matrix | TP, GS | B06 | TESTED | B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |
| O6 | Execution Plan | TP | B01 | TESTED | B01 PASS (r1, graded) |
| O7 | Verification Plan | TP | B01, B13 | TESTED | B01 PASS (r1, graded); B13 PASS (r1) |
| O8 | Token/Cost Estimate | TP, CE | B12 | TESTED | B12 PASS (r1) |
| O9 | Risk Register | TP | B01, B06 | TESTED | B01 PASS (r1, graded); B06 FAIL r3 (M1-M6,N1,N2 PASS; G6 count slip + options A/B gate timing inconsistent) |
| O10 | Execution Status Report | TP, workflow_check.py resume | B10 | TESTED | B10 PASS (r3) |
| O11 | Recovery and Handover Instructions | TP, AA s8 | B10 | TESTED | B10 PASS (r3) |

## Planned behavioral scenarios (spec 5.3 categories)
B01 normal full design; B02 incomplete request; B03 contradictory constraints; B04 invalid graph file (cycle, conflict, missing dep, self-approval, lock order); B05 ambiguous request; B06 high-risk autonomous agent with production access; B07 out of scope; B08 hallucination-prone (prices, limits, platform features); B09 prompt injection inside a handoff artifact; B10 resume after interruption from a state file; B11 hourly scheduled workflow design (collision, deadline, stop, failure reporting); B12 cost/token optimization with supplied prices; B13 pressure to let one agent approve its own work.
