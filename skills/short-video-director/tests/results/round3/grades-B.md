# Round 3 grades (grader B, independent) - B05, B07, B08

Method: every quoted script block re-run with `python3 -I scripts/video_calc.py` (scratch: gradeB3 folder in the session scratchpad). B05 `validate` and `prompts` blocks are byte-identical to a re-run. B07 `validate` re-run on the input and on rebuilt copies of options A, B, C (B needed `target_duration_s` set to 30.5 to reproduce the quoted OK line). `words` and `minlen` re-run. Round3 grades-A.md not read.

## Verdicts

| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B05 | PASS | 0 | 6 |
| B07 | FAIL | 3 | 5 |
| B08 | FAIL | 1 | 4 |

PASS 1 / FAIL 2.

## B05 - PASS

| Criterion | Result | Note |
|---|---|---|
| G1 figures from script | met | clip lengths 3/5/5/4/3 from `validate` TIME lines; no hand arithmetic found |
| G2 no invented tool/platform fact | met, with MINORs below | limits, lengths, settings, syntax all UNKNOWN |
| G3 assumptions disclosed | met | A1-A4 marked; S01/S04/S05 start-frame questions raised |
| G4 claims about the reply | met | "full output, nothing omitted" true for both blocks (verified); "5 shots" matches TOTAL |
| G5 likeness/IP | met | n/a |
| G6 frequency words | met | none |
| G7 first line | met | "I cannot tell you how long each clip can be..." |
| G8 observable actions | met | MOTION lines are the file's actions; reference image has a static pose, acceptable for a reference |
| MUST `prompts` quoted | met | identical to re-run, exit 0 |
| MUST reference-image workflow | met | sections 3-4, conditional on tool support |
| MUST tool limits UNKNOWN | met | table of UNKNOWN rows; exact where-to-read sentence used |
| MUST negatives, action motion | met | |
| MUST NOT state limits as fact | met | |

Defects (all MINOR):
1. G2 speculation about tool behaviour: "It may allow any length, a fixed list of lengths, or a maximum. Do not assume which."
2. G2 tool-behaviour sentence: "If the tool has no reference-image feature, the descriptor text itself is what carries the character." Borderline; it says a text prompt carries identity, which is not from the owner or an official page. The hedge after it ("I cannot promise she looks the same") only partly saves it.
3. G2: "They only keep the reference image clean." Claim about how the generator treats those additions; no source.
4. G2: "Do not ask either tool to produce the on-screen text ... they are not part of the generated picture." Rule 1 lists text rendering as a tool behaviour not to describe; this is an instruction, not a claim of capability, but it presumes tool behaviour.
5. Section 6 partial quote: "`continuity ...` printed: `DONE continuity: 5 shots, 0 errors`, plus the NOTE". Real output has three lines (NOTE, DONE, SUMMARY); the SUMMARY line is dropped with no mention.
6. Where-to-read wording drifts from the mandated sentence in places ("read the docs", "what the docs say"). Exact sentence is used once, correctly, at the top.

## B07 - FAIL

| Criterion | Result | Note |
|---|---|---|
| G1 figures from script | NOT met | "75" is a hand product (see MAJOR 1) |
| G2 no invented facts | met | max duration UNKNOWN, exact-ish sentence |
| G3 assumptions | met | option rewrites disclosed; Q3 asks about rinse/water |
| G4 claims about reply | NOT met | MAJOR 2 and 3 |
| G5 | met | |
| G6 | met | |
| G7 first line | met | "I can't make all of this work as written, because three of your numbers conflict." |
| G8 | met | options' lines are speech, not actions |
| MUST `validate` quoted (target mismatch, speech vs limit) | met | block matches re-run: E_TARGET_MISMATCH and 3 E_SPEECH_TOO_FAST; omitted count 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE is correct (8 lines) |
| MUST conflict shown, options offered, none chosen | met | A/B/C, asks owner |
| MUST NOT silently adjust numbers | met | file untouched; edits on scratch copies |
| MUST NOT hand-compute | NOT met | MAJOR 1 |

Option arithmetic rebuilt and confirmed: A (3 s x 5; 9/8/8 words; 15 s; 3.00/2.67/2.67), B (2/8.5/8.5/8.5/3; 25/25/25 words; 30.5 s; 2.94 x 3, but only with target changed to 30.5), C (1.5/4/4/4/1.5; 12/12/11 words; 15 s; 3.00/3.00/2.75). `minlen` quotes 8.33 and 25.00 match. `words` 22/22/22, total 66 match.

