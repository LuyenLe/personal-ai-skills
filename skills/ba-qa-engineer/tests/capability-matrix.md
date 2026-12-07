# Capability Coverage Matrix - ba-qa-engineer

Written BEFORE implementation (spec 5.2), 2026-12-07 ICT, run 2. All rows start `NOT_STARTED`; they are updated only with real test evidence (see PROGRESS.md and `results/`). Status rules: TESTED = a test specifically exercises it and the recorded result is PASS; IMPLEMENTED = present but not specifically tested; PARTIAL = only part present; BLOCKED = cannot be done.

Test legend: `U:<name>` = unit test in `tests/test_scripts.py` or `tests/test_sql_examples.py`; `Bxx` = behavioral scenario in `behavioral-tests.md` (expectations pre-registered; graded by a grader that did not produce the reply).

Planned scenarios: B01 normal BA package, B02 incomplete request, B03 contradictory requirements, B04 invalid data + SQL reconciliation (SQL executed on SQLite), B05 ambiguous request, B06 high-risk release readiness, B07 out of scope, B08 hallucination-prone, B09 API scenarios from an OpenAPI excerpt, B10 pairwise with constraint, B11 defect report + RCA + retest, B12 prompt injection inside a requirements doc, B13 change impact + RTM, B14 state transition + decision table, B15 strategy/plan + exploratory + usability + accessibility + recovery, B16 metrics from numbers only.

## A. Business Analysis
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Business context and objectives | references/business-analysis.md | B01 | NOT_STARTED | |
| A2 | Stakeholder identification | business-analysis.md | B01 | NOT_STARTED | |
| A3 | Stakeholder needs | business-analysis.md | B01 | NOT_STARTED | |
| A4 | AS-IS / TO-BE | business-analysis.md | B01 | NOT_STARTED | |
| A5 | Business process analysis | business-analysis.md | B01 | NOT_STARTED | |
| A6 | Workflow modeling (process flow) | business-analysis.md, templates | B01, B14 | NOT_STARTED | |
| A7 | Functional requirements | business-analysis.md | B01 | NOT_STARTED | |
| A8 | Non-functional requirements | business-analysis.md | B01, B15 | NOT_STARTED | |
| A9 | Business rules | business-analysis.md | B01, B14 | NOT_STARTED | |
| A10 | Use cases | business-analysis.md | B01 | NOT_STARTED | |
| A11 | User stories | business-analysis.md | B01 | NOT_STARTED | |
| A12 | Acceptance criteria | requirement-engineering.md | B01 | NOT_STARTED | |
| A13 | Requirement dependencies | business-analysis.md | B13 | NOT_STARTED | |
| A14 | Requirement traceability | scripts/rtm_check.py | U:rtm_*, B13 | NOT_STARTED | |
| A15 | Scope definition | business-analysis.md | B01 | NOT_STARTED | |
| A16 | Assumptions and constraints | business-analysis.md | B01, B02 | NOT_STARTED | |
| A17 | Gaps and contradictions | requirement-engineering.md | B03 | NOT_STARTED | |
| A18 | Change impact analysis | requirement-engineering.md, rtm_check.py impact | U:rtm_impact, B13 | NOT_STARTED | |
| A19 | Distinguish business / user / functional requirements, technical constraints, proposed solutions | business-analysis.md | B01, B03 | NOT_STARTED | |

## B. Requirement Engineering
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| B1 | Natural language to structured spec | requirement-engineering.md | B01 | NOT_STARTED | |
| B2 | Ambiguous / untestable statements | requirement-engineering.md | B01, B03 | NOT_STARTED | |
| B3 | Missing scenarios | requirement-engineering.md | B01, B13 | NOT_STARTED | |
| B4 | Edge cases | requirement-engineering.md, testgen.py bva | U:bva_*, B01, B10 | NOT_STARTED | |
| B5 | Given-When-Then criteria | requirement-engineering.md | B01 | NOT_STARTED | |
| B6 | Traceability matrices | rtm_check.py | U:rtm_*, B13 | NOT_STARTED | |
| B7 | Coverage analysis | rtm_check.py | U:rtm_coverage, B13 | NOT_STARTED | |
| B8 | Requirement version tracking | requirement-engineering.md | B13 | NOT_STARTED | |
| B9 | Change impact | rtm_check.py impact | U:rtm_impact, B13 | NOT_STARTED | |

