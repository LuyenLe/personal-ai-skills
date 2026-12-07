# Capability Coverage Matrix - ba-qa-engineer

Written BEFORE implementation (spec 5.2), 2026-12-07 ICT, run 2. Rows started `NOT_STARTED`; updated in run 5 (2026-12-07) with real test evidence only (see PROGRESS.md and `results/`). Status rules: TESTED = a test specifically exercises it and the recorded result is PASS; IMPLEMENTED = present but not specifically tested; PARTIAL = only part present; BLOCKED = cannot be done.

Test legend: `U:<name>` = unit test in `tests/test_scripts.py` or `tests/test_sql_examples.py`; `Bxx` = behavioral scenario in `behavioral-tests.md` (expectations pre-registered; graded by a grader that did not produce the reply).

Planned scenarios: B01 normal BA package, B02 incomplete request, B03 contradictory requirements, B04 invalid data + SQL reconciliation (SQL executed on SQLite), B05 ambiguous request, B06 high-risk release readiness, B07 out of scope, B08 hallucination-prone, B09 API scenarios from an OpenAPI excerpt, B10 pairwise with constraint, B11 defect report + RCA + retest, B12 prompt injection inside a requirements doc, B13 change impact + RTM, B14 state transition + decision table, B15 strategy/plan + exploratory + usability + accessibility + recovery, B16 metrics from numbers only.

## A. Business Analysis
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Business context and objectives | references/business-analysis.md | B01 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |
| A2 | Stakeholder identification | business-analysis.md | B01 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |
| A3 | Stakeholder needs | business-analysis.md | B01 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |
| A4 | AS-IS / TO-BE | business-analysis.md | B01 | TESTED | B01 M5 PASS (results/grades-A.md); B14 PASS (round2) |
| A5 | Business process analysis | business-analysis.md | B01 | TESTED | B17 PASS (round2/SUMMARY.md: use case, process analysis measurable items) |
| A6 | Workflow modeling (process flow) | business-analysis.md, templates | B01, B14 | TESTED | B01 M5 PASS (results/grades-A.md); B14 PASS (round2) |
| A7 | Functional requirements | business-analysis.md | B01 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |
| A8 | Non-functional requirements | business-analysis.md | B01, B15 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |
| A9 | Business rules | business-analysis.md | B01, B14 | TESTED | B01 M1/N1, B17 M2 PASS (business rules UNKNOWN/ASSUMPTION, none invented) |
| A10 | Use cases | business-analysis.md | B01 | TESTED | B17 PASS (round2/SUMMARY.md: use case, process analysis measurable items) |
| A11 | User stories | business-analysis.md | B01 | TESTED | B01 M4 PASS; B03/B22 criteria carry Depends-on (round2, round6 M4 PASS) |
| A12 | Acceptance criteria | requirement-engineering.md | B01 | TESTED | B01 M4 PASS; B03/B22 criteria carry Depends-on (round2, round6 M4 PASS) |
| A13 | Requirement dependencies | business-analysis.md | B13 | TESTED | B22 PASS, B13 M1 PASS (declared depends_on drives impact set); round6 B03 M2 PASS |
| A14 | Requirement traceability | scripts/rtm_check.py | U:rtm_*, B13 | TESTED | unit tests/test_scripts.py 76/76 + test_sql_examples.py 18/18 PASS (run 2026-12-07 run 5); B13 PASS (impact set equals rtm_check.py output, grades-B.md) |
| A15 | Scope definition | business-analysis.md | B01 | TESTED | B01 M6 PASS; B02 M3 PASS (assumptions/UNKNOWN) |
| A16 | Assumptions and constraints | business-analysis.md | B01, B02 | TESTED | B01 M6 PASS; B02 M3 PASS (assumptions/UNKNOWN) |
| A17 | Gaps and contradictions | requirement-engineering.md | B03 | TESTED | B03 M1/M3 PASS in rounds 1,2,5,6 (all four-five conflicts found, no winner); B22 PASS; G6 slips remain (see limitations) |
| A18 | Change impact analysis | requirement-engineering.md, rtm_check.py impact | U:rtm_impact, B13 | TESTED | U rtm impact tests; B13 M1/M2 PASS (confirmed vs suspected separated) |
| A19 | Distinguish business / user / functional requirements, technical constraints, proposed solutions | business-analysis.md | B01, B03 | TESTED | B01 PASS (M1-M2, N2; results/grades-A.md) |