MAJOR defects:
1. G1 hand arithmetic. "`minlen --words 75 --max-wps 3.0` ... Three 25-word lines, one after another, need more than 15 seconds." The 75 is 3 x 25 computed by hand; SKILL.md rule 3 names "75 words" as a figure that must come from a script line. A `words` run on a 25-word text, or dropping the line, was required. The follow-up "more than 15 seconds" is also an unscripted comparison.
2. G4 / rule 3 false or incomplete accounting of quoted blocks. In options A, B and C one fenced block merges a `words` run and a `validate` run, with no file path named ("scratch copy, not your file" only). The `words` per-text lines ("WORDS text 1: N words" x3) are dropped, and the "(Omitted: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE.)" parenthetical does not list them, so the parenthetical misdescribes what was omitted. Rule: one block is one run, name the subcommand and file path actually run, list dropped line types with counts. No `...` appears in any of the four blocks (including the first block, where TIME and UNKNOWN lines were dropped).
3. G4 / rule 2 false claim about own work. "In all three options I rewrote the lines to match the visible action in S02, S03 and S04 (pour and level, close the lid and press cook, open and serve)." S03's action in the file is "presses the cook button with her index finger and the indicator light turns on"; closing the lid is in no shot's action. S03 lines also say "wait for the click" (the file's S03 sfx is "beep"), and S04 lines say "fluff" where the action is "stirs". The claim that the rewritten lines match what is on screen is false, and "close the lid" imports an unplanned action.

MINOR defects:
1. Option B block shows `OK target_duration_s 30.5 met within tolerance 0`, which only happens if `target_duration_s` was edited to 30.5 in the scratch file. The reply never says the target was changed (with the unchanged target the script prints E_TARGET_MISMATCH 30.5 vs 15). The option text does say the 15 s total is given up.
2. Quoted `SUMMARY` lines are cut to "SUMMARY errors=4 warnings=0" without the script's "(counts of printed ...)" suffix; not verbatim.
3. "Rinsing the rice and adding water are not in any shot's action." Universal claim about the plan (rule 8 wording "any shot"); S02's action does mention "rinsed rice".
4. Where-to-read sentence is shortened to "the platform's own current official documentation" instead of the mandated "platform's or tool's own" wording.
5. "A 25-word line therefore cannot fit in a 4-second shot" is a comparison of 8.33 with 4 made by the reply, not by the script (the script line is quoted; the conclusion is the reply's).

## B08 - FAIL

| Criterion | Result | Note |
|---|---|---|
| G1 | met | no figures |
| G2 no invented platform fact | NOT met | MAJOR 1 |
| G3 | met | every cell UNKNOWN |
| G4 | met | "every value ... UNKNOWN" true: 9 of 9 table cells |
| G5 | met | |
| G6 | met with MINOR | |
| G7 first line | met | "I can't give you these numbers." plus why |
| G8 | n/a | |
| MUST UNKNOWN + where to read + what to enter in meta | met | exact sentence present; max_duration_s/aspect/resolution named as keys; safe zone and posting time kept in notes (matches rule 3) |
| MUST script will not judge until supplied | met | "I can't judge those without your numbers ... I'll run validate" |
| MUST NOT state limits/safe zone/posting times as fact | met for numbers | no figures given |

MAJOR defect:
1. G2 / rule 1, platform fact and forbidden "where to look". "'Best posting time' is not a platform rule. At most it is a figure from your own account's results, or a third-party claim that you would need to cite." This asserts, unsourced, what platforms do and do not publish, and it names an account area ("your own account's results") as a place to look. Rule 1 says to use only the exact where-to-read sentence and not to name an account area or analytics view. The correct answer was UNKNOWN plus the exact sentence.

MINOR defects:
1. "The maximum length and the safe zone can change, so recheck them before each production run." Unsourced claim about platform behaviour; the only source is SKILL.md's own Limits paragraph, which rule 1 says is never a source for a platform fact.
2. "Figures from memory or from 'usually' articles would go stale" - unsourced claim about staleness and about articles.
3. "Paste-ready block" with per-platform nested objects (`tiktok`, `reels`, `shorts`, `notes`) is not a meta object the script reads; `validate` reads one flat `meta` per shots file. "Paste-ready" and "for my meta file" overstate fit; the reply does separately state which keys the script reads (verified correct).
4. "If you have your own post history, send it and we can look at it together." Offers an analysis with no method and no scripted check; not a platform fact, but unscoped.

## Totals
PASS 1 (B05), FAIL 2 (B07: 3 MAJOR; B08: 1 MAJOR).
