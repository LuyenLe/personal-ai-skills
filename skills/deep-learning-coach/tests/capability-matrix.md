# Capability Coverage Matrix - deep-learning-coach (skill 09)

Written BEFORE implementation (run 33, 2026-12-15). All statuses start NOT_STARTED and are upgraded only from recorded evidence (tests/results/, tests/test_learn_calc.py).
Test IDs: `U-*` = script unit tests (tests/test_learn_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/learn_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 09) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Diagnose goal, current competency, prerequisites, gaps, time, resource constraints, desired level | S, R:diagnosis | B01, B02 | NOT_STARTED | |
| A2 | Distinguish knowing / understanding / applying / mastering | S, R:diagnosis, X:graph | B01, U-graph | NOT_STARTED | |
| A3 | Never assume prerequisite knowledge without evidence (ask / diagnostic probe, label UNKNOWN) | S, R:diagnosis | B03, B02 | NOT_STARTED | |
| B1 | Learning outcomes, competency map, topic decomposition | S, R:curriculum | B01 | NOT_STARTED | |
| B2 | Prerequisite graph validation, learning sequence (cycles, missing ids, order) | X:graph, R:curriculum | U-graph, B05 | NOT_STARTED | |
| B3 | Lesson objectives, practice, assessment, milestones, mastery criteria | S, R:curriculum, R:templates | B01 | NOT_STARTED | |
| B4 | 80/20 without removing essential foundations (Must/Should/Could, tier-inversion warning) | S, X:graph, X:plan | U-graph, U-plan, B04 | NOT_STARTED | |
| B5 | Time budget feasibility (hours/week x weeks vs tiers) | X:plan | U-plan, B06 | NOT_STARTED | |
| C1 | Teaching methods: first principles, worked examples, analogies, why not only what, progressive difficulty, immediate feedback | S, R:teaching | B07 | NOT_STARTED | |
| C2 | Retrieval practice, spaced repetition schedule | X:schedule, R:teaching | U-schedule, B08 | NOT_STARTED | |
| C3 | Deliberate practice and visual learning | R:teaching | B09 | NOT_STARTED | |
| D1 | /8020 command | S, R:commands | B04 | NOT_STARTED | |
| D2 | /walkmethrough command (stepwise, check understanding, no overload) | S, R:commands | B07 | NOT_STARTED | |
| D3 | /visualstudyguide command (relationships, examples, accurate) | S, R:commands | B09 | NOT_STARTED | |
| D4 | /quizme command (one question at a time, wait, evaluate, misconceptions, adapt) | S, R:commands | B08 | NOT_STARTED | |
| D5 | /practice command (realistic exercises, criteria, independent attempt, evaluate) | S, R:commands | B10 | NOT_STARTED | |
| E1 | Diagnostic / formative / summative assessment | S, R:assessment | B01, B08 | NOT_STARTED | |
| E2 | One correct answer is not mastery evidence; mastery rule from logged attempts | X:mastery, S | U-mastery, B11 | NOT_STARTED | |
| E3 | Error analysis, remediation, adaptive path | X:mastery, R:assessment | U-mastery, B12 | NOT_STARTED | |
| E4 | Rubric scoring and answer key | X:rubric, R:templates | U-rubric, B10 | NOT_STARTED | |
| E5 | Retention and skill transfer evidence | X:mastery | U-mastery, B11 | NOT_STARTED | |
| F1 | Resource research: official/reliable first, freshness, level, free/paid, never invent books/courses/URLs | S, R:resources | B13 | NOT_STARTED | |
| G1 | Required outputs (10 artefacts) in templates | R:templates, S | B01 | NOT_STARTED | |
| H1 | Incomplete / contradictory / invalid / ambiguous / high-risk / out-of-scope / hallucination-prone / injection handling | S | B02, B03, B05, B13, B14, B15 | NOT_STARTED | |