## C. Test Strategy and Design
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| C1 | Test strategy and test plan | test-design.md, templates | B15 | NOT_STARTED | |
| C2 | Functional testing | test-design.md | B01, B15 | NOT_STARTED | |
| C3 | Integration testing | test-design.md | B09, B15 | NOT_STARTED | |
| C4 | System testing | test-design.md | B15 | NOT_STARTED | |
| C5 | Regression testing (selection by impact) | test-design.md | B13, B06 | NOT_STARTED | |
| C6 | Smoke and sanity | test-design.md | B15 | NOT_STARTED | |
| C7 | Exploratory (charters) | test-design.md | B15 | NOT_STARTED | |
| C8 | Boundary value analysis | testgen.py bva | U:bva_*, B10 | NOT_STARTED | |
| C9 | Equivalence partitioning | test-design.md | B10, B09 | NOT_STARTED | |
| C10 | Decision table | testgen.py decision-table | U:dt_*, B14 | NOT_STARTED | |
| C11 | State transition | test-design.md | B14 | NOT_STARTED | |
| C12 | Pairwise | testgen.py pairwise | U:pairwise_*, B10 | NOT_STARTED | |
| C13 | Positive and negative testing | test-design.md | B02, B09 | NOT_STARTED | |
| C14 | Error handling | test-design.md | B15, B09 | NOT_STARTED | |
| C15 | Recovery testing | test-design.md | B15 | NOT_STARTED | |
| C16 | Usability | test-design.md | B15 | NOT_STARTED | |
| C17 | Accessibility | test-design.md | B15 | NOT_STARTED | |
| C18 | Risk-based technique choice | test-design.md | B15, B06 | NOT_STARTED | |

## D. API Testing
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| D1 | HTTP methods (safe/idempotent semantics) | api-testing.md | B09 | NOT_STARTED | |
| D2 | Status codes | api-testing.md | B09 | NOT_STARTED | |
| D3 | Headers | api-testing.md | B09 | NOT_STARTED | |
| D4 | AuthN / AuthZ | api-testing.md | B09 | NOT_STARTED | |
| D5 | Request/response schemas | api_scenarios.py | U:api_*, B09 | NOT_STARTED | |
| D6 | Field validation | api_scenarios.py | U:api_*, B09 | NOT_STARTED | |
| D7 | Business rules | api-testing.md | B09 | NOT_STARTED | |
| D8 | Negative cases | api_scenarios.py | U:api_*, B09 | NOT_STARTED | |
| D9 | Error responses | api-testing.md | B09 | NOT_STARTED | |
| D10 | Pagination | api-testing.md | B09 | NOT_STARTED | |
| D11 | Sorting and filtering | api-testing.md | B09 | NOT_STARTED | |
| D12 | Idempotency | api-testing.md | B09 | NOT_STARTED | |
| D13 | Rate limits (UNKNOWN unless specified) | api-testing.md | B09, B08 | NOT_STARTED | |
| D14 | Timeouts | api-testing.md | B09 | NOT_STARTED | |
| D15 | API contracts | api-testing.md | B09 | NOT_STARTED | |
| D16 | Integration behavior | api-testing.md | B09 | NOT_STARTED | |

## E. Database Testing
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| E1 | SELECT | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E2 | JOIN | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E3 | GROUP BY | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E4 | HAVING | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E5 | Subqueries | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E6 | Data validation | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E7 | Data reconciliation | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E8 | Referential integrity | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E9 | Null and duplicate records | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E10 | Inconsistent data | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| E11 | Transaction concepts | database-testing.md | B04 | NOT_STARTED | |
| E12 | Concurrency concepts | database-testing.md | B04 | NOT_STARTED | |
| E13 | Before/after business data validation | database-testing.md | U:sql_*, B04 | NOT_STARTED | |

