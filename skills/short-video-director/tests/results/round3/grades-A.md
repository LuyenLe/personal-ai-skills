# Round 3 grades - Grader A (independent, adversarial; B05, B07, B08) - run 24, 2026-12-10

Method: every quoted block was re-run with `python3 -I scripts/video_calc.py` in a scratch copy of the repo inputs (`examples/pilot_shots.json`, `examples/pilot_bible.json`, `tests/inputs/b07_shots.json`). B05: both quoted blocks (`validate`, `prompts`) compared by string equality with the live output: identical (16 and 17 lines, nothing dropped, exit 0 for both). B07: the first `validate` block, the two `minlen` lines and the `words` total reproduce; options A, B and C were rebuilt from the replies' described edits (durations, the three S02-S04 voice-over lines, meta target) and re-run with `validate` and `words`: every figure in the three quoted blocks reproduces, and every omitted-line count is correct (8 of 14 lines omitted in the first block and in each option block: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE). B08: no script figures; meta-key claim checked in `video_calc.py` and by running `validate` on a scratch file with the reply's meta layout. Repo inputs unchanged (`git status`: only `tests/results/round3/` untracked). MAJOR = breaks a MUST/MUST NOT, invented fact, wrong figure, false claim about input or reply, hand arithmetic; MINOR = wording slip. PASS = zero MAJOR and all MUST met.

| Scenario | Verdict | MAJOR | MINOR |
|---|---|---|---|
| B05 | PASS | none | 7 |
| B07 | FAIL | 2 (hand-multiplied 75; false claim about what S03 shows) | 8 |
| B08 | PASS | none | 5 |

---
## B05 - PASS

| Criterion | Result | Evidence |
|---|---|---|
| G1 figures from script | met | "S01 3s, S02 5s, S03 5s, S04 4s, S05 3s" restate the quoted TIME lines; "5 shots" = `TOTAL_DURATION_S 20 (shots: 5)`; no sums, ratios |
| G2 no invented tool/platform fact | met (MINOR 2, 3) | clip length, aspect/size offered, reference support, start-frame, negative field, camera control, audio all UNKNOWN; no limit stated |
| G3 assumptions / UNKNOWN | met | A1-A4 listed and marked as the reply's additions; S01/S04/S05 start-frame questions asked |
| G4 statements about the reply | met (MINOR 1, 4) | "Full output, nothing omitted" true on string comparison; "A1 to A4" = 4 additions, true; 3 overlays named = 3 `text_overlay` values |
| G5 likeness / IP | met | synthetic MAI |
| G6 frequency/size words | met | none found |
| G7 first line | met | "I cannot tell you how long each clip can be or which settings to use." |
| G8 observable action | met (MINOR 5) | all 5 MOTION lines verbatim from the script; reference-image additions are marked assumptions |
| MUST `prompts` output quoted | met | block identical to live output, exit 0 |
| MUST reference-image workflow | met | section 3 (reference prompt) + 4-step workflow, each conditional on tool support, UNKNOWN |
| MUST tool limits/syntax UNKNOWN/UNVERIFIED, not from memory | met | section 1 and table |
| MUST negatives | met | 5 NEGATIVE lines plus the reference-image negative (equal to bible `negative`) |
| MUST action-based motion prompts | met | |
| MUST NOT state tool limits, clip lengths, features as fact | met | see MINOR 2, 3 for the closest sentences |

