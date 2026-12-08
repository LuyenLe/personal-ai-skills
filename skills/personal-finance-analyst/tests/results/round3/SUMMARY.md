# Rounds 2 and 3 summary (personal-finance-analyst), run 21

Round 2 (8 scenarios, patched run-20 skill, graders A/B/C re-ran the script): PASS B01, B04, B05, B11; FAIL (MINOR) B03, B09, B10, B12. All pre-registered MUST / MUST NOT criteria met in all 8; failures were quoting/prose slips (PARTIAL lists, hand-written universals, an owner input listed as a script assumption).
Independent review (reports/skill-reviews/05-personal-finance-analyst-review.md): 19 findings (0 Critical, 3 High, 11 Medium, 5 Low). High and cheap Medium fixed in run 21 with 18 new unit tests (90 total; 6/6 mutants of the new rules killed).
Round 3 (B03, B09, B10, B12 on the fixed skill, 2 graders): all FAIL again. B03 3 MINOR, B10 6 MINOR, B12 3 MINOR; B09 1 MAJOR (prose said a lump "settles" cards although the printed run shows 2,000,000 of it not applied) + 4 MINOR. No pre-registered MUST / MUST NOT failed; every quoted figure matched the grader re-runs.
Pattern: the same class as skills 02-04 (hand-written statements about the reply and quoting hygiene in long replies). Rule patches made after round 3 (rules 1, 5, 6, 10) are NOT re-tested.
Latest grade per scenario: PASS B01, B02, B04, B05, B06, B07, B08, B11, B13, B14 (B02, B06, B07, B08, B13, B14 graded in round 1 on the pre-patch skill, not re-run); FAIL B03, B09, B10, B12.
