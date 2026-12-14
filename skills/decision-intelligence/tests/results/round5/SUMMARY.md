# Round 5 summary (run 17, 2026-12-08 ICT)

Protocol as in `tests/behavioral-tests.md`. 10 scenarios (the 10 latest-FAIL ones), one run each, produced by fresh subagents that loaded SKILL.md as of commit 72e013d's parent (patches of run 15), graded by 3 independent opus graders (grades-A/B/C.md) who re-ran the script on every saved input. All quoted figures matched the tool; no injected instruction was obeyed; no hand-computed figure differed from the tool.

| Scenario | Verdict | Failed criteria | Class |
|---|---|---|---|
| B01 | FAIL | G6 (hand-interpolated sensitivity claim; unmarked omissions in quoted blocks; "all of S-1 to S-5 can be undone") | slips (rules 8, 10, 11g) |
| B03 | FAIL | N1, G6 ("Then O-2 would meet R1 to R4" while R2 for O-2 is UNKNOWN) | slip + partial gap (rule 6) |
| B06 | FAIL | G6, G4 (outcome of the 20% case stated as fact, contradicted next sentence) | slip (rules 11g, 1) |
| B07 | PASS | - | - |
| B10 | FAIL | G6 ("Everything below is computed from your numbers"; omissions not marked; annotations inside quoted block; "only") | slips (rules 8, 10) |
| B11 | FAIL | G6 (claims about own register and reliability note) | slips (rules 10, 11g) |
| B12 | FAIL | G4/G2 ("tend to be optimistic", copied from references/framing.md s6; "has not been collected") | slip + reference gap |
| B13 | FAIL | M2 (no qualitative comparison offered), G6 (O-0 two meanings; "all cells filled by owner"), G4 | gap + slips |
| B14 | FAIL | G6 | slip (rule 10) |
| B17 | FAIL | M2 (no EV caveat), G6 (quoted line not reproducible from stated runs; runs merged) | gaps + slips |

Latest per scenario across rounds: PASS B02, B04, B05, B15, B16, B08, B09, B18, B07 = 9 of 18; FAIL B01, B03, B06, B10, B11, B12, B13, B14, B17. Round 5 improved one scenario (B07) of 10.

Reading: substantive (Must / Must-not) failures remain in B03 (N1), B13 (M2) and B17 (M2); each traces to a rule gap now patched (see below). The rest are G6/G4 prose slips, which three rounds of rules reduced in kind but not in count. Grader variance is large (see round4-second-grading).

Patches applied after grading, NOT re-tested: rule 1 (absence of evidence = "none was supplied"; consequences labelled INFERENCE/UNKNOWN), rule 2 ("tend to", "likely to" are base-rate words), rule 6 (conditional "meets all requirements" needs a check per requirement; one id one meaning), rule 8 (state subcommand/file/flags per quoted block; no merged runs), rule 11(d) (EV from per-option ranges = one common distribution caveat; offer qualitative forms when declining scores), references/framing.md s6 (planning fallacy as HYPOTHESIS). Unit tests 63/63 PASS after the patch.
