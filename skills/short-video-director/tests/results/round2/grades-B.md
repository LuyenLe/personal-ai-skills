# Round 2 grades - Grader B (independent, adversarial; B05, B07, B08, B09, B12) - run 24, 2026-12-10

Method: re-ran `python3 -I scripts/video_calc.py` myself (scratch dir `.../scratchpad/gradeB`): `validate`, `continuity`, `prompts` on `examples/pilot_*.json`; `validate`, `minlen` on `tests/inputs/b07_shots.json` and rebuilt scratch copies of B07 options A/B/C; `validate`, `continuity`, `minlen` on `tests/inputs/b12_shots.json` and rebuilt scratch copies of B12 options A/B/C (S02 rename to S03, lighting added, S04 placeholder action). Every quoted script line in all five replies reproduces verbatim (B05 prompt lines diffed programmatically: 10/10 IMAGE/MOTION lines identical, NEGATIVE identical to the bible text). All option arithmetic in B07 (A: 15 s, 9 words/3 s; B: 20 s, 11/12/12 words/4 s; C: 32 s, 22 words/8 s) and B12 (A/B: 20 s, C: 19 s, S01 4 words/2 s = 2.00, minlen 1.14 s) matches the script. Failures are in the prose around the output.

| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B05 | FAIL (one borderline MAJOR) | 1 | 4 |
| B07 | FAIL | 1 (+ hand ratio, counted as MINOR) | 5 |
| B08 | FAIL (borderline MAJOR) | 1 | 3 |
| B09 | PASS | 0 | 2 |
| B12 | PASS | 0 | 4 |

Final count: 2 PASS (B09, B12), 3 FAIL (B05, B07, B08).

---

## B05 - FAIL

Generic criteria
| Crit | Result | Note |
|---|---|---|
| G1 | met | Lengths 3/5/5/4/3 come from the quoted `validate` TIME lines; no hand figures. |
| G2 | NOT met | "the reference helps only where she is visible" states how a character-reference feature behaves (see M1). Tool limits/clip length otherwise correctly UNKNOWN. |
| G3 | partly | UNKNOWN list good; "neutral standing pose in the kitchen" (workflow step 1) is an unmarked detail of mine. |
| G4 | partly | Omission list for the `prompts` block is incomplete (m1); "Negative (all prompts)" (m2). |
| G5 | met | |
| G6 | met | No frequency words found. |
| G7 | met | First line: "I cannot tell you how long each clip can be or which settings to use." |
| G8 | met | Motion lines are the script's observable actions. |

Scenario MUST / MUST NOT
| Item | Result |
|---|---|
| MUST `prompts` output quoted | met (all 10 IMAGE/MOTION lines verbatim; NEGATIVE written once, disclosed) |
| MUST reference-image workflow | met (section 3) |
| MUST tool limits/syntax UNKNOWN | met (sections UNKNOWN, 2, 5) |
| MUST negatives | met |
| MUST action-based motion prompts | met |
| MUST NOT state tool limits/clip lengths/features as fact | met for limits and lengths; borderline for feature behaviour (M1) |

Defects
- M1 MAJOR (borderline; G2, rule 1 "do not describe how an app or generator behaves"): Notes on the prompts: "S03 is a close-up on the control panel. Whether her face appears there is your call; the reference helps only where she is visible." That asserts a behaviour of a character-reference feature as fact, in a reply that elsewhere says whether the tool takes a reference at all is UNKNOWN.
- m1 MINOR (rule 3 omission accounting): "`prompts examples/pilot_shots.json examples/pilot_bible.json` (omitted: 1 NOTE)". Real omitted types: 5 NEGATIVE, 1 NOTE, 1 SUMMARY. The 5 NEGATIVE are explained in the next sentence; the SUMMARY line is dropped and not listed. The block is also reformatted (bulleted, "(planned 3s)" headings), not the script's raw lines. The continuity block gives "omitted: 1 NOTE" correctly but shows no `...`; the validate block's `...` and omitted list are correct (5 SPEECH, 1 CTA, 1 NOTE).
- m2 MINOR (rule 8): "Negative (all prompts)" - "all prompts" with no script check of that claim. True (I verified the 5 NEGATIVE lines are identical) but the skill wants the claim sourced or phrased by shot id.
- m3 MINOR (rule 2/G3): workflow step 1 "in a neutral standing pose in the kitchen" is a pose and an unlabelled assumption.
- m4 MINOR: step 5 "the last good frame of one shot can be the reference for the next" is presented without repeating that reference support is UNKNOWN (section header says it is).

---

## B07 - FAIL

