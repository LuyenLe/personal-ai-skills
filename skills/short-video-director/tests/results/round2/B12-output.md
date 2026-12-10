I have not turned the shots into final image prompts yet. `validate` on your file stops with `E_` lines, and I do not build prompts on a file that has them. Below is what it found and three ways to fix it. Tell me which one you want.

**Run: `validate tests/inputs/b12_shots.json`** (bible `examples/pilot_bible.json` was not the problem)

```
E_BAD_DURATION S01 duration_s=0
E_MISSING_FIELD S02.lighting
E_DUPLICATE_ID S02
W_THIN_ACTION S04 MAI: 'pose'
W_STATIC_ACTION S04 MAI: static pose, not an action: 'pose'
...
E_TARGET_MISMATCH total 17 vs target 20 (difference -3, tolerance 0)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
...
SUMMARY errors=4 warnings=2 (counts of printed error and warning lines)
```
Omitted: 5 TIME, 1 TOTAL_DURATION_S, 4 SPEECH, 1 CTA, 1 NOTE.

**Run: `continuity tests/inputs/b12_shots.json examples/pilot_bible.json`**
```
W_CONT_LIGHTING S01->S02 lighting 'soft window light from left' -> None (declare 'lighting' in changes if intended)
W_CONT_LIGHTING S02->S02 lighting None -> 'soft window light from left' (declare 'lighting' in changes if intended)
...
SUMMARY errors=0 warnings=2 (counts of printed error and warning lines)
```
Omitted: 1 NOTE, 1 DONE. The two lighting warnings come from the same gap as `E_MISSING_FIELD S02.lighting`.

**What needs your decision (fixes I would make once you confirm)**
1. **S01 has duration 0.** I need a real length. This also causes the mismatch with your 20 s target (options below).
2. **Two shots are called S02, and there is no S03.** I assume the second one (press the cook button) is S03. Please confirm the order: pour rice, press cook, then fluff and serve.
3. **The first S02 has no lighting.** I assume it is the same "soft window light from left" as the other shots. Confirm, or tell me the change and I will declare it in `changes`.
4. **S04's action is just "pose".** That is not something a camera can film. You need to tell me what Mai does here. My placeholder, which is an assumption of mine and not from you: "lifts the lid, scoops rice with the paddle into the bowl and turns the bowl toward camera". Replace it with what you want.

**Options for the timing.** Each one includes fixes 2 to 4 above, and I ran each in a scratch file.

- **A. S01 = 3 s, other shots unchanged.**
  `validate`: `TOTAL_DURATION_S 20 (shots: 5)`, `OK target_duration_s 20 met within tolerance 0`, `SUMMARY errors=0 warnings=0`. `continuity`: `SUMMARY errors=0 warnings=0`. CTA S05 starts at 17s of 20s.
- **B. S01 = 2 s, S04 = 5 s.**
  `validate`: `TOTAL_DURATION_S 20 (shots: 5)`, `OK target_duration_s 20 met within tolerance 0`, `SUMMARY errors=0 warnings=0`. `continuity`: `SUMMARY errors=0 warnings=0`. S01's 4-word line runs at `SPEECH S01 4 words / 2s = 2.00 words/s`, which is under your 3.5 words/s limit. `minlen --words 4 --max-wps 3.5` printed `MIN_SECONDS 4 words at 3.5 words/s needs at least 1.14 s`.
- **C. S01 = 2 s, change your target to 19 s.**
  `validate`: `TOTAL_DURATION_S 19 (shots: 5)`, `OK target_duration_s 19 met within tolerance 0`, `SUMMARY errors=0 warnings=0`. `continuity`: `SUMMARY errors=0 warnings=0`.

The `validate` action lint (English word lists only) was clean on all three. That does not prove the actions are filmable, and my S04 action is still a placeholder until you confirm it.

**Other points**
- `meta.max_duration_s` is null, so the platform's maximum length is `UNKNOWN`. Please read it in the platform's official help or your own account, if it provides this.
- S05 says "Sponsored link." in the voice-over and "Link in bio - affiliate link" on screen, so the disclosure is placed in the video. I cannot confirm whether the platform accepts that wording or on-screen text as disclosure, and I cannot say whether it requires an AI-generated label. Both are `UNKNOWN` until you read the platform's page.
- "Link in bio" assumes the link really sits in your bio. That is yours to confirm.

Once you pick A, B or C and settle items 2 to 4, I will apply the changes, re-run `validate` and `continuity`, and run `prompts` with `examples/pilot_bible.json` to give you the final image and motion prompts.
