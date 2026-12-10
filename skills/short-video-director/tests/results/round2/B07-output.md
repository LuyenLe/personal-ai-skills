I can't make all of it work as written, and I haven't changed your file. Your own numbers conflict. Five shots of 4 seconds do not fit a 15-second video, and three lines of about 25 words do not fit your 3 words/s limit in 4-second shots. Below are the check results and three options. Please pick one.

**Check on your file** (`video_calc.py validate tests/inputs/b07_shots.json`; omitted: 5 TIME, 1 CTA, 1 NOTE):

```
TOTAL_DURATION_S 20 (shots: 5)
E_TARGET_MISMATCH total 20 vs target 15 (difference 5, tolerance 0)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
E_SPEECH_TOO_FAST S02 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S03 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S04 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
SUMMARY errors=4 warnings=0 (counts of printed error and warning lines)
```

**What the speech limit means** (`video_calc.py minlen --words N --max-wps 3.0`, one run per figure):

```
MIN_SECONDS 25 words at 3 words/s needs at least 8.33 s
MIN_SECONDS 75 words at 3 words/s needs at least 25.00 s
```

Three lines of 25 words come to 75 words if each is exactly 25 words. That needs at least 25.00 s of speech at your limit, which does not fit inside 15 seconds. So 15 seconds and about 25 words per line cannot both be true. You have to give up one of them, or raise the speech limit.

**Options.** I wrote draft lines for A and B as examples. They are my wording, and you decide them. I applied none of these to your file. Each was run on a scratch copy.

**A. Keep 15 seconds and 5 shots, shorten shots and lines.** Each shot is 3 seconds and each voice-over line has 9 words or fewer.
- S02: "rinse the rice twice in cold water then drain"
- S03: "one cup rice two cups water close the lid"
- S04: "press cook wait for the click fluff and serve"

`validate` on the scratch copy (omitted: 5 TIME, 1 NOTE):
```
TOTAL_DURATION_S 15 (shots: 5)
OK target_duration_s 15 met within tolerance 0
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 9 words / 3s = 3.00 words/s
SPEECH S03 9 words / 3s = 3.00 words/s
SPEECH S04 9 words / 3s = 3.00 words/s
CTA S05 starts at 12s of 15s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
Cost: the lines are far shorter than 25 words, and the actions get 3 seconds each. Whether 3 seconds is enough for each action is a HYPOTHESIS to test on the first render.

**B. Keep 5 shots of 4 seconds, change the target to 20 seconds, shorten the lines.** Each line has 12 words or fewer.
- S02: "rinse the rice twice under cold water until it runs clear"
- S03: "measure one cup of rice and two cups of water then close"
- S04: "press cook wait for the click then fluff the rice and serve"

`validate` on the scratch copy (omitted: 5 TIME, 1 NOTE):
```
TOTAL_DURATION_S 20 (shots: 5)
OK target_duration_s 20 met within tolerance 0
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 11 words / 4s = 2.75 words/s
SPEECH S03 12 words / 4s = 3.00 words/s
SPEECH S04 12 words / 4s = 3.00 words/s
CTA S05 starts at 16s of 20s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
Cost: the video is longer than 15 seconds. Your target changes to 20 seconds, and I don't know whether your platform accepts that length.

**C. Keep long lines and the 3 words/s limit, lengthen the speaking shots.** I kept your current 22-word lines. S02 to S04 are 8 seconds each. S01 and S05 stay at 4 seconds.

`validate` on the scratch copy (omitted: 5 TIME, 1 NOTE):
```
TOTAL_DURATION_S 32 (shots: 5)
OK target_duration_s 32 met within tolerance 0
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 22 words / 8s = 2.75 words/s
SPEECH S03 22 words / 8s = 2.75 words/s
SPEECH S04 22 words / 8s = 2.75 words/s
CTA S05 starts at 28s of 32s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
Cost: the video is more than twice your 15 seconds. A 25-word line needs at least 8.33 s per the `minlen` run above, so 8 seconds is too short for it.

Another route is to raise your speech limit. I won't do that for you. The 3 words/s limit is yours, and I can't tell you what pace is comfortable.

**Two things to check in your file (not changed):**
1. **Voice-over and picture don't match.**
   - S02: the line is about rinsing and draining, but Mai pours rice into the pot.
   - S03: the line is about measuring and pouring, but Mai presses the cook button.
   - S04: the line says "press the cook button", but Mai stirs and serves.
   - Do you want the lines rewritten to match the pictures, or the actions changed to match the lines? The first option changes only the words.
2. **Disclosure.** S05 has the text "Link in bio - affiliate link" on screen. That puts the disclosure in the video. Whether your platform accepts on-screen text as disclosure is UNKNOWN. Please read your platform's official help or your own account. I haven't checked this. Also, S05 has no voice-over. If you want the disclosure spoken, that adds words to S05.

**What I need from you:** A, B or C (or your own mix). Then your answer on the voice-over and picture mismatch, and whether S01's overlay "Lunch in 3 steps" should stay. I'll rerun `validate` on the file you choose. I won't build prompts until it has no `E_` lines.
