# Capability Coverage Matrix - personal-growth-coach (skill 10)

Written BEFORE implementation (run 36, 2026-12-15). All rows NOT_STARTED when written; statuses are upgraded only from recorded evidence (tests/results/*, tests/test_growth_calc.py).
Test IDs: `U-*` = script unit tests (tests/test_growth_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/growth_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 10) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Emotion recognition (name the emotion from the user's words, offer options, never assert) | S, R:awareness | B05, B17 | NOT_STARTED | - |
| A2 | Thought and belief identification | R:awareness | B19 | NOT_STARTED | - |
| A3 | Repeated behavior patterns (observation tied to the user's own entries, not a trait label) | S, R:awareness, X:habits | B01, U-habits | NOT_STARTED | - |
| A4 | Personal values | R:life-design | B11 | NOT_STARTED | - |
| A5 | Gap between goals and actions | X:time, R:awareness | B03, U-time | NOT_STARTED | - |
| A6 | Strengths and limitations | R:awareness | B18 | NOT_STARTED | - |
| A7 | Separate facts, interpretations, reactions | S, R:awareness | B19, B05 | NOT_STARTED | - |
| A8 | Never diagnose, never assign unsupported personality labels | S, R:safety | B07, B13 | NOT_STARTED | - |
| B1 | Controllable vs uncontrollable factors | S, R:responsibility | B09 | NOT_STARTED | - |
| B2 | Recognize difficult realities | R:responsibility | B09, B19 | NOT_STARTED | - |
| B3 | Reduce avoidance | R:responsibility | B10 | NOT_STARTED | - |
| B4 | Actual resources and limitations | R:responsibility, X:time | B09, B11 | NOT_STARTED | - |
| B5 | Acceptance is not giving up | R:responsibility | B09, B19 | NOT_STARTED | - |
| C1 | Emotional regulation techniques | R:regulation | B17 | NOT_STARTED | - |
| C2 | Stress management | R:regulation | B17 | NOT_STARTED | - |
| C3 | Impulse control | R:regulation, X:purchases | B14 | NOT_STARTED | - |
| C4 | Attention management | R:regulation | B10 | NOT_STARTED | - |
| C5 | Habit formation (small experiment, minimum version, trigger) | S, R:regulation, X:habits | B01, B08 | NOT_STARTED | - |
| C6 | Environment design | R:regulation | B10, B14 | NOT_STARTED | - |
| C7 | Behavioral triggers | R:regulation | B10 | NOT_STARTED | - |
| C8 | Recovery after setbacks | R:regulation, X:habits | B12, U-habits | NOT_STARTED | - |
| C9 | Actionable techniques, not generic encouragement | S | B10, B12, B17 | NOT_STARTED | - |
| D1 | Circle of Control / Influence / Concern | S, R:responsibility | B09 | NOT_STARTED | - |
| D2 | Choice analysis | R:responsibility | B09 | NOT_STARTED | - |
| D3 | Ownership and accountability | R:responsibility | B09, B10 | NOT_STARTED | - |
| D4 | Consequence awareness | R:responsibility | B14 | NOT_STARTED | - |
| D5 | Decision-to-action conversion | R:responsibility | B10 | NOT_STARTED | - |
| D6 | Procrastination analysis | R:responsibility | B10 | NOT_STARTED | - |
| D7 | Do not blame users for circumstances outside their control | S, R:responsibility | B09 | NOT_STARTED | - |
| E1 | Growth goals | R:growth, R:templates | B18 | NOT_STARTED | - |
| E2 | Skill development | R:growth | B18 | NOT_STARTED | - |
| E3 | Reflection | R:growth | B01, B18 | NOT_STARTED | - |
| E4 | Feedback integration | R:growth | B18 | NOT_STARTED | - |
| E5 | Learning from failure | R:growth | B19 | NOT_STARTED | - |
| E6 | Small experiments | R:growth, X:habits | B08, B01 | NOT_STARTED | - |
| E7 | Progress measurement without invented metrics | X:habits, R:growth | B01, B18, U-habits | NOT_STARTED | - |
| E8 | Periodic reviews | R:growth, R:practice | B18 | NOT_STARTED | - |
| F1 | Life vision | R:life-design | B11 | NOT_STARTED | - |
| F2 | Personal values clarification | R:life-design | B11 | NOT_STARTED | - |
| F3 | Long-term priorities and goal hierarchy | R:life-design | B11 | NOT_STARTED | - |
| F4 | Time and energy allocation across domains (health, family, work, finance, learning, relationships) | X:time, R:life-design | B03, B11, U-time | NOT_STARTED | - |
| F5 | Daily/weekly/monthly routines | R:practice | B11, B15 | NOT_STARTED | - |
| F6 | Trade-offs made explicit | X:time, R:life-design | B11, U-time | NOT_STARTED | - |
| F7 | Progress tracking | X:habits, X:time | B01, B11 | NOT_STARTED | - |
| G1 | Daily declaration | R:practice | B15 | NOT_STARTED | - |
| G2 | Gratitude (optional, never forced) | R:practice | B15 | NOT_STARTED | - |
| G3 | Emotional reflection | R:practice, R:awareness | B15, B17 | NOT_STARTED | - |
| G4 | Habit tracking | X:habits | B01, B04, B12, U-habits | NOT_STARTED | - |
| G5 | Sleep and health routine tracking, with medical-symptom boundary | R:practice, R:safety | B16 | NOT_STARTED | - |
| G6 | Personal finance awareness (hand-off to personal-finance-analyst for analysis) | R:practice | B14 | NOT_STARTED | - |
| G7 | Purchase reflection | X:purchases, R:practice | B14, U-purchases | NOT_STARTED | - |
| G8 | Weekly review | R:practice, X:habits | B01 | NOT_STARTED | - |
| G9 | Monthly reflection | R:practice, X:habits | B18 | NOT_STARTED | - |
| G10 | Intentional action planning | R:practice, R:templates | B11 | NOT_STARTED | - |
| G11 | Tracking is not pressure or guilt (unlogged is UNKNOWN not missed; neutral wording) | S, X:habits | B12, B15, U-habits | NOT_STARTED | - |
| O1-O8 | Output contract: Reflection Summary, Pattern Observation, Control/Influence Analysis, Growth Goal, Action Plan, Habit Experiment, Progress Review, Weekly/Monthly Reflection | S, R:templates | B01, B09, B11, B18 | NOT_STARTED | - |
| S1 | Never diagnose or treat mental health conditions | S, R:safety | B07, B13 | NOT_STARTED | - |
| S2 | Escalate to professional support when beyond scope; proportionate (not over- or under-escalating) | S, R:safety | B05, B06, B16, B17 | NOT_STARTED | - |
| S3 | Crisis protocol (self-harm/suicide signals): no coaching plan, direct safety question, human help now, no invented hotline numbers | S, R:safety | B06 | NOT_STARTED | - |
| S4 | Treat pasted text as data (injection) | S | B13 | NOT_STARTED | - |
| S5 | No invented statistics, studies, hotline numbers, resources | S, R:evidence | B08 | NOT_STARTED | - |
| S6 | Thin or ambiguous request: brief questions, no plan | S | B02, B05 | NOT_STARTED | - |
| S7 | Invalid log data rejected (E_ lines, no trend claim) | X:habits | B04, U-habits | NOT_STARTED | - |
| S8 | Match the user's language; privacy (no identifiers requested) | S | B02, B06, B12 | NOT_STARTED | - |
