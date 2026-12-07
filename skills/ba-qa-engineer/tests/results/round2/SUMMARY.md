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
