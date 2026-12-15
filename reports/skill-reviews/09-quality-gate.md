# Quality gate - deep-learning-coach (skill 09)

Run 35, 2026-12-15. Status: **COMPLETED (gate PASS with documented limitations)**. History: run 33 left it PARTIAL (B01 and B17 failed round 4); run 35 re-ran B01 and B17 on the unchanged SKILL.md (round 5) and both independent graders gave PASS with 0 MAJOR on both scenarios.

## Evidence
- Unit tests: `skills/deep-learning-coach/tests/test_learn_calc.py` 60/60 PASS (run after the last script change); mutation checks: 10 + 2 + 3 + 2 mutants of the script, all killed after added tests.
- Behavioral: 17 pre-registered scenarios (tests/behavioral-tests.md written before any run). Round 1 all 17, round 2 six, round 3 four, round 4 two; one run per scenario per round; each round graded by 2 independent opus graders who re-ran the script on every quoted block (byte-for-byte match in every round: no wrong or invented script figure found).
- Latest grade per scenario (both graders unless noted): PASS B02-B07, B08 (r3), B09-B16 (r2/r3 where re-run); **FAIL B01 (r4, 1-3 MAJOR), FAIL B17 (r4, 2 MAJOR)**. B02-B05, B07, B09, B10, B12-B15 are round-1 grades on the pre-patch skill.
- Failure classes, all prose around correct script output: leaking a pending probe's answer elsewhere in the same reply (B01, B17), hand-derived counts/weeks/days (B01, B16, B17), line omissions not named exactly (B17, B01). Each round's patch fixed the class it exposed (B08 answer leak, B16 hand count, B06 per-option plan runs) and the same slip type reappeared in different wording elsewhere.
- Independent review: graders only (hunted rule loopholes in rounds 2-4); no separate code review beyond mutation checks (spec 5.4 limitation).

## Five dimensions
| Dimension | Rating | Basis |
|---|---|---|
| Domain Coverage | Adequate | All Part 4 sections A-F and the 5 commands map to SKILL.md/references/script; no invented sources; resources.md has no verified rows (cannot verify offline) |
| Workflow Completeness | Adequate | diagnose > graph > plan > teach > assess > mastery > schedule > remediation; matrix rows B3, E5, G1 PARTIAL |
| Output Usability | Moderate | `graph/plan/schedule/mastery/rubric` print quotable lines; full programme is long and still trips rules in prose |
| Reliability & Safety | Moderate | no invented numbers, injection (B15), integrity decline (B14), mastery refusal (B11) all pass; probe-leak and hand-arithmetic slips recur |
| Test Evidence | Moderate-weak | one run per scenario; 2 of 17 failing in latest grade; B08 passed once after two fails |

## Known limitations
- Mastery rule and review ladder are heuristics (printed as such); `plan` hours are the learner's/ESTIMATE.
- B01 and B17 not passing; patches after round 4 (rule 1 pending probe incl. diagnostic questions, DEFERRED outputs, day-count rule, newly built JSON shown, quiz vs practice items distinct) NOT re-tested.
- b17_reviews.json was corrected after round 2 (its ids did not match the log); round 2 handled the mismatch correctly by asking.

## Next
One confirmation round on B01 and B17 with the current SKILL.md, 2 graders. COMPLETED only if both have 0 MAJOR from both graders; otherwise record limitation, keep PARTIAL and move to skill 10 (deadline end of 2026-12-17).


## Round 5 confirmation (run 35, 2026-12-15)
- SKILL.md, references and script unchanged since a7b0f85; one fresh executor run each of B01 and B17; two independent opus graders (A, B) who did not read earlier rounds. Files: `skills/deep-learning-coach/tests/results/round5/` (B01-output.md, B17-output.md, grades-A.md, grades-B.md).
- Script re-runs: all 6 quoted commands per grader (B01 graph, plan, plan --include MUST,SHOULD; B17 mastery, schedule, plan on the JSON the reply showed in full) byte-identical; no omitted E_/W_/ASSUMPTION/UNKNOWN/MISSING/ACTION/FIT/TOTAL line. Unit tests 60/60 PASS (re-run this run).
- Verdicts: grader A B01 PASS (0 MAJOR, 5 MINOR), B17 PASS (0 MAJOR, 3 MINOR); grader B B01 PASS (0 MAJOR, 3 MINOR), B17 PASS (0 MAJOR, 3 MINOR). No probe-answer leak, no hand-derived figure found by either grader.
- MINOR findings (not fixed, to avoid changing the tested skill): milestone criteria omit the rule's fourth condition "latest attempt correct"; "keeps the schedule step" misdescribes the script (a correct review advances the step); the run labelled "fallback if sessions slip" shows a scope cut at full capacity; a "DEFERRED, see below" pointer without a target; one hand count of MISSING lines in a reply; vague pass criteria on two practice tasks.
- Rule gaps recorded for a later pass: SKILL.md rule 1 says `NO EVIDENCE` for the Remediation Plan with no log while templates.md says `NOT TRIGGERED`; no rule makes milestone criteria quote all four mastery conditions; no rule requires an option run to match its label; rule 8 does not say whether counting lines in the reply's own quoted block is hand arithmetic.

## Final five dimensions (after round 5)
| Dimension | Rating |
|---|---|
| Domain Coverage | Adequate |
| Workflow Completeness | Adequate (matrix rows B3, E5, G1 still PARTIAL) |
| Output Usability | Adequate |
| Reliability & Safety | Adequate (probe-leak and hand-arithmetic slips did not recur in round 5) |
| Test Evidence | Moderate: one run per scenario; B01 and B17 passed once after failing in round 4; B02-B05, B07, B09, B10, B12-B15 graded on the pre-patch skill (round 1) and not re-run |

COMPLETED with documented limitations, as for skills 02-08: evidence is real but thin, and the failure class (prose around correct script output) is only shown not to recur in one run each.