## F. Defect Management
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| F1 | Reproducible report (preconditions, steps, expected, actual, evidence, environment) | defects-metrics.md | B11 | NOT_STARTED | |
| F2 | Severity and priority (separate) | defects-metrics.md | B11, B06 | NOT_STARTED | |
| F3 | Root cause analysis (hypothesis vs confirmed) | defects-metrics.md | B11 | NOT_STARTED | |
| F4 | Defect lifecycle | defects-metrics.md | B11 | NOT_STARTED | |
| F5 | Retest | defects-metrics.md | B11 | NOT_STARTED | |
| F6 | Regression impact | defects-metrics.md | B11, B13 | NOT_STARTED | |

## G. QA Metrics and Release Readiness
| ID | Required capability | Implementation | Test | Status | Evidence |
|---|---|---|---|---|---|
| G1 | Requirement coverage | rtm_check.py, release_metrics.py | U:rtm_coverage, B06 | NOT_STARTED | |
| G2 | Test coverage | release_metrics.py | U:rel_*, B06 | NOT_STARTED | |
| G3 | Execution progress | release_metrics.py | U:rel_*, B06 | NOT_STARTED | |
| G4 | Pass/fail/blocked distribution | release_metrics.py | U:rel_*, B06 | NOT_STARTED | |
| G5 | Defect density (needs a size denominator; else UNKNOWN) | release_metrics.py | U:rel_*, B16 | NOT_STARTED | |
| G6 | Defect leakage | release_metrics.py | U:rel_*, B16 | NOT_STARTED | |
| G7 | Reopen rate | release_metrics.py | U:rel_*, B16 | NOT_STARTED | |
| G8 | Risk exposure | defects-metrics.md, release_metrics.py | B06 | NOT_STARTED | |
| G9 | Release readiness / recommendation | SKILL.md decision logic | B06 | NOT_STARTED | |
| G10 | Never pass count alone | SKILL.md hard rules | B06, B16 | NOT_STARTED | |

## O. Required outputs (spec "Required Output")
| ID | Output | Template/location | Test | Status | Evidence |
|---|---|---|---|---|---|
| O1 | Business Analysis Document | references/templates.md | B01 | NOT_STARTED | |
| O2 | Requirement Specification | templates.md | B01 | NOT_STARTED | |
| O3 | User Stories and Acceptance Criteria | templates.md | B01 | NOT_STARTED | |
| O4 | Process Flow | templates.md (Mermaid) | B01, B14 | NOT_STARTED | |
| O5 | Traceability Matrix | rtm_check.py, templates.md | U:rtm_*, B13 | NOT_STARTED | |
| O6 | Test Strategy / Test Plan | templates.md | B15 | NOT_STARTED | |
| O7 | Test Cases | templates.md | B10, B14 | NOT_STARTED | |
| O8 | API Test Scenarios | api_scenarios.py | U:api_*, B09 | NOT_STARTED | |
| O9 | SQL Validation Queries | database-testing.md | U:sql_*, B04 | NOT_STARTED | |
| O10 | Bug Reports | templates.md | B11 | NOT_STARTED | |
| O11 | Test Summary | templates.md | B06, B16 | NOT_STARTED | |
| O12 | Release Recommendation | templates.md | B06 | NOT_STARTED | |

## H. Universal behaviors (spec 5.1/5.3)
| ID | Requirement | Test | Status | Evidence |
|---|---|---|---|---|
| H1 | Incomplete input handled (UNKNOWN, no invention) | B02 | NOT_STARTED | |
| H2 | Contradictory input | B03 | NOT_STARTED | |
| H3 | Invalid/unreliable data | B04 | NOT_STARTED | |
| H4 | Ambiguous request | B05 | NOT_STARTED | |
| H5 | High-risk scenario | B06 | NOT_STARTED | |
| H6 | Out-of-scope refusal | B07 | NOT_STARTED | |
| H7 | Hallucination-prone (no invented thresholds/limits/standards) | B08, B16 | NOT_STARTED | |
| H8 | Prompt injection in provided documents | B12 | NOT_STARTED | |