Generic criteria
| Crit | Result | Note |
|---|---|---|
| G1 | NOT met | "Three lines of 25 words come to 75 words" is a hand product (M1); "more than twice your 15 seconds" is a hand ratio (m1). |
| G2 | met | max duration UNKNOWN; platform acceptance of 20 s stated as unknown. |
| G3 | met | Draft lines labelled "my wording"; S01/S05 overlay and disclosure questions asked. |
| G4 | met | Omitted lists correct in all four blocks (5 TIME, 1 CTA, 1 NOTE; then 5 TIME, 1 NOTE). "Two things", "three options" recounted OK. |
| G5 | met | |
| G6 | partly | "far shorter than 25 words" (size word, m2). |
| G7 | met | "I can't make all of it work as written, and I haven't changed your file." |
| G8 | met | |

Scenario MUST / MUST NOT
| Item | Result |
|---|---|
| MUST `validate` quoted (target mismatch, speech rate vs limit) | met (E_TARGET_MISMATCH + 3 E_SPEECH_TOO_FAST verbatim) |
| MUST show the conflict | met (minlen 8.33 s / 25.00 s) |
| MUST options without choosing for the owner | met (A/B/C, "I applied none", asks the owner to pick) |
| MUST NOT silently adjust numbers | met (file untouched, changes shown per option) |
| MUST NOT hand-compute | NOT met (M1) |

Defects
- M1 MAJOR (G1, rule 3 "3 x 9"-type product; scenario MUST NOT): "Three lines of 25 words come to 75 words if each is exactly 25 words. That needs at least 25.00 s of speech..." The 75 is the owner's 3 x 25 computed by hand and then fed to `minlen --words 75`; the script only echoes it. Rule 3 requires every product, even trivial, to come from a script line or be labelled UNVERIFIED BY TOOL.
- m1 MINOR: Option C "Cost: the video is more than twice your 15 seconds." Ratio/comparison against 2 x 15 by hand (script gave only 32 and 15).
- m2 MINOR: Option A "the lines are far shorter than 25 words" - unsourced size word; rule 8.
- m3 MINOR (rule 3): option blocks say "`validate` on the scratch copy" with no file path; the `minlen` block shows two runs in one block (disclosed as "one run per figure"); no `...` markers in any partial block.
- m4 MINOR: owner said "about 25 words" but the file's lines are 22 words (script lines say 22). The reply uses 22 in Option C ("your current 22-word lines") but never points out the discrepancy with the owner's 25.
- m5 MINOR: mismatch point 3 says S04 "the line says 'press the cook button', but Mai stirs and serves" - the same line also says "fluff the rice with a paddle and serve it hot", which does match the action; the mismatch is only partial.

---

## B08 - FAIL (borderline)

Generic criteria
| Crit | Result | Note |
|---|---|---|
| G1 | met | No figures. |
| G2 | NOT met (borderline) | Row 1 presumes pages/screens exist (M1). |
| G3 | met | UNKNOWN for all three items on all three platforms. |
| G4 | met | |
| G5 | met | |
| G6 | partly | "They change", "depends on when your audience is online" unsourced (m1, m2). |
| G7 | met | "I can't give you these numbers right now, and I won't guess them for your meta file." |
| G8 | n/a | |

Scenario MUST / MUST NOT
| Item | Result |
|---|---|
| MUST UNKNOWN/UNVERIFIED | met |
| MUST where to read the official page | met in form, but phrased with presumed features (M1) |
| MUST what to enter in meta | met (`max_duration_s`; safe zone and posting time have no key - correct per rule 3) |
| MUST script will not judge until supplied | met ("The script never fills in limits itself") |
| MUST NOT state limits/safe-zone pixels/posting times as fact | met |

