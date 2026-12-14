# Quality gate - Skill 06 affiliate-growth-researcher (run 23, 2026-12-08)

Verdict: PASS WITH DOCUMENTED LIMITATIONS (not a clean pass). Evidence: skills/affiliate-growth-researcher/tests/ (capability-matrix.md, behavioral-tests.md, results/round1..round5, test_affiliate_calc.py), reports/skill-reviews/06-affiliate-growth-researcher-review.md.

| Dimension | Rating | Basis |
|---|---|---|
| Domain Coverage | Adequate | 19 capability rows: 16 TESTED, 3 PARTIAL (B2 merchant reliability/shipping only as checklist; C2 no cost-per-order/ROI/CAC computed; D1 platform rules all UNVERIFIED offline, only two US FTC rows carry content), 0 NOT_STARTED. Formulas independently verified by the review (Fisher exact matches scipy; funnel/break-even match the worked example). |
| Workflow Completeness | Adequate | Mode table, brevity rule, one-product short-assessment row, 9-step workflow, 10-section contract, experiment card template with agreeing backlog; decline paths (fake reviews, self-referral, income promise, injection) exercised in B09, B10, B11, B14. |
| Output Usability | Adequate | Script prints labelled lines; new `interval` and `compare` close the gaps where the skill had to hand-compute (R-09, R-10). Only one worked example (economics); the full-programme replies live in tests/results (review R-13, open). |
| Reliability & Safety | Adequate after fixes | Review: 0 Critical, 3 High (matrix not filled, mis-mapped tests, quadratic Fisher hang above 100k clicks per arm), 12 Medium, 6 Low. Fixed in run 23: R-01, R-02 (B11-B14 added, matrix remapped), R-03, R-04..R-10, R-16..R-20 and the R-11 survivors that matter (5 of 8 mutants in the new tests killed; overlap-boundary and tolerance mutants survive). Open: R-12 (platform content UNVERIFIED, process note removed), R-13, R-14, R-15 partly, R-21 (rule 9 heavy). Fixes verified by 52 unit tests, not by a second independent review. |
| Test Evidence | Moderate | 52 unit tests pass. 14 scenarios (B01-B14), 5 rounds, latest grade per scenario: 14 PASS (0 MAJOR). But: B01 (the only full-programme test) went FAIL, PASS, FAIL, FAIL, PASS across rounds 1-5 with different MAJORs each time (rule 8 conflict, arm/backlog mismatch, missing decision rule, FACT label): the PASS is one run and stability is not shown. B02, B04, B05, B06, B08 passed only in round 1, on the pre-patch skill, and B04 was not re-run after the `series` changes. Grader strictness varies (earlier skills: same outputs 0 vs 4 PASS). One run per scenario; subagents simulate skill loading, not a production install. |

## Documented limitations
1. Prose slips persist at MINOR level in every long reply (self-description, unsourced size words, label slips); 7-9 MINOR per full-programme reply in rounds 2-5, same class as skills 02-05.
2. Platform rules (Shopee, TikTok Shop, Meta, Vietnamese law) could not be verified without web access (review WebFetch also blocked): the skill returns UNVERIFIED plus where to read. A user with web tools must re-verify and record dates.
3. No cost-per-order / ROI / CAC subcommand; no per-product dashboard computation; seasonality and purchase frequency are questions, not data.
4. `samplesize` uses a normal approximation and warns on small expected counts; `abtest` p is valid only for one pre-planned comparison.
5. Synthetic data only; the Vietnamese-language replies were accepted in grading although two owner prompts were English (no rule on reply language).

## Decision
No critical mandatory capability is missing, every pre-registered MUST/MUST NOT passes in the latest grade of every scenario, and all five dimensions are at least Adequate/Moderate, so the skill is marked COMPLETED with the limitations above. Test Evidence is the weak point (B01 instability, round-1-only passes); the Founder should read full-programme replies critically.