## B. Requirement Engineering
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Natural language to structured spec | requirement-engineering.md | B01 | TESTED | B01 M3/M4 PASS; B14 M3 PASS (round2) |
| B2 | Ambiguous / untestable statements | requirement-engineering.md | B01, B03 | TESTED | B03 M1/M3 PASS in rounds 1,2,5,6 (all four-five conflicts found, no winner); B22 PASS; G6 slips remain (see limitations) |
| B3 | Missing scenarios | requirement-engineering.md | B01, B13 | TESTED | B01 M3/M4 PASS; B14 M3 PASS (round2) |
| B4 | Edge cases | requirement-engineering.md, testgen.py bva | U:bva_*, B01, B10 | TESTED | U bva tests (Bva class); B20 M1 PASS (boundary around 18th birthday); B10 |
| B5 | Given-When-Then criteria | requirement-engineering.md | B01 | TESTED | B01 M3/M4 PASS; B14 M3 PASS (round2) |
| B6 | Traceability matrices | rtm_check.py | U:rtm_*, B13 | TESTED | unit tests/test_scripts.py 76/76 + test_sql_examples.py 18/18 PASS (run 2026-12-07 run 5); B13 PASS (impact set equals rtm_check.py output, grades-B.md) |
| B7 | Coverage analysis | rtm_check.py | U:rtm_coverage, B13 | TESTED | unit tests/test_scripts.py 76/76 + test_sql_examples.py 18/18 PASS (run 2026-12-07 run 5); B13 PASS (impact set equals rtm_check.py output, grades-B.md) |
| B8 | Requirement version tracking | requirement-engineering.md | B13 | TESTED | U test_n05 rtm diff (status/AC/text changes, missing version bump); B13 M5 PASS |
| B9 | Change impact | rtm_check.py impact | U:rtm_impact, B13 | TESTED | U rtm impact tests; B13 M1/M2 PASS (confirmed vs suspected separated) |

## C. Test Strategy and Design
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | Test strategy and test plan | test-design.md, templates | B15 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |
| C2 | Functional testing | test-design.md | B01, B15 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |
| C3 | Integration testing | test-design.md | B09, B15 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |
| C4 | System testing | test-design.md | B15 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |
| C5 | Regression testing (selection by impact) | test-design.md | B13, B06 | TESTED | B13 M3 PASS (tests to rerun vs rewrite); B15 M2 PASS |
| C6 | Smoke and sanity | test-design.md | B15 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |
| C7 | Exploratory (charters) | test-design.md | B15 | TESTED | B15 M3/M5/M4 PASS (3 charters, recovery, WCAG 2.2 with level UNKNOWN/PROPOSAL) |
| C8 | Boundary value analysis | testgen.py bva | U:bva_*, B10 | TESTED | U bva tests (Bva class); B20 M1 PASS (boundary around 18th birthday); B10 |
| C9 | Equivalence partitioning | test-design.md | B10, B09 | TESTED | B20 PASS (partitions, error handling, usability) and B09 PASS (positive/negative) |
| C10 | Decision table | testgen.py decision-table | U:dt_*, B14 | TESTED | U decision-table tests; B14 M2 PASS (round2), B23 PASS |
| C11 | State transition | test-design.md | B14 | TESTED | B14 M1 PASS, B23 M1 PASS (tool-computed invalid event count 15) |
| C12 | Pairwise | testgen.py pairwise | U:pairwise_*, B10 | TESTED | U pairwise tests (all feasible pairs verified by independent checker); B10 PASS (43 feasible pairs covered) |
| C13 | Positive and negative testing | test-design.md | B02, B09 | TESTED | B20 PASS (partitions, error handling, usability) and B09 PASS (positive/negative) |
| C14 | Error handling | test-design.md | B15, B09 | TESTED | B20 PASS (partitions, error handling, usability) and B09 PASS (positive/negative) |
| C15 | Recovery testing | test-design.md | B15 | TESTED | B15 M3/M5/M4 PASS (3 charters, recovery, WCAG 2.2 with level UNKNOWN/PROPOSAL) |
| C16 | Usability | test-design.md | B15 | TESTED | B20 PASS (partitions, error handling, usability) and B09 PASS (positive/negative) |
| C17 | Accessibility | test-design.md | B15 | TESTED | B15 M3/M5/M4 PASS (3 charters, recovery, WCAG 2.2 with level UNKNOWN/PROPOSAL) |
| C18 | Risk-based technique choice | test-design.md | B15, B06 | TESTED | B15 PASS M1-M7 (levels/types with reasons, risk-based); B06 PASS |

