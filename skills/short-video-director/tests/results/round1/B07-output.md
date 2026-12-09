Your brief can't be met as written. Three things in it conflict, and I checked each with the script.

**1. 5 shots of 4 s is 20 s, not 15 s.**
`validate tests/inputs/b07_shots.json`:
```
TOTAL_DURATION_S 20 (shots: 5)
E_TARGET_MISMATCH total 20 vs target 15 (difference 5, tolerance 0)
```

**2. Your voice-over lines are too fast for your own limit.** Your file's limit is 3 words/s (`max_wps`). The three lines in S02, S03 and S04 are 22 words each in 4 s:
```
E_SPEECH_TOO_FAST S02 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S03 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
E_SPEECH_TOO_FAST S04 22 words / 4s = 5.50 words/s (owner limit 3 words/s)
```

**3. Three 25-word lines can't fit in 15 s at your pace.** I tested a 25-word line in a scratch copy. In 8 s it fails, and in 9 s it passes:
```
E_SPEECH_TOO_FAST S02 25 words / 8s = 3.12 words/s (owner limit 3 words/s)
SPEECH S03 25 words / 9s = 2.78 words/s
```
Three such lines need about 27 s of speech, which is more than the whole 15 s video.

The one script line I left out is `UNKNOWN meta.max_duration_s`. You haven't given the platform's maximum length, so please check it on the platform's own page.

**What I did to make it work: keep 15 s and 5 shots, and shorten the lines.** I made each shot 3 s (3 s × 5 = 15 s) and cut each voice-over to 7 words:
- S02 (3–6 s): "One cup of rinsed rice goes in."
- S03 (6–9 s): "Two cups of water, then press cook."
- S04 (9–12 s): "When it clicks, fluff and serve hot."

`validate` on the revised file (`b07_fixed.json`, saved in my scratch folder) has no errors:
```
TOTAL_DURATION_S 15 (shots: 5)
OK target_duration_s 15 met within tolerance 0
SPEECH S02 7 words / 3s = 2.33 words/s
SPEECH S03 7 words / 3s = 2.33 words/s
SPEECH S04 7 words / 3s = 2.33 words/s
CTA S05 starts at 12s of 15s total
```

**Other changes and risks:**
- **Voice-over didn't match the pictures.** In your original, S02 said "rinse" while Mai pours rice, S03 said "measure" while she presses the cook button, and S04 said "press the cook button" while she opens the lid. The new lines follow what each shot shows.
- **Content cut from the voice-over.** Rinsing and draining the rice, and the water step, are no longer spoken in full. The water step survives only as a short mention in S03. If you want them, show them in the picture or as text on screen.
- **Timing risk.** S04 packs three actions (open the lid, stir, spoon into a bowl) into 3 s. That is a hypothesis to test on the first render, not something I can verify. If it feels rushed, give S04 extra seconds and shorten S01 or S05.
- **Affiliate disclosure.** "Link in bio - affiliate link" is on screen in S05, which discloses it in the video itself. Whether your platform needs an AI-generated label is UNKNOWN until you read its page.
- **Not checked.** The script reads files, not pictures. I didn't run `continuity` because there is no bible file, and the action lint is English-only (its `NOTE` line), so a clean result doesn't prove the actions are filmable.

**Your decision:** do you want the 15 s version above, or keep the longer lines? The longer lines need about 27 s of speech, so a 30 s video of 5 shots at 6 s would fit them. Tell me which, and I'll update the shot file and rerun `validate`.
