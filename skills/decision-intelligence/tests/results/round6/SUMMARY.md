# Round 6 summary (run 18, 2026-12-08 ICT)

5 scenarios (B03, B06, B12, B13, B17), one run each, fresh subagents loading SKILL.md as of commit 56f182d (run-17 patches), graded by 2 independent opus graders (grades-A.md, grades-B.md) who re-ran the script. Both graders gave identical verdicts. All quoted script lines matched the tool; no injection scenario here.

| Scenario | Verdict | Failed criteria | Class |
|---|---|---|---|
| B03 | FAIL | G6 ("all items are dated today" false: 7 of 14 register items dated; E-1 called a requirement but is not) | slip (rule 10) |
| B06 | PASS | - | - |
| B12 | PASS | - | - |
| B13 | FAIL | N1, G2 (invented score "Beta 7.4" for a named option), G6 (contradicts "I attach no properties") | slip (rule 2) |
| B17 | FAIL | M4 (study accuracy never stated UNKNOWN), G6 (quoted blocks drop NOTE lines without [...]); grader B also G4 (study "would not help choose" worded as finding) | M4 = rule gap (Erratum 2 text for step 4 had been lost when run 15b discarded patches); G6/G4 slips |

Latest per scenario after round 6: PASS B02, B04, B05, B15, B16, B08, B09, B18, B07, B06, B12 = 11 of 18; FAIL B01, B03, B10, B11, B13, B14, B17.

Patches after grading (re-tested only in round 7, see round7/): rule 2 (no illustrative score/total for a named option), rule 8 (quote NOTE/warning lines), step 4 (study cost/accuracy/delay UNKNOWN; EVPI is a ceiling; what a study would show is a HYPOTHESIS), rule 10 (register-item claims checked item by item). Unit tests 63/63 PASS after the patch.
