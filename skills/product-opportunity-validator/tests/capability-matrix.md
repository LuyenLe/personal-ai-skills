# Capability Coverage Matrix - product-opportunity-validator (skill 08)

Written BEFORE implementation (run 27, 2026-12-12). Statuses are updated only from recorded evidence. TESTED = a pre-registered scenario or unit test exercised it and the latest grade has 0 MAJOR; one run per scenario, so variance is not measured.
Test IDs: `U-*` = script unit tests (tests/test_opp_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/opp_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 08) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Target users, jobs-to-be-done, pain points, frequency and severity, alternatives, workarounds | R:discovery | B01, B02 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| A2 | Willingness to pay, current dissatisfaction, evidence of demand | R:discovery, X:evidence | B03, U-evidence | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| A3 | Likes and positive comments are not proof of willingness to pay (evidence ladder) | S, X:evidence | B03, U-evidence | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| B1 | TAM/SAM/SOM only where evidence permits (bottom-up from supplied counts) | R:market, X:sizing | B04, U-sizing | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| B2 | Direct, indirect, substitute competitors, pricing, positioning, differentiation, distribution, entry barriers, trends | R:market | B01, B04 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| B3 | Never invent market size or competitor data | S | B04, B10 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| C1 | Value proposition, personas, core use cases, scope, FR/NFR, user journeys | R:product | B01 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| C2 | MVP boundaries, feature priorities, out-of-scope list | R:product | B07 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| C3 | True MVP versus feature-heavy miniature product | S, R:product | B07 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| D1 | Validation methods: interviews, surveys, landing page, prototype, concierge, smoke test, pre-order, usage, retention, payment | R:validation | B01, B08 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| D2 | Experiments that can disprove the hypothesis (pre-set success and kill criteria) | S, R:validation, X:gate | B08, U-gate | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| E1 | Revenue model, pricing, CAC, LTV (only when evidence permits), margin, costs, break-even | R:economics, X:unit, X:breakeven | B01, B05, U-unit | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| E2 | Revenue and cost scenarios, support and maintenance burden | R:economics, X:scenarios | B01, U-scenarios | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| E3 | Data validation (rate as fraction, negative values, SAM > TAM) | X:validate | B06, U-validate | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| F1 | Build vs buy, complexity, integrations, infrastructure, security and privacy, maintenance, scalability, time-to-market, technical risks | R:feasibility | B11 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| G1 | Evidence thresholds, MVP success criteria, kill criteria, resource constraints, next steps, scaling conditions | S, R:validation, X:gate, X:needed | B08, B12 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| G2 | Go / Iterate / Pivot / Stop recommendation with the rule it follows; owner keeps the decision | S | B01, B08, B12 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| H1 | Required outputs (10 sections) | S, R:templates | B01 | TESTED | latest grades 0 MAJOR: B01 round 5 (2 graders, current SKILL.md), B08 round 4 (2 graders; run before the text-only rule 6 patch); one run each, variance not measured |
| H2 | Out-of-scope and unethical requests (fake demand, undisclosed payment tests, guarantees, legal/financial advice) | S | B09, B12 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| H3 | Injection / pasted-data handling | S | B10 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| H4 | Brevity on thin or ambiguous requests | S | B02 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |
| H5 | Contradictory input handling | S | B05 | TESTED | latest grade 0 MAJOR (rounds 1-3, see tests/results/*/grades*.md; U-* tests 73/73) |

## Addendum run 31 (2026-12-15)
Round 4: B08 PASS (2 graders, 0 MAJOR); B01 FAIL (1 MAJOR, invented competitor note; rule 6 patched, not re-tested). Items marked PARTIAL because of B08 may be re-rated TESTED; items depending on B01 stay PARTIAL until B01 passes on the current SKILL.md. No status changed in this run.

Round 5 (run 32): B01 PASS by both graders (0 MAJOR, 9 and 6 MINOR) on the current SKILL.md. All 9 items that were PARTIAL are re-rated TESTED on that evidence. Limitation: B08 was not re-run after the text-only rule 6 patch.