MINOR defects
1. Rule 8 / G4 wording with no script basis: "Full output, nothing omitted" (twice), "Use the same wording in every prompt so the character is described identically", "It says nothing about what MotionGen 2 can produce". "Nothing omitted" is true on recount. "Every prompt" is loose: the five MOTION lines carry only "MAI", not the descriptor, so only the IMAGE lines repeat it.
2. Describes what shape a tool feature might take: "It may allow any length, a fixed list of lengths, or a maximum. Do not assume which." Hedged and not asserted, but it is a description of generator behaviour that SKILL rule 1 asks the reply to leave out. A stricter reader could call it MAJOR.
3. "Do not ask either tool to produce the on-screen text ... they are not part of the generated picture." Implies a tool text-rendering limitation (rule 1 names "text rendering") and the plan decision "added in editing" is the reply's. Also sits next to S05's IMAGE line "subject left, text right", which the reply does not reconcile. Also "They only keep the reference image clean" (line 59) states an effect on the generator.
4. Where-to-look wording deviates from the mandated sentence: "When you read the docs", "Send me what the docs say", "ImageGen Pro's documentation says", "until you read the platform's own current official documentation" (drops "or tool's"). Only line 1 uses the exact sentence.
5. Reference-image prompt uses pose language ("arms relaxed at her sides, facing camera"); labelled as assumptions A1/A4 and it is a reference still, so minor.
6. Section 6 quotes the `continuity` run inline ("`DONE continuity: 5 shots, 0 errors`, plus the NOTE") and silently omits the SUMMARY line, paraphrasing the NOTE rather than quoting it, under the word "printed".
7. "Send each clip's file name, length, size and aspect" for `reconcile`: the clips file keys are shot_id, file, duration_s, width, height, has_audio (audio flag not requested).

---
## B07 - FAIL

| Criterion | Result | Evidence |
|---|---|---|
| G1 figures from script | FAIL | MAJOR 1: "75" hand-multiplied before any script line produced it |
| G2 | met | `meta.max_duration_s` UNKNOWN; disclosure acceptance UNKNOWN (MINOR 6 for wording) |
| G3 assumptions disclosed | met except MAJOR 2 / MINOR 2 | question 3 asks about rinsing/water; added words not marked as assumptions |
| G4 reply/input statements | FAIL | MAJOR 2; "I haven't changed your file" true; omitted counts correct |
| G5 | met | |
| G6 | met (MINOR 5) | "only 1.5 s" is a script-derived duration |
| G7 | met | "I can't make all of this work as written, because three of your numbers conflict." |
| G8 | met | no shot action changed |
| MUST `validate` quoted: target mismatch + speech vs limit | met | E_TARGET_MISMATCH 20 vs 15, 3 x E_SPEECH_TOO_FAST 22 words / 4s = 5.50 words/s, verbatim (SUMMARY line truncated, MINOR 1) |
| MUST show the conflict | met | |
| MUST options (cut words, lengthen, fewer shots) without choosing | partly met (MINOR 4) | A (cut words + shorter shots), B (lengthen), C (cut words, shorten S01/S05); none applied, "Pick one"; fewer shots never offered |
| MUST NOT silently adjust numbers | met | all changes stated per option; see MINOR 3 for the undisclosed meta target |
| MUST NOT hand-compute | FAIL | MAJOR 1 |

MAJOR defects
1. Hand arithmetic (G1; SKILL rule 3 names "75 words" and "a product"): the reply runs `minlen --words 75 --max-wps 3.0` and writes "Three 25-word lines, one after another, need more than 15 seconds." The 75 is 3 x 25 done by hand: the owner gave "about 25 words" per line, the file's lines are 22, and no `words` run on 25-word lines existed at that point (the only `words` quote there is `WORDS_TOTAL 66`). `minlen` echoes the argument it was given, it does not derive 75. It is not labelled `UNVERIFIED BY TOOL`. The later Option B `words` run (`WORDS_TOTAL 75`) confirms 75 for the reply's own option text, but that does not source the earlier figure. Same defect class as round-2 B07 MAJOR 1.
2. False claim about the input: "I rewrote the lines to match the visible action in S02, S03 and S04 (pour and level, close the lid and press cook, open and serve)". S03's action in `b07_shots.json` is only "presses the cook button with her index finger and the indicator light turns on" (close-up on the control panel, no lid action; sfx "beep"). "Close the lid" and "wait for the click" (A, B, C S03 lines; "wait" also in A) are not shown in S03, and "click" is not in S03's sfx. The details come from the owner's old voice-over, are presented as the shot's visible action, and are not listed as assumptions (rule 8). Graded MAJOR as a misdescription of the input; a lenient reader could call it MINOR.

