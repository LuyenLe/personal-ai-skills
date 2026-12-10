I can't make all of this work as written, because three of your numbers conflict. I haven't changed your file. Pick one of the three options below and I'll apply it.

**What the checker says about your file** (`validate tests/inputs/b07_shots.json`)

```
TOTAL_DURATION_S 20 (shots: 5)
E_TARGET_MISMATCH total 20 vs target 15 (difference 5, tolerance 0)
E_SPEECH_TOO_FAST S02 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S03 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S04 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
SUMMARY errors=4 warnings=0
```
(Omitted: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE.)

- Five shots of 4 seconds is the 20-second total above, not 15.
- Your three voice-over lines are 22 words each (`words`: WORDS_TOTAL 66 words in 3 texts), not about 25.
- At your 3 words/s limit, `minlen --words 25 --max-wps 3.0` gives "MIN_SECONDS 25 words at 3 words/s needs at least 8.33 s". A 25-word line therefore cannot fit in a 4-second shot.
- `minlen --words 75 --max-wps 3.0` gives "MIN_SECONDS 75 words at 3 words/s needs at least 25.00 s". Three 25-word lines, one after another, need more than 15 seconds.
- The current lines also don't match what is on screen. S02 says "rinse the rice" while Mai pours rice. S03 says "measure and pour" while she presses the cook button. In all three options I rewrote the lines to match the visible action in S02, S03 and S04 (pour and level, close the lid and press cook, open and serve).

**Option A: 15 s, five shots of 3 s, short lines (about 8-9 words)**
- S02: "measure one cup of rice and level it off"
- S03: "close the lid then press cook and wait"
- S04: "open it fluff the rice and serve hot"
- This gives up your 4-second shots and your 25-word lines. S02 is exactly at your limit.

`validate` on the edited file (scratch copy, not your file) and `words` on the three lines:
```
WORDS_TOTAL 25 words in 3 texts
TOTAL_DURATION_S 15 (shots: 5)
OK target_duration_s 15 met within tolerance 0
SPEECH S02 9 words / 3s = 3.00 words/s
SPEECH S03 8 words / 3s = 2.67 words/s
SPEECH S04 8 words / 3s = 2.67 words/s
SUMMARY errors=0 warnings=0
```
(Omitted: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE.)

**Option B: keep 25-word lines, let the video run longer**
- S01 2 s, S02-S04 8.5 s each, S05 3 s. You give up the 15-second total.
- S02: "start with one cup of rinsed rice and pour it into the pot then level the top with your finger so the cup is full"
- S03: "close the lid and press the cook button with one finger then watch for the indicator light to turn on and wait for the click"
- S04: "when it clicks open the lid stir the rice with the paddle spoon a portion into a bowl and serve it hot while it steams"

```
WORDS_TOTAL 75 words in 3 texts
TOTAL_DURATION_S 30.5 (shots: 5)
OK target_duration_s 30.5 met within tolerance 0
SPEECH S02 25 words / 8.5s = 2.94 words/s
SPEECH S03 25 words / 8.5s = 2.94 words/s
SPEECH S04 25 words / 8.5s = 2.94 words/s
SUMMARY errors=0 warnings=0
```
(Omitted: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE.)
- Your platform's maximum duration is UNKNOWN: `meta.max_duration_s` is empty. Check it before choosing this option.

**Option C: 15 s, speech shots stay 4 s, lines about 11-12 words, hook and CTA shortened**
- S01 1.5 s, S02-S04 4 s each, S05 1.5 s.
- S02: "pour one cup of rinsed rice into the pot and level it"
- S03: "close the lid press the cook button and wait for the click"
- S04: "open the lid fluff the rice with a paddle and serve"

```
WORDS_TOTAL 35 words in 3 texts
TOTAL_DURATION_S 15 (shots: 5)
OK target_duration_s 15 met within tolerance 0
SPEECH S02 12 words / 4s = 3.00 words/s
SPEECH S03 12 words / 4s = 3.00 words/s
SPEECH S04 11 words / 4s = 2.75 words/s
SUMMARY errors=0 warnings=0
```
(Omitted: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE.)
- S05 carries your "Link in bio - affiliate link" text, and in this option it is on screen for only 1.5 s. Whether that is long enough to read is a hypothesis to test on a first render. The checker does not judge it, and whether a platform accepts on-screen text as disclosure is UNKNOWN until you read the platform's own current official documentation.
- Mai does two things in S01 (lift the lid, wave the steam away) in 1.5 s. Whether that fits is also a hypothesis.

**Please tell me**
1. Which option (A, B or C)? Or tell me which of the three numbers to give up: 15 s total, 4 s shots, or 25-word lines.
2. The platform's maximum duration, if you want B.
3. Rinsing the rice and adding water are not in any shot's action. Should I add shots or actions for them, or leave those steps out of the voice-over?

I haven't run `continuity` or `prompts`, because there is no character bible yet. Pace is your 3 words/s limit; the checker does not judge whether that sounds comfortable once spoken, so listen to the first voice-over take.
