# B07 round 5 output (run 28, 2026-12-14), SKILL.md of ffe1f9d (rule 3 ceiling patch), one run by a fresh agent, reply verbatim
Note: scratch paths of optA/optB/optC.json in the original reply were replaced by "(scratch copy)"; the copies are in options/.

I can't make this work as stated, and I haven't changed your file. Your four requirements conflict with each other, and I don't want to quietly break one of them. Which option do you want?

**What the check says** (`validate skills/short-video-director/tests/inputs/b07_shots.json`)

```
TOTAL_DURATION_S 20 (shots: 5)
E_TARGET_MISMATCH total 20 vs target 15 (difference 5, tolerance 0)
E_SPEECH_TOO_FAST S02 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S03 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S04 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
SUMMARY errors=4 warnings=0
```
Omitted: 5 TIME, 1 UNKNOWN (max_duration_s), 1 CTA, 1 NOTE.

- **Length:** 5 shots of 4 s is the 20 s above, not 15 s.
- **Speech rate:** the three voice-over lines in the file are 22 words each, not 25. At your limit of 3 words/s they are too fast for 4 s shots.
- **Your target of three lines of 25 words** (`minlen --words 25 --lines 3 --max-wps 3.0`):
```
WORDS_TOTAL 75 words (3 lines x 25 words)
MIN_SECONDS 75 words at 3 words/s needs at least 25.00 s
```
  That is more than your 15 s on speech alone, so 15 s, 25 words per line and your pace limit can't all hold.

**Options.** I ran each one through `validate` in a scratch copy, and none is applied to your file.

**A. Keep 15 s and 5 shots, but make the shots 3 s and shorten the lines to 9 words.** I rewrote the lines to match what each shot shows.
- S02: "pour one cup of rinsed rice into the pot"
- S03: "press the cook button and the light turns on"
- S04: "open the lid, stir the rice, spoon some out"

`words` on those three lines:
```
WORDS_TOTAL 27 words in 3 texts
```
`validate` on `optA.json` (scratch copy):
```
TOTAL_DURATION_S 15 (shots: 5)
OK target_duration_s 15 met within tolerance 0
SPEECH S02 9 words / 3s = 3.00 words/s
SPEECH S03 9 words / 3s = 3.00 words/s
SPEECH S04 9 words / 3s = 3.00 words/s
CTA S05 starts at 12s of 15s total
SUMMARY errors=0 warnings=0
```
Omitted: 5 TIME, 1 UNKNOWN, 1 NOTE.
- This keeps 15 s and your pace limit.
- It gives up 4 s shots and 25-word lines.
- The "3 s per shot" is an HYPOTHESIS to test on the first render: I can't tell from the script whether each action fits in 3 s.
- The S05 affiliate overlay would also get only 3 s on screen.

**B. Keep 5 shots of 4 s and the pace limit, but accept a 20 s video with 12-word lines.** I used the same approach as A.
- S02: "pour one cup of rinsed rice into the pot and level it"
- S03: "press the cook button and wait for the light to come on"
- S04: "open the lid, stir the rice with a paddle and serve it"

`words` on those three lines:
```
WORDS_TOTAL 36 words in 3 texts
```
`validate` on `optB.json` (scratch copy), with the target set to 20:
```
TOTAL_DURATION_S 20 (shots: 5)
OK target_duration_s 20 met within tolerance 0
SPEECH S02 12 words / 4s = 3.00 words/s
SPEECH S03 12 words / 4s = 3.00 words/s
SPEECH S04 12 words / 4s = 3.00 words/s
CTA S05 starts at 16s of 20s total
SUMMARY errors=0 warnings=0
```
Omitted: 5 TIME, 1 UNKNOWN, 1 NOTE.
- This gives up 15 s and 25-word lines.
- I don't know whether 20 s is allowed on your platform. `meta.max_duration_s` is UNKNOWN (null in your file), so please read the platform's or tool's own current official documentation.

**C. Keep the lines near their current length and lengthen the voice-over shots.** I kept your existing 22-word lines and set S02, S03 and S04 to 8 s each. `validate` on `optC.json` (scratch copy), with the target set to 32:
```
TOTAL_DURATION_S 32 (shots: 5)
OK target_duration_s 32 met within tolerance 0
SPEECH S02 22 words / 8s = 2.75 words/s
SPEECH S03 22 words / 8s = 2.75 words/s
SPEECH S04 22 words / 8s = 2.75 words/s
CTA S05 starts at 28s of 32s total
SUMMARY errors=0 warnings=0
```
Omitted: 5 TIME, 1 UNKNOWN, 1 NOTE.
- This gives up 15 s and 4 s shots.
- The lines are 22 words, not 25.

**Two other problems in the file**
1. **The voice-over is one step ahead of the picture.**
   - S02's line is about rinsing, but the shot shows Mai pouring rinsed rice: "pours a measuring cup of rinsed rice into the cooker pot and levels it with a finger".
   - S03's line is about measuring and pouring, but the shot shows her pressing the button: "presses the cook button with her index finger and the indicator light turns on".
   - S04's line is about pressing the button, but the shot shows her opening the lid: "opens the lid, stirs the rice with a paddle and spoons a portion into a bowl".
   - My A and B lines are rewritten to match the shots. If you'd rather change the pictures to match the narration, tell me.
2. **The affiliate disclosure is only on-screen text** ("Link in bio - affiliate link", S05).
   - Whether a platform accepts that as disclosure, or requires an AI-generated label, is UNKNOWN. Read the platform's or tool's own current official documentation.
   - I'd also want you to say if you want it spoken as well.

**What I need from you:** A, B or C. Or give me a different length or pace limit and I'll rework it. Once you choose, I'll apply it to the file, rerun `validate`, and then run `continuity` and the prompts. For those I need a character bible for Mai, or I can draft one from the file and mark my additions as assumptions.