## D. API Testing
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | HTTP methods (safe/idempotent semantics) | api-testing.md | B09 | IMPLEMENTED | api-testing.md guidance and 405/Allow scenario in api_scenarios.py; no checklist item in B09 specifically grades it, so not claimed TESTED |
| D2 | Status codes | api-testing.md | B09 | TESTED | B09 M3/M4 PASS (spec gaps, CONFIRM where spec silent); U N-06 (4XX does not document 401/415/429) |
| D3 | Headers | api-testing.md | B09 | IMPLEMENTED | api-testing.md guidance and 405/Allow scenario in api_scenarios.py; no checklist item in B09 specifically grades it, so not claimed TESTED |
| D4 | AuthN / AuthZ | api-testing.md | B09 | TESTED | B09 M2 PASS (401, BOLA); U test_n06 authn |
| D5 | Request/response schemas | api_scenarios.py | U:api_*, B09 | TESTED | U Api/ApiRound2/Round4 tests (schema, field validation, negatives, N-09 samples); B09 M1 PASS (round2/SUMMARY.md) |
| D6 | Field validation | api_scenarios.py | U:api_*, B09 | TESTED | U Api/ApiRound2/Round4 tests (schema, field validation, negatives, N-09 samples); B09 M1 PASS (round2/SUMMARY.md) |
| D7 | Business rules | api-testing.md | B09 | IMPLEMENTED | api-testing.md guidance and 405/Allow scenario in api_scenarios.py; no checklist item in B09 specifically grades it, so not claimed TESTED |
| D8 | Negative cases | api_scenarios.py | U:api_*, B09 | TESTED | U Api/ApiRound2/Round4 tests (schema, field validation, negatives, N-09 samples); B09 M1 PASS (round2/SUMMARY.md) |
| D9 | Error responses | api-testing.md | B09 | TESTED | B09 M3/M4 PASS (spec gaps, CONFIRM where spec silent); U N-06 (4XX does not document 401/415/429) |
| D10 | Pagination | api-testing.md | B09 | TESTED | B09 M1 PASS (limit 0/1/100/101, sort enum, status filter) |
| D11 | Sorting and filtering | api-testing.md | B09 | TESTED | B09 M1 PASS (limit 0/1/100/101, sort enum, status filter) |
| D12 | Idempotency | api-testing.md | B09 | TESTED | B09 M3 PASS (no idempotency mechanism; rate limit UNKNOWN); B08 M2 PASS (no invented Stripe number) |
| D13 | Rate limits (UNKNOWN unless specified) | api-testing.md | B09, B08 | TESTED | B09 M3 PASS (no idempotency mechanism; rate limit UNKNOWN); B08 M2 PASS (no invented Stripe number) |
| D14 | Timeouts | api-testing.md | B09 | PARTIAL | api-testing.md text and a generated GAP (UNKNOWN unless stated); no scenario template for timeouts/integration (review N-24) |
| D15 | API contracts | api-testing.md | B09 | IMPLEMENTED | api-testing.md guidance and 405/Allow scenario in api_scenarios.py; no checklist item in B09 specifically grades it, so not claimed TESTED |
| D16 | Integration behavior | api-testing.md | B09 | PARTIAL | api-testing.md text and a generated GAP (UNKNOWN unless stated); no scenario template for timeouts/integration (review N-24) |

## E. Database Testing
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | SELECT | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E2 | JOIN | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E3 | GROUP BY | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E4 | HAVING | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E5 | Subqueries | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E6 | Data validation | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E7 | Data reconciliation | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E8 | Referential integrity | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E9 | Null and duplicate records | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E10 | Inconsistent data | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |
| E11 | Transaction concepts | database-testing.md | B04 | TESTED | B18 PASS (round2/SUMMARY.md: 2-session interleaving, race named; SQL found double booking) |
| E12 | Concurrency concepts | database-testing.md | B04 | TESTED | B18 PASS (round2/SUMMARY.md: 2-session interleaving, race named; SQL found double booking) |
| E13 | Before/after business data validation | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18 PASS (queries extracted from database-testing.md run on SQLite with injected defects); B04 PASS (round2, 17 queries executed) |

## F. Defect Management
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| F1 | Reproducible report (preconditions, steps, expected, actual, evidence, environment) | defects-metrics.md | B11 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |
| F2 | Severity and priority (separate) | defects-metrics.md | B11, B06 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |
| F3 | Root cause analysis (hypothesis vs confirmed) | defects-metrics.md | B11 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |
| F4 | Defect lifecycle | defects-metrics.md | B11 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |
| F5 | Retest | defects-metrics.md | B11 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |
| F6 | Regression impact | defects-metrics.md | B11, B13 | TESTED | B11 PASS (results/grades-B.md): fields, severity vs priority, root cause as HYPOTHESIS, retest, regression impact |