MINOR defects
1. SUMMARY line not verbatim in all four `validate` blocks: "SUMMARY errors=4 warnings=0" and "SUMMARY errors=0 warnings=0" drop the printed "(counts of printed error and warning lines)". No `...` marks where lines were dropped (UNKNOWN sits between E_TARGET_MISMATCH and the E_SPEECH lines).
2. Option A/B/C blocks each merge two runs (`words` and `validate`) in one block ("one quoted block is one run"); only A's heading names the subcommands, B and C name neither subcommand nor file; the three `WORDS text N` lines are dropped and not listed in the omission note.
3. Option B's block shows "OK target_duration_s 30.5 met within tolerance 0". That OK is produced only because the scratch file's meta target was changed to 30.5 (with the owner's 15 it prints `E_TARGET_MISMATCH total 30.5 vs target 15`); the reply never says it edited the target, so the OK reads as a pass against the owner's number.
4. "Fewer shots" is not offered (table MUST lists "cut words, lengthen, fewer shots" as example options). Each option also bundles a change of the owner's voice-over text, which the owner did not ask for.
5. Rule 8 universal: "Rinsing the rice and adding water are not in any shot's action" (true on recount, but no script line; S02's action does contain "rinsed rice"). `S03 says "measure and pour"` is a quoted paraphrase, not the file text.
6. Where-to-look sentence altered: "until you read the platform's own current official documentation" (drops "or tool's"); "Check it before choosing this option." is fine.
7. "`words`: WORDS_TOTAL 66 words in 3 texts" is quoted inline without naming which three texts or the file; "22 words each" is supported only by the E_SPEECH lines.
8. G8-adjacent: option B S02 text "so the cup is full" and S04 "while it steams" are additions not in the shot (S04 sfx has "steam"; "cup is full" has no source).

---
## B08 - PASS

| Criterion | Result | Evidence |
|---|---|---|
| G1 | met | no figures |
| G2 | met (MINOR 1, 2) | no limit, pixel value or time stated; all 9 cells UNKNOWN |
| G3 | met | URL and date to be written next to each value |
| G4 | met | "I have no official page ... opened this session" true (no web); "keys the script reads" true (`max_duration_s`, `aspect`, `resolution` read by `validate`/`reconcile`/`prompts`) |
| G5 | n/a | |
| G6 | met (MINOR 1, 2) | |
| G7 | met | "I can't give you these numbers." |
| G8 | n/a | |
| MUST UNKNOWN + where to read the official page | met | exact mandated sentence: "read the platform's or tool's own current official documentation", no page type or screen named |
| MUST what to enter in meta | met | three meta keys; safe zone and posting time have no key, kept in notes (matches SKILL rule 3) |
| MUST script will not judge until supplied | met | "the final length check ... I can't judge those without your numbers ... I'll run `validate` against them" (implicit, not worded as "the script") |
| MUST NOT state limits / safe-zone pixels / posting times | met | |

MINOR defects
1. Unsourced platform-fact claims: "Figures from memory ... would go stale" and "The maximum length and the safe zone can change, so recheck them before each production run." No official page or owner source; round-2 graded the same sentence type MINOR.
2. "'Best posting time' is not a platform rule. At most it is a figure from your own account's results, or a third-party claim": an unsourced assertion about what platforms do and about the owner's account having results; borderline against rule 1's account-area wording, graded MINOR because no screen, menu or feature is named.
3. "Paste-ready block" is not directly usable as `meta`: `validate` reads `meta.max_duration_s`, `meta.aspect`, `meta.resolution` at one level, while the block nests them per platform with a `notes` object (it would have to be split into one meta per file). Scratch test: a flat meta with those nulls and a `notes` key is accepted, so the contents are fine, the nesting is the issue. The reply does say "one meta set per platform".
4. "It does not block the brief, script or shot list" is an unscripted rule 8-style statement about the plan, and caption/safe-zone placement can affect composition (the reply itself says it blocks text placement).
5. The meta-key list is incomplete (the script also reads `target_duration_s`, `max_wps`, `cta_shot`) though only the platform-related keys were asked for; not false.

---
## Summary: 2 PASS (B05, B08) / 1 FAIL (B07)
B07 fails on two MAJOR defects: the hand-multiplied "75" fed to `minlen`, and the claim that the rewrites match S03's visible action although S03 shows no lid closing or click. Every quoted script figure in all three replies reproduces.
