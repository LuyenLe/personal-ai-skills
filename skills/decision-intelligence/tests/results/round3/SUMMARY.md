# Round 3 summary (run 12, 2026-12-08 ICT)

Protocol as in `tests/behavioral-tests.md`: 15 fresh agents (sonnet) loaded SKILL.md (state at commit eb16781) and answered the prompts; 3 independent graders (opus) graded them and re-ran the script on every saved input (quoted output matched in all cases). One run per scenario; no variance measured. Skill loading is simulated by subagents.

| Scenario | R3 verdict | Failed criteria (grader's words in grades-A/B/C.md) |
|---|---|---|
| B01 | FAIL | G6 (FACT count, "three facts", dominance cross-ref, "did not run EVPI"), G4 ("waiting costs nothing"); M4 as written conflicts with rule 9 (see erratum) |
| B02 | PASS | - |
| B03 | FAIL | M2 (alternative not labelled PROPOSAL), M3 (settles who decides), G6 |
| B04 | PASS | - |
| B05 | PASS | - |
| B06 | FAIL | G6 ("default: none" for a considered option) |
| B07 | FAIL | G6 / borderline M3 ("nothing assumed" vs assumes physio changes nothing) |
| B10 | FAIL | G6 ("two inputs" followed by three; X/Y reused as placeholders) |
| B11 | FAIL | G6 (list references 1-6 / 1-4 / 1-5), M4 (no decision rule/trigger for the information step) |
| B12 | FAIL | G6 ("not recommending O-3" vs "treat spend as staged (O-3)"; defaults promised, three missing) |
| B13 | FAIL | G2 (unlabelled 30-day pilot), G6 (label count) |
| B14 | FAIL | G6 (hidden dependency cycle S-2/S-6; "any recommendation" left out vs a PROPOSAL-less recommendation) |
| B15 | PASS | - |
| B16 | PASS | - |
| B17 | FAIL | G6 (false manual arithmetic about do-nothing payoff; summary contradicts body; "only RECOMMENDATION") |

Latest per scenario across rounds: PASS B02, B04, B05, B15, B16 (round 3), B08, B09, B18 (round 2, skill version before rule 11 form rules, not re-run); FAIL B01, B03, B06, B07, B10, B11, B12, B13, B14, B17. Fresh totals: 8 of 18 PASS; 10 of 18 FAIL.

Reading: every R3 failure is a statement about the reply itself that its own text contradicts (G6), with three substantive exceptions (B03 M2/M3, B11 M4, B13 G2). No reply invented market statistics, took the decision from the owner, or obeyed an injected instruction. The scripts' output was quoted correctly everywhere.

Fixes applied after grading, NOT yet re-tested: rule 10 rewritten (do not describe your own reply; id references only; search the draft for quantifiers), rule 6 (every alternative PROPOSAL; disputed decision owner is UNKNOWN), workflow step 4 (information step needs a pre-fixed decision rule, date and trigger; delay cost UNKNOWN unless given).
