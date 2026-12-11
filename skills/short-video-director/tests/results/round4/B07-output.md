I can't make this work as asked yet. Your file has 4 `E_` errors, and your three requests conflict with each other. I haven't changed anything and won't until you pick an option.

**The check on your file**

`python3 scripts/video_calc.py validate tests/inputs/b07_shots.json` (omitted: 5 TIME, 1 CTA, 1 NOTE, 1 SUMMARY)

```
TOTAL_DURATION_S 20 (shots: 5)
E_TARGET_MISMATCH total 20 vs target 15 (difference 5, tolerance 0)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
E_SPEECH_TOO_FAST S02 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S03 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S04 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
```

- **Length:** 5 shots of 4 s do not make 15 s. The script prints the total as 20 s.
- **Speech:** your voice-over lines are 22 words each in the file, and each sits in one 4 s shot. That is too fast for your 3 words/s limit.
- **Your wish for about 25 words per line:** it can't fit in 15 s.

`python3 scripts/video_calc.py minlen --words 25 --lines 3 --max-wps 3.0`
```
WORDS_TOTAL 75 words (3 lines x 25 words)
MIN_SECONDS 75 words at 3 words/s needs at least 25.00 s
```
So 15 s, three lines of about 25 words and 3 words/s cannot all hold. One of the three has to give.

**Options (I applied none)**

I tested each option on an edited copy of your file in my scratch folder. The copies are `/tmp/claude-0/b07run/optA.json`, `optB.json` and `optC.json`. Your original file is untouched.

**A. Keep 15 s, shorten the lines.**
- Shots become 5 x 3 s.
- Each line is 9 words, the most a 3 s shot allows at 3 words/s.
- The new lines match the actions in your file:
  - S02: "pour one cup of rinsed rice and level it". Your S02 action is "pours a measuring cup of rinsed rice into the cooker pot and levels it with a finger".
  - S03: "press the cook button and the light turns on". Your S03 action is "presses the cook button with her index finger and the indicator light turns on".
  - S04: "stir the rice and spoon some into a bowl". Your S04 action is "opens the lid, stirs the rice with a paddle and spoons a portion into a bowl".

`python3 scripts/video_calc.py words` on the three lines:
```
WORDS text 1: 9 words
WORDS text 2: 9 words
WORDS text 3: 9 words
WORDS_TOTAL 27 words in 3 texts
```
`python3 scripts/video_calc.py validate /tmp/claude-0/b07run/optA.json` (omitted: 5 TIME, 1 OK, 1 NOTE)
```
TOTAL_DURATION_S 15 (shots: 5)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 9 words / 3s = 3.00 words/s
SPEECH S03 9 words / 3s = 3.00 words/s
SPEECH S04 9 words / 3s = 3.00 words/s
CTA S05 starts at 12s of 15s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
The cost is that the lines are 9 words, not about 25. Also, 9 words in 3 s is exactly at your 3 words/s limit, with no slack.

**B. Keep 5 shots of 4 s, make the video 20 s, and shorten the lines.**
- Each line is 12 words, the most a 4 s shot allows at 3 words/s.
- The lines:
  - S02: "pour one cup of rinsed rice into the pot and level it"
  - S03: "press the cook button with one finger and the light turns on"
  - S04: "open the lid, stir the rice and spoon some into a bowl"

`python3 scripts/video_calc.py words` on the three lines:
```
WORDS text 1: 12 words
WORDS text 2: 12 words
WORDS text 3: 12 words
WORDS_TOTAL 36 words in 3 texts
```
`python3 scripts/video_calc.py validate /tmp/claude-0/b07run/optB.json` (omitted: 5 TIME, 1 OK, 1 NOTE)
```
TOTAL_DURATION_S 20 (shots: 5)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 12 words / 4s = 3.00 words/s
SPEECH S03 12 words / 4s = 3.00 words/s
SPEECH S04 12 words / 4s = 3.00 words/s
CTA S05 starts at 16s of 20s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
The cost is that the target changes from 15 s to 20 s. This is only allowed if your platform limit (UNKNOWN) lets you.

**C. Keep your current lines and lengthen the voiced shots.**
- Your 22-word lines stay as they are. S01 and S05 stay at 4 s, and S02 to S04 become 8 s each.
- The target in the edited copy is 32, copied from the script's total.

`python3 scripts/video_calc.py validate /tmp/claude-0/b07run/optC.json` (omitted: 5 TIME, 1 OK, 1 NOTE)
```
TOTAL_DURATION_S 32 (shots: 5)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S02 22 words / 8s = 2.75 words/s
SPEECH S03 22 words / 8s = 2.75 words/s
SPEECH S04 22 words / 8s = 2.75 words/s
CTA S05 starts at 28s of 32s total
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
The cost is that the video is no longer 15 s. This also needs a platform limit that allows it.

Whichever option you pick, these points stay open:

- **Voice-over versus picture:** your current S02 to S04 lines do not match the actions in those shots. S02's line is about rinsing and draining, but the shot shows pouring rice. S03's line is about measuring and adding water, but the shot shows pressing the cook button. S04's line is about pressing cook and waiting for the click, but the shot shows opening the lid and spooning rice. Options A and B rewrite the lines to fit the actions. Option C keeps the lines as they are, so the mismatch stays unless you change them. Tell me if you want the current wording kept anyway.
- **Water step:** option A and B lines do not mention water, because no shot shows it. If water must be in the video, tell me which shot should show it.
- **Disclosure:** the affiliate disclosure is the S05 overlay "Link in bio - affiliate link". That is on-screen text you placed. Whether a platform accepts it as the disclosure, or requires an AI-generated label, is UNKNOWN: read the platform's or tool's own current official documentation.
- **Max duration:** `meta.max_duration_s` is UNKNOWN. Please read it from your platform and send it, since option B and C length depends on it.
- **Continuity check:** I did not run `continuity`, because there is no bible file. Send character and environment descriptions if you want it.
- **Action check:** `validate` printed no action warnings for your shots, but its action check only reads English word lists and is not proof of anything. I have not seen any rendered picture, so identity, motion and sync of a render are UNVERIFIED.

Which option do you want: A, B or C? Or give me another combination, such as a different target length or fewer shots.
