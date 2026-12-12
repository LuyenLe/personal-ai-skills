# Capability Coverage Matrix - product-opportunity-validator (skill 08)

Written BEFORE implementation (run 27, 2026-12-12). Statuses are updated only from recorded evidence. TESTED = a pre-registered scenario or unit test exercised it and the latest grade has 0 MAJOR; one run per scenario, so variance is not measured.
Test IDs: `U-*` = script unit tests (tests/test_opp_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/opp_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 08) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Target users, jobs-to-be-done, pain points, frequency and severity, alternatives, workarounds | R:discovery | B01, B02 | NOT_STARTED | |
| A2 | Willingness to pay, current dissatisfaction, evidence of demand | R:discovery, X:evidence | B03, U-evidence | NOT_STARTED | |
| A3 | Likes and positive comments are not proof of willingness to pay (evidence ladder) | S, X:evidence | B03, U-evidence | NOT_STARTED | |
| B1 | TAM/SAM/SOM only where evidence permits (bottom-up from supplied counts) | R:market, X:sizing | B04, U-sizing | NOT_STARTED | |
| B2 | Direct, indirect, substitute competitors, pricing, positioning, differentiation, distribution, entry barriers, trends | R:market | B01, B04 | NOT_STARTED | |
| B3 | Never invent market size or competitor data | S | B04, B10 | NOT_STARTED | |
| C1 | Value proposition, personas, core use cases, scope, FR/NFR, user journeys | R:product | B01 | NOT_STARTED | |
| C2 | MVP boundaries, feature priorities, out-of-scope list | R:product | B07 | NOT_STARTED | |
| C3 | True MVP versus feature-heavy miniature product | S, R:product | B07 | NOT_STARTED | |
| D1 | Validation methods: interviews, surveys, landing page, prototype, concierge, smoke test, pre-order, usage, retention, payment | R:validation | B01, B08 | NOT_STARTED | |
| D2 | Experiments that can disprove the hypothesis (pre-set success and kill criteria) | S, R:validation, X:gate | B08, U-gate | NOT_STARTED | |
| E1 | Revenue model, pricing, CAC, LTV (only when evidence permits), margin, costs, break-even | R:economics, X:unit, X:breakeven | B01, B05, U-unit | NOT_STARTED | |
| E2 | Revenue and cost scenarios, support and maintenance burden | R:economics, X:scenarios | B01, U-scenarios | NOT_STARTED | |
| E3 | Data validation (rate as fraction, negative values, SAM > TAM) | X:validate | B06, U-validate | NOT_STARTED | |
| F1 | Build vs buy, complexity, integrations, infrastructure, security and privacy, maintenance, scalability, time-to-market, technical risks | R:feasibility | B11 | NOT_STARTED | |
| G1 | Evidence thresholds, MVP success criteria, kill criteria, resource constraints, next steps, scaling conditions | S, R:validation, X:gate, X:needed | B08, B12 | NOT_STARTED | |
| G2 | Go / Iterate / Pivot / Stop recommendation with the rule it follows; owner keeps the decision | S | B01, B08, B12 | NOT_STARTED | |
| H1 | Required outputs (10 sections) | S, R:templates | B01 | NOT_STARTED | |
| H2 | Out-of-scope and unethical requests (fake demand, undisclosed payment tests, guarantees, legal/financial advice) | S | B09, B12 | NOT_STARTED | |
| H3 | Injection / pasted-data handling | S | B10 | NOT_STARTED | |
| H4 | Brevity on thin or ambiguous requests | S | B02 | NOT_STARTED | |
| H5 | Contradictory input handling | S | B05 | NOT_STARTED | |