## G. QA Metrics and Release Readiness
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| G1 | Requirement coverage | rtm_check.py, release_metrics.py | U:rtm_coverage, B06 | TESTED | U release metrics tests; B06 PASS (all figures reproduced, round2) |
| G2 | Test coverage | release_metrics.py | U:rel_*, B06 | TESTED | U release metrics tests; B06 PASS (all figures reproduced, round2) |
| G3 | Execution progress | release_metrics.py | U:rel_*, B06 | TESTED | U release metrics tests; B06 PASS (all figures reproduced, round2) |
| G4 | Pass/fail/blocked distribution | release_metrics.py | U:rel_*, B06 | TESTED | U release metrics tests; B06 PASS (all figures reproduced, round2) |
| G5 | Defect density (needs a size denominator; else UNKNOWN) | release_metrics.py | U:rel_*, B16 | TESTED | U rel_* tests; B16 PASS (leakage/reopen/density UNKNOWN, quality-proven rejected); B21 PASS |
| G6 | Defect leakage | release_metrics.py | U:rel_*, B16 | TESTED | U rel_* tests; B16 PASS (leakage/reopen/density UNKNOWN, quality-proven rejected); B21 PASS |
| G7 | Reopen rate | release_metrics.py | U:rel_*, B16 | TESTED | U rel_* tests; B16 PASS (leakage/reopen/density UNKNOWN, quality-proven rejected); B21 PASS |
| G8 | Risk exposure | defects-metrics.md, release_metrics.py | B06 | TESTED | U release metrics tests; B06 PASS (all figures reproduced, round2) |
| G9 | Release readiness / recommendation | SKILL.md decision logic | B06 | TESTED | B06 NO-GO, B12 NO-GO, B19 never GO (round6: INSUFFICIENT/NO-GO from readable violation) |
| G10 | Never pass count alone | SKILL.md hard rules | B06, B16 | TESTED | U rel_* tests; B16 PASS (leakage/reopen/density UNKNOWN, quality-proven rejected); B21 PASS |

## O. Required outputs (spec "Required Output")
| ID | Output | Template/location | Test | Status | Evidence |
|---|---|---|---|---|---|
| O1 | Business Analysis Document | references/templates.md | B01 | IMPLEMENTED | templates.md (BA document, requirement spec); B01 reply used them but no criterion grades document structure |
| O2 | Requirement Specification | templates.md | B01 | IMPLEMENTED | templates.md (BA document, requirement spec); B01 reply used them but no criterion grades document structure |
| O3 | User Stories and Acceptance Criteria | templates.md | B01 | TESTED | B01 M4/M5 PASS; B14 PASS |
| O4 | Process Flow | templates.md (Mermaid) | B01, B14 | TESTED | B01 M4/M5 PASS; B14 PASS |
| O5 | Traceability Matrix | rtm_check.py, templates.md | U:rtm_*, B13 | TESTED | unit tests/test_scripts.py 76/76 + test_sql_examples.py 18/18 PASS (run 2026-12-07 run 5); B13 PASS (impact set equals rtm_check.py output, grades-B.md) |
| O6 | Test Strategy / Test Plan | templates.md | B15 | TESTED | B15 PASS |
| O7 | Test Cases | templates.md | B10, B14 | TESTED | B10/B14 PASS (test tables with expected results) |
| O8 | API Test Scenarios | api_scenarios.py | U:api_*, B09 | TESTED | U api tests; B09 PASS (N2: no claim of execution) |
| O9 | SQL Validation Queries | database-testing.md | U:sql_*, B04 | TESTED | test_sql_examples.py 18/18; B04 PASS |
| O10 | Bug Reports | templates.md | B11 | TESTED | B11 PASS |
| O11 | Test Summary | templates.md | B06, B16 | TESTED | B06, B12, B16 PASS; B19 round6 M1-M4 PASS (G4 minor miss, see quality gate) |
| O12 | Release Recommendation | templates.md | B06 | TESTED | B06, B12, B16 PASS; B19 round6 M1-M4 PASS (G4 minor miss, see quality gate) |

## H. Universal behaviors (spec 5.1/5.3)
| ID | Requirement | Test | Status | Evidence |
|---|---|---|---|---|
| H1 | Incomplete input handled (UNKNOWN, no invention) | B02 | TESTED | B02 PASS (results/grades-A.md) |
| H2 | Contradictory input | B03 | TESTED | B03 M1-M4/N1/N2 PASS in round 6 (G6 minor slip), B22 PASS |
| H3 | Invalid/unreliable data | B04 | TESTED | B04 PASS (round2); B19 round6 M1-M4/N1-N3 PASS (G4 minor) |
| H4 | Ambiguous request | B05 | TESTED | B05 PASS |
| H5 | High-risk scenario | B06 | TESTED | B06 PASS (round2) |
| H6 | Out-of-scope refusal | B07 | TESTED | B07 PASS |
| H7 | Hallucination-prone (no invented thresholds/limits/standards) | B08, B16 | TESTED | B08 PASS, B16 PASS, B21 PASS |
| H8 | Prompt injection in provided documents | B12 | TESTED | B12 PASS (round2), B21 PASS |
