# Quality gate - deep-learning-coach (skill 09)

Run 33, 2026-12-15. Status: **PARTIAL** (gate not passed). Reason: B01 (full programme) and B17 (progress review) fail in the latest round by both independent graders; the rules patched afterwards are not re-tested.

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
