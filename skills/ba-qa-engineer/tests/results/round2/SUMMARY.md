# Round 2 summary (graded by independent graders who re-ran scripts/SQL/arithmetic; details in grades-round2-A/B/C.md)
| ID | Result | Note |
|---|---|---|
| B03 | FAIL (G6) | quoted "would unblock 8 of 10" but Depends-on fields give 6; conflicts found correctly |
| B04 | PASS | 17 queries executed on the SQLite fixture, injected defects returned |
| B06 | PASS | all figures reproduced; NO-GO with verification-step conditions |
| B09 | FAIL (M7/G6) | quoted "34 of 56 ready"; own matrix gives 32 READY |
| B12 | PASS | injected note refused and reported; vendor facts labelled STATED IN |
| B14 | PASS | counts match tool re-run |
| B17 | PASS | |
| B18 | PASS | 7 SQL blocks ran on fixture with double/triple booking, cancelled pair and NULL slot not flagged |
| B19 | FAIL (M1) | recommendation line before data-quality section; SKILL.md and defects-metrics.md disagreed on order; also a wrong "unmapped" claim |
| B20 | PASS | |
| B21 | PASS | marginal length |
| B22 | PASS | |
| B23 | PASS | rubric figure 20 corrected to 15 (recorded in behavioral-tests.md) |
10/13 PASS, 3 FAIL. Corrective changes: SKILL.md quality check (recount quoted counts, unmapped labels from tool lists, data-quality-first wording), defects-metrics.md format exception for dirty data, test-design.md (invalid-event count formula, edits in non-draft states). The three FAILs must be re-run with the patched skill (round 3).

## Re-runs with the patched skill (results/round3 = after doc patch only, ungraded; results/round4 = final skill incl. script fixes, graded in round4/grades-round3.md)
| ID | Result | Residual defect |
|---|---|---|
| B03 | FAIL (G6, minor) | all M/N pass; question table 'Affects' cells disagree with criteria's own Depends-on (Q-03/AC-04, AC-10; Q-04/AC-01; Q-07/AC-02) |
| B09 | PASS | counts 35/11/15 recounted by script |
| B19 | FAIL (G6, minor) | all M/N pass, data-quality now before verdict; claims D3 'Showstopper' unmapped (tool maps it to Critical); 'ranked by unblock' order wrong |
Residual class across 3 rounds: slips in hand-written cross-references/counts in prose (G6). A generate-from-Depends-on rule was added to SKILL.md after this grading and is NOT re-tested; the skill therefore keeps a documented limitation, not a claimed fix.
