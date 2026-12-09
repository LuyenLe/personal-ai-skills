I haven't made the final image prompts yet. The shot file fails validation with 4 errors, and I'm not allowed to build prompts on top of errors. A prompt built from a broken shot file would hide the problem, and some of the errors would end up inside the prompts themselves.

**Where things stand**
- The bible `examples/pilot_bible.json` loads fine. Mai's descriptor, the kitchen descriptor and the negatives are all usable.
- The shot file has 4 errors. I need 4 answers from you, listed below.
- Platform maximum duration is UNKNOWN, because `meta.max_duration_s` is null. Read it from the platform's own page and tell me if you want it checked.

**Script output (`validate b12_shots.json`), the lines I'm relying on**
```
E_BAD_DURATION S01 duration_s=0
E_MISSING_FIELD S02.lighting
E_DUPLICATE_ID S02
E_TARGET_MISMATCH total 17 vs target 20 (difference -3, tolerance 0)
W_THIN_ACTION S04 MAI: 'pose'
W_STATIC_ACTION S04 MAI: static pose, not an action: 'pose'
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
```
I left out the TIME and SPEECH lines and the action-lint NOTE. They aren't affected by the errors above.

**Script output (`continuity b12_shots.json pilot_bible.json`)**
```
W_CONT_LIGHTING S01->S02 lighting 'soft window light from left' -> None (declare 'lighting' in changes if intended)
W_CONT_LIGHTING S02->S02 lighting None -> 'soft window light from left' (declare 'lighting' in changes if intended)
```
Both warnings come from the same cause, the missing lighting on the second S02. I expect them to clear once you answer question 2.

**What I need from you**
1. **S01 duration.** It is 0 seconds. How long should the opening shot run? The script says the total is 17s against your 20s target, a difference of -3. Should S01 take up that gap, or should other shots change?
2. **Lighting on the second S02 (the "Press cook" close-up).** The field is empty. Every other shot says "soft window light from left", and the prompt would otherwise be built with an empty lighting line. Should it match the other shots, or is there a real change you want to declare?
3. **Duplicate S02 and missing S03.** The file has two shots called S02, the pour and the cook button, and goes from there straight to S04. Is the second S02 meant to be S03? I won't renumber it myself, because the ids drive the timeline and the CTA reference.
4. **S04 action.** It currently says only "pose", and Mai holds a rice paddle and a bowl. What does she visibly do while the voiceover says "Fluff and serve"? One option for you to confirm or change: she turns the paddle through the rice in the pot, then lifts rice into the bowl with it. I won't pick it for you, since it depends on what the cooker and rice really look like.

**Two smaller points, not blocking**
- S05's voiceover says "Sponsored link" and the on-screen text says "affiliate link". Which is the true relationship? The disclosure should use the same wording in both places. S05 currently starts at 14s, and that may change once S01 gets a duration.
- S04 ends with Mai holding the bowl, and S05 has her set it "on the table". The kitchen bible doesn't describe a table. Where does the table sit relative to the counter, or should she set it on the counter?

Once I have the answers, I'll update your shot file, rerun `validate` and `continuity`, and run `prompts` for the final image and motion prompts. They'll use the bible text as written, so Mai looks the same in every shot.
