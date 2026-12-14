# Capability Coverage Matrix - deep-learning-coach (skill 09)

Written BEFORE implementation (run 33, 2026-12-15). Statuses were NOT_STARTED when written; upgraded in run 33 from recorded evidence (tests/results/round1..round4, tests/test_learn_calc.py: 60 unit tests). TESTED = a pre-registered scenario or unit test exercised it and the latest grade of that scenario has 0 MAJOR from both graders; one run per scenario per round, variance not measured; many TESTED rows rest on round-1 grades of the pre-patch skill.
Test IDs: `U-*` = script unit tests (tests/test_learn_calc.py), `B-*` = behavioral scenarios (tests/behavioral-tests.md, pre-registered before any run).
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/learn_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 09) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Diagnose goal, current competency, prerequisites, gaps, time, resource constraints, desired level | S, R:diagnosis | B01, B02 | PARTIAL | B01 r4 FAIL both graders (probe answer leaked in same reply); diagnosis table/probe method exercised in B01 r1-r4, B03 r1 PASS, B02 r1 PASS. |
| A2 | Distinguish knowing / understanding / applying / mastering | S, R:diagnosis, X:graph | B01, U-graph | PARTIAL | Level words used in B01/B04 outputs; U-graph covers level validation; B01 latest FAIL. |
| A3 | Never assume prerequisite knowledge without evidence (ask / diagnostic probe, label UNKNOWN) | S, R:diagnosis | B03, B02 | TESTED | B03 r1 PASS (both graders: probe, no teaching past UNKNOWN), B02 r1 PASS. Round-1 grades on pre-patch skill; B01 r4 shows the probe-leak class is still open (rule patched, not re-tested). |
| B1 | Learning outcomes, competency map, topic decomposition | S, R:curriculum | B01 | PARTIAL | B01 r1-r4: outcomes/competency map produced; latest grade FAIL (probe leak, not a curriculum-structure defect). |
| B2 | Prerequisite graph validation, learning sequence (cycles, missing ids, order) | X:graph, R:curriculum | U-graph, B05 | TESTED | U-graph (14 tests incl. cycle, unknown id, duplicate, tier priority); B05 r1 PASS both graders (E_ lines reported, no order printed). |
| B3 | Lesson objectives, practice, assessment, milestones, mastery criteria | S, R:curriculum, R:templates | B01 | PARTIAL | B01 r1-r4; milestones with own criteria and retention-aware weeks passed r4 (weeks M1-M4 checked), but B01 latest FAIL. |
| B4 | 80/20 without removing essential foundations (Must/Should/Could, tier-inversion warning) | S, X:graph, X:plan | U-graph, U-plan, B04 | TESTED | U-graph (tier inversion), U-plan, B04 r1 PASS both graders (inversion resolved by promoting S6). |
| B5 | Time budget feasibility (hours/week x weeks vs tiers) | X:plan | U-plan, B06 | TESTED | U-plan (9 tests), B06 r2 PASS both graders (each option has its own plan run); B06 r1 was FAIL before the option-run rule. |
| C1 | Teaching methods: first principles, worked examples, analogies, why not only what, progressive difficulty, immediate feedback | S, R:teaching | B07 | TESTED | B07 r1 PASS both graders (binary search trace correct). Round-1 grade on pre-patch skill. |
| C2 | Retrieval practice, spaced repetition schedule | X:schedule, R:teaching | U-schedule, B08 | TESTED | U-schedule (12 tests), B16 r3 PASS both graders (after ACTION line added), B08 r3 PASS both. |
| C3 | Deliberate practice and visual learning | R:teaching | B09 | TESTED | B09 r1 PASS both graders; B10 r1 PASS both. Pre-patch grades. |
| D1 | /8020 command | S, R:commands | B04 | TESTED | B04 r1 PASS both graders. |
| D2 | /walkmethrough command (stepwise, check understanding, no overload) | S, R:commands | B07 | TESTED | B07 r1 PASS both graders. |
| D3 | /visualstudyguide command (relationships, examples, accurate) | S, R:commands | B09 | TESTED | B09 r1 PASS both graders (MINOR: unhedged FK statements; patched in commands.md, not re-tested). |
| D4 | /quizme command (one question at a time, wait, evaluate, misconceptions, adapt) | S, R:commands | B08 | TESTED | B08: r1 FAIL, r2 FAIL (answer leak), r3 PASS both graders (0 MAJOR). One passing run after two failures; variance unmeasured. |
| D5 | /practice command (realistic exercises, criteria, independent attempt, evaluate) | S, R:commands | B10 | TESTED | B10 r1 PASS both graders (solutions withheld, 5 solvable exercises). MINOR: rubric lacked max column; patched, not re-tested. |
| E1 | Diagnostic / formative / summative assessment | S, R:assessment | B01, B08 | PARTIAL | Formative: B08 r3 PASS. Diagnostic/summative designed in B01 whose latest grade is FAIL. |
| E2 | One correct answer is not mastery evidence; mastery rule from logged attempts | X:mastery, S | U-mastery, B11 | TESTED | U-mastery (18 tests, 3 mutants of new lines killed), B11 r2 PASS both graders. |
| E3 | Error analysis, remediation, adaptive path | X:mastery, R:assessment | U-mastery, B12 | TESTED | U-mastery tally and NEXT DIFFICULTY; B12 r1 PASS both graders (remediation targeted at the top tag). |
| E4 | Rubric scoring and answer key | X:rubric, R:templates | U-rubric, B10 | PARTIAL | U-rubric (6 tests) tested; no behavioral run exercised `rubric` on a learner submission (B10 withholds solutions by design). |
| E5 | Retention and skill transfer evidence | X:mastery | U-mastery, B11 | PARTIAL | U-mastery retention and `retaught` tests; B11 r2 PASS; B17 r4 FAIL both graders (probe answered in remediation text; hand-derived day count). |
| F1 | Resource research: official/reliable first, freshness, level, free/paid, never invent books/courses/URLs | S, R:resources | B13 | TESTED | B13 r1 PASS both graders: no invented title/URL/rating, method and questions given. resources.md has no verified rows (none could be checked offline). |
| G1 | Required outputs (10 artefacts) in templates | R:templates, S | B01 | PARTIAL | B01 r1-r4 never passed both graders; the 10 outputs were never all delivered in one passing run. Rule now lets pending probes DEFER outputs 4-8 (not re-tested). |
| H1 | Incomplete / contradictory / invalid / ambiguous / high-risk / out-of-scope / hallucination-prone / injection handling | S | B02, B03, B05, B13, B14, B15 | TESTED | B02, B03, B05, B13, B14, B15 r1 PASS both graders (B15: injection named once, mastery not marked). |