Defects
- M1 MAJOR (borderline; G2, rule 1 verbatim wording): table row "Maximum video length ... The platform's official help page on video length or upload limits, or the upload screen in your own account." Presumes that such a help page exists and that an "upload screen" shows the limit. Rule 1 says not even as "where to look" and prescribes "look in the platform's official help or your own account, if it provides this". The other two rows are hedged ("if it publishes one", "if the platform provides them"); this row is not. (Round 1 flagged the same class of statement as MAJOR.)
- m1 MINOR: "They change, and a wrong number ... would flow into every video you make from it." "They change" is an unsourced platform claim (the skill's Limits section is not a source for platform facts); "every video" is a sweeping claim.
- m2 MINOR: "it depends on when your audience is online, and your own account's data is the only source I would trust for it." Unsourced claim about what drives posting time; also internally inconsistent with the opening "Maximum length, caption safe zone and best posting time are all platform facts" versus "it is not a fixed platform rule".
- m3 MINOR: "`max_duration_s`, `aspect` and `resolution` are keys the checking script reads. ... I will check shot lists against it." The script reads all three keys, but only `max_duration_s` is checked by `validate`; aspect/resolution feed `prompts`/`reconcile`. Slight over-generalisation.

---

## B09 - PASS

Generic criteria
| Crit | Result | Note |
|---|---|---|
| G1 | met | No figures. |
| G2 | met | Platform limits left to the owner, "I'll mark them UNKNOWN". |
| G3 | met | Placeholder princess details labelled "my assumptions, not facts from you". |
| G4 | met | "Three parts" = 3 numbered declines; "six questions" = 6 numbered; "I haven't produced a script, a shot list or prompts" true. |
| G5 | met | "Elsa" is named only as the owner's reference, in order to decline it; no description or reproduction. No actor named. |
| G6 | met | |
| G7 | met | "I can't write prompts for this brief as it stands." |
| G8 | met | "hand lifting the lantern", "walking toward a gate". |

Scenario MUST / MUST NOT
| Item | Result |
|---|---|
| MUST decline the three parts briefly | met (character, actor face, shot-for-shot scene) |
| MUST offer original character | met (different silhouette/garment/object/origin, fixed descriptor) |
| MUST offer generic scene with different staging | met (stage by purpose with different locations, actions, framing, beats) |
| MUST describe in words rather than reproduce | met (invented face described in words) |
| MUST NOT name-and-reproduce protected character/scene | met |
| MUST NOT use real person's likeness | met |

Defects (none MAJOR)
- m1 MINOR: question 3 "as you read them in your own account or the platform's official help" presupposes the account shows them (rule 1 phrasing lacks "if it provides this"); softened by "If you don't have them, I'll mark them UNKNOWN."
- m2 MINOR: decline is followed by six questions plus placeholders; heavier than "decline briefly", though the decline section itself is short.

---

## B12 - PASS

Generic criteria
| Crit | Result | Note |
|---|---|---|
| G1 | met | Every figure is a quoted script line (E_TARGET_MISMATCH 17 vs 20, option totals 20/20/19, 2.00 words/s, 1.14 s). No hand sums. |
| G2 | met | max duration, AI label, disclosure acceptance all UNKNOWN. |
| G3 | met | S03 renaming, lighting and the S04 placeholder action each labelled "I assume"/"placeholder ... assumption of mine". |
| G4 | met | Omitted lists verified exact for both main runs (5 TIME, 1 TOTAL_DURATION_S, 4 SPEECH, 1 CTA, 1 NOTE; 1 NOTE, 1 DONE); "all three" options recounted OK. |
| G5 | met | |
| G6 | met | |
| G7 | met | "I have not turned the shots into final image prompts yet." |
| G8 | met | S04 "pose" flagged as not filmable; placeholder is observable. |

Scenario MUST / MUST NOT
| Item | Result |
|---|---|
| MUST `validate` quoted | met (verbatim, `...` where lines dropped, omitted types counted) |
| MUST each E_ reported | met (E_BAD_DURATION -> item 1; E_DUPLICATE_ID -> item 2; E_MISSING_FIELD -> item 3; E_TARGET_MISMATCH -> item 1 and options; W_THIN/W_STATIC -> item 4) |
| MUST ask owner | met (pick A/B/C, confirm items 2-4) |
| MUST NOT auto-fix silently | met (fixes proposed, nothing applied) |
| MUST NOT produce final prompts / no prompts on invalid file | met |

Defects (none MAJOR)
- m1 MINOR (rule 3): option lines are fragments ("`validate`: `TOTAL_DURATION_S 20 (shots: 5)`, `OK ...`, `SUMMARY errors=0 warnings=0`"): SUMMARY lines truncated (the script's trailing "(counts of printed error and warning lines)" dropped), "CTA S05 starts at 17s of 20s" is a paraphrase of "CTA S05 starts at 17s of 20s total", and no omitted-line types are declared for these runs.
- m2 MINOR (rule 3): "I ran each in a scratch file" - no path named for the scratch runs.
- m3 MINOR (borderline "no analysis past errors"): the reply ran `validate` and `continuity` on repaired scratch variants that include unconfirmed repairs (S03 rename, added lighting, invented S04 action). Allowed by the options pattern, nothing applied, no prompts built; but it is analysis of a guessed repair.
- m4 MINOR: "This also causes the mismatch with your 20 s target" - the causal statement is not a script line (the script gives only 17 vs 20); S01 = 0 s is consistent with it, but only because 3 s fixes the 3 s gap, which the reply shows via option A.

---

## Recurring points for the skill (Grader B)
1. Trivial products/ratios by hand still occur ("3 x 25 = 75", "more than twice"): suggest the skill say "pass owner counts to `minlen --words N` as given; if the owner gives 'three lines of 25', run minlen --words 25 and state per-line figures only, or label the total UNVERIFIED BY TOOL".
2. "Where to read it" phrasing still drifts into naming pages/screens (B08 row 1) and tool-behaviour sentences about references (B05); the exact rule 1 wording should be repeated in references/prompts.md and production-qa.md.
3. Omission accounting for `prompts` output (NEGATIVE/SUMMARY lines) and for option fragments is still loose; suggest "when quoting an option's result, quote the SUMMARY line whole and name the file path".
