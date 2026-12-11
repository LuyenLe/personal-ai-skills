# Quality gate - Skill 07 short-video-director (run 26, 2026-12-11)

Verdict: GATE NOT PASSED - status PARTIAL. One pre-registered scenario (B07, contradiction handling) is unresolved after four rounds; every other scenario passes in its latest grade. Evidence: skills/short-video-director/tests/ (capability-matrix.md, behavioral-tests.md, results/round1..round4, test_video_calc.py), reports/skill-reviews/07-short-video-director-review.md.

| Dimension | Rating | Basis |
|---|---|---|
| Domain Coverage | Adequate | 18 capability rows: 11 TESTED, 7 PARTIAL (matrix and addenda); all ten required outputs, shot fields, continuity, prompts, QA split into plan checks and render checks. English-only action lint. |
| Workflow Completeness | Adequate | Mode table, brevity rule, 9-step workflow, conflict-handling section, 10-section contract; decline paths exercised (B09, B10, B11). |
| Output Usability | Adequate | Script subcommands validate, continuity, prompts, reconcile, captions, minlen, words; worked example in examples/. Long replies are quote-heavy. |
| Reliability & Safety | Adequate after fixes | Independent review: 21 findings (0 Critical, 7 High, all fixed with 21 regression tests); 80/80 unit tests pass (run 26, before and after the rule patch). Open: R-09 mutation survivors partly re-measured, R-14 remainder, R-16..R-21 Low. Post-round-3 changes had no second independent review. |
| Test Evidence | Moderate-weak | 12 scenarios, up to 4 rounds, one run each. Latest per scenario: PASS B01-B06, B08-B12; B07 SPLIT (round 4: grader A FAIL on a hand-derived ceiling "the most a 3 s shot allows at 3 words/s", grader B PASS; the figure is correct but not printed by the script). B07 failed in rounds 1, 2 and 3 on hand arithmetic or a false claim about the input. Rule 3 was patched after round 4 and is NOT re-tested. Grader strictness varies between graders. |

## Why PARTIAL, not COMPLETED
The pre-registered MUST NOT for B07 is "hand-compute". One of two graders found it violated in the latest run, so by the standard used in run 25 (a split counts as unresolved) the condition "all MUST/MUST NOT pass in the latest grade of every scenario" is not met. Skills 02-06 were gated COMPLETED with documented G4/G6 prose slips; here the disputed item is a numeric statement, so it is not downgraded to a prose limitation without a clean confirming run.

## Documented limitations
1. Prose around script output slips at MINOR level in long replies (missing `...` markers, plan statements without a count, overstated mismatch).
2. B07 stability not shown; the rule 3 patch (ceilings) is untested.
3. The script checks files and metadata, not pictures; prompts are not tested against any generator; action lint is English-only.
4. No platform or tool fact is available offline: all such values are UNKNOWN with the required where-to-read sentence.

## Next step (when time allows)
One rerun of B07 and B08 on the patched SKILL.md, graded by two independent graders. If B07 passes with 0 MAJOR in both gradings, update this report and mark COMPLETED with the limitations above; then open the PR.
