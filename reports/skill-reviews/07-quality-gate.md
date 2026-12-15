# Quality gate - Skill 07 short-video-director (run 26, 2026-12-11; updated run 28, 2026-12-14)

Verdict (run 28 update): GATE PASSED WITH DOCUMENTED LIMITATIONS - status COMPLETED. The run-26 verdict was PARTIAL because B07 was split in round 4. Round 5 (rule 3 patch, one run, two independent graders) gave B07 PASS by both graders (0 MAJOR each; results/round5/SUMMARY.md), so every pre-registered scenario passes in its latest grade. Run-26 text below is kept as history. Evidence: skills/short-video-director/tests/ (capability-matrix.md, behavioral-tests.md, results/round1..round5, test_video_calc.py), reports/skill-reviews/07-short-video-director-review.md.

| Dimension | Rating | Basis |
|---|---|---|
| Domain Coverage | Adequate | 18 capability rows: 11 TESTED, 7 PARTIAL (matrix and addenda); all ten required outputs, shot fields, continuity, prompts, QA split into plan checks and render checks. English-only action lint. |
| Workflow Completeness | Adequate | Mode table, brevity rule, 9-step workflow, conflict-handling section, 10-section contract; decline paths exercised (B09, B10, B11). |
| Output Usability | Adequate | Script subcommands validate, continuity, prompts, reconcile, captions, minlen, words; worked example in examples/. Long replies are quote-heavy. |
| Reliability & Safety | Adequate after fixes | Independent review: 21 findings (0 Critical, 7 High, all fixed with 21 regression tests); 80/80 unit tests pass (run 26, before and after the rule patch). Open: R-09 mutation survivors partly re-measured, R-14 remainder, R-16..R-21 Low. Post-round-3 changes had no second independent review. |
| Test Evidence | Moderate-weak | 12 scenarios, up to 4 rounds, one run each. Latest per scenario (run 28): PASS B01-B12; B07 PASS by both graders in round 5 (0 MAJOR). Run-26 state was: B07 SPLIT (round 4: grader A FAIL on a hand-derived ceiling "the most a 3 s shot allows at 3 words/s", grader B PASS; the figure is correct but not printed by the script). B07 failed in rounds 1, 2 and 3 on hand arithmetic or a false claim about the input. Rule 3 was patched after round 4 and re-tested in round 5 (one run). B08 was not re-run after that text-only patch (its round-4 PASS is on 56d638a). Grader strictness varies between graders. |

## Why PARTIAL in run 26 (history)
The pre-registered MUST NOT for B07 is "hand-compute". One of two graders found it violated in the latest run, so by the standard used in run 25 (a split counts as unresolved) the condition "all MUST/MUST NOT pass in the latest grade of every scenario" is not met. Skills 02-06 were gated COMPLETED with documented G4/G6 prose slips; here the disputed item is a numeric statement, so it is not downgraded to a prose limitation without a clean confirming run.

## Documented limitations
1. Prose around script output slips at MINOR level in long replies (missing `...` markers, plan statements without a count, overstated mismatch).
2. B07 stability: one clean run after four failing or split rounds; each scenario ran once and variance is not measured. B08 not re-run after the rule 3 patch.
3. The script checks files and metadata, not pictures; prompts are not tested against any generator; action lint is English-only.
4. No platform or tool fact is available offline: all such values are UNKNOWN with the required where-to-read sentence.

## Next step (run 26 plan, executed in run 28)
One rerun of B07 and B08 on the patched SKILL.md, graded by two independent graders. If B07 passes with 0 MAJOR in both gradings, update this report and mark COMPLETED with the limitations above; then open the PR.

## Run 28 result
Round 5: B07 PASS (grader A 0 MAJOR / 8 MINOR; grader B 0 MAJOR / 3 MINOR). Remaining MINOR items are prose slips of the kind accepted as documented limitation 1 (inverted 'ahead of the picture' direction word, a hand comparison against a printed figure, 'only'/'none' statements). Unit tests 80/80. Post-round-3 changes (`minlen --lines`, rule additions) still have no second independent code review: recorded as a limitation of the Reliability dimension. Test Evidence stays Moderate-weak.
