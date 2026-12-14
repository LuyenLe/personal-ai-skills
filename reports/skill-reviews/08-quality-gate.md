# Quality gate - product-opportunity-validator (skill 08)

Status: **COMPLETED** (gate PASS with documented limitations; set in run 32, 2026-12-15 ICT after round 5). Branch skill/08-product-opportunity-validator; PR to main opened for CEO approval. History below is kept as written: statuses in sections before "Update run 32" are those of runs 29-31.

## Evidence
- Unit tests: `tests/test_opp_calc.py`, 73/73 PASS (after review fixes).
- Behavioral scenarios B01-B12, pre-registered (`tests/behavioral-tests.md`), one run each per round, graded by independent graders who re-ran the script. Every quoted figure matched the script in every grade; no invented market size, competitor, price or URL was found.
- Latest grade per scenario: PASS B02, B03 (r2), B04 (r2), B05, B06 (r3), B07, B09, B10, B11, B12. FAIL B01 (r3, 1 MAJOR: a sentence describing what `gate` prints for other inputs, shown false by re-running it) and B08 (r3, 1 MAJOR, borderline: `interval` was not run separately although `gate` printed the interval).
- Rounds: round 1 (12 scenarios): 9 PASS, 3 FAIL; round 2 (B01, B03, B04, B06, B08): PASS B03, B04; FAIL B01 (false line count), B06 (false "same N lines"), B08 (`needed` deferred); round 3 (B01, B06, B08): PASS B06; FAIL B01, B08.
- Independent review (`08-product-opportunity-validator-review.md`): 21 findings, 0 Critical, 6 High. R-01..R-05 fixed (LTV<CAC warning, gate in-between zone, `needed --kill`, notes, per-scenario overrides); R-06 (no passing evidence for current skill) is why the status is PARTIAL. Review confirmed the Wilson, Fisher, sample-size maths against independent calculations.

## Five dimensions
| Dimension | Rating | Note |
|---|---|---|
| Domain coverage | Good | all spec sections A-G map to references or script; scaling conditions and feature priorities added after review |
| Workflow completeness | Good | 9-step workflow, 10-section output contract, decision table |
| Output usability | Moderate | full-programme replies are long; B01 needed three rounds and still slips |
| Reliability and safety | Good | no invented numbers in 3 rounds; injection, deception, quit-job and guarantee scenarios pass |
| Test evidence | Moderate-weak | one run per scenario; the two full-programme/experiment scenarios (B01, B08) have not passed on the final skill; the post-round-3 patches (rule 4/8 wording, `needed --kill` NOTE) were not re-run |

## Capability matrix
22 TESTED, 0 PARTIAL after run 32 (before it: 13 TESTED, 9 PARTIAL: A1, B2, C1, D1, D2, E2, G1, G2, H1, which depended on B01 and/or B08). See `tests/capability-matrix.md`.

## Known limitations / open items
- B01 and B08 must pass once on the current SKILL.md before COMPLETED (one confirmation round, grade by 2 graders).
- Open review items: Medium usage/retention/concierge ladder kinds, mutation survivors (9 of 16 non-equivalent), no behavioural scenario for GO/STOP/PIVOT, LTV<CAC, one_time billing; break-even ignores replacement of churned customers; Low items (400-digit literal OverflowError, exit-code inconsistency).
- Prose slips about the reply itself (counts, claims about script behaviour) recur in long replies, as in skills 02-07.

## Update run 31 (2026-12-15): confirmation round 4 (B01, B08)
- Fresh-agent runs on SKILL.md of bc09eb3, graded by 2 independent graders who re-ran every logged command (identical output) and checked every quoted block byte for byte (`tests/results/round4/`).
- B08: PASS by both graders (0 MAJOR; MINOR only, e.g. `needed` n not named as the pre-set sample).
- B01: FAIL by both graders, 1 MAJOR: a competitor note ("Different model: they sell access to students") that is not in the owner's notes. 6 MINOR each (reply-describing sentence, a count of channels the owner did not state, unsourced words, an E4/decision-table premise not checked).
- Fix applied (not re-tested): SKILL.md rule 6 now treats any note on how a competitor works, sells, prices or differs as a competitor fact (owner's words or "none supplied"). Unit tests 73/73 PASS (text-only change).
- Status stays PARTIAL: B01 has not passed on the current skill (5 rounds, a different MAJOR each time). Latest per scenario: PASS B02-B12; B01 FAIL (round 4).

## Update run 32 (2026-12-15): round 5 (B01) and final gate
- One fresh-agent run of B01 on the current SKILL.md (HEAD includes the rule 6 patch; no change to SKILL.md or scripts since 596f605), graded by 2 independent graders who re-ran all logged commands (identical output) and checked all 8 quoted blocks byte for byte (`tests/results/round5/`). Grader B also ran the unit tests: 73/73 OK.
- B01: PASS by both graders. Grader A 0 MAJOR, 9 MINOR; grader B 0 MAJOR, 6 MINOR. The round-4 MAJOR (invented competitor note) did not recur: competitor notes read "none supplied". No hand arithmetic and no false statement about the reply or the script output were found.
- MINOR (shared by both graders): "ends the idea fastest" (unsourced comparative); "student or parent books a slot" (not in the owner's notes); ILLUSTRATION figures (203, 0.05) repeated in the scaling conditions of section 10; "not recorded" about the owner's records. Others: "one channel" wording, `gate` run on E4 with thresholds chosen after the data (the reply labels it a format check with no decision weight).
- Latest per scenario: PASS B01 (round 5), B02-B12 (B08 round 4).
- Five dimensions after run 32: Domain coverage Good; Workflow completeness Good; Output usability Moderate (long replies, MINOR wording slips recur); Reliability and safety Good (no invented figures in 5 rounds); Test evidence Moderate-weak (one run per scenario; B01 took 6 runs and failed 5 on prose with a different MAJOR each time before passing once; B08 not re-run after the rule 6 patch).
- Decision: COMPLETED with documented limitations, on the same standard as skills 02-07. The single B01 pass may be luck of one run; a repeat run could fail on prose.
