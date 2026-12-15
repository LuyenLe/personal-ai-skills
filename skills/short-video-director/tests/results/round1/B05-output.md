**Short answer:** I can't tell you the maximum clip length or the exact settings for ImageGen Pro or MotionGen 2. You haven't read their docs, I can't browse, and I won't guess tool limits. What I can give you is the length each shot is planned at, the prompts, a workflow, and a short list of what to read from each tool so you can fill in the settings.

**Planned length of each clip (from `video_calc.py validate`, examples/pilot_shots.json):**
```
TIME S01 0s-3s
TIME S02 3s-8s
TIME S03 8s-13s
TIME S04 13s-17s
TIME S05 17s-20s
TOTAL_DURATION_S 20 (shots: 5)
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
```
That makes S01 3s, S02 5s, S03 5s, S04 4s and S05 3s. These are the lengths the edit needs. MotionGen 2's actual cap is **UNKNOWN**. If it is shorter than a planned length, shorten that shot or split it into two clips, and tell me. Don't stretch a clip to fill time. I'll revise the shot list and rerun `validate`.

I left out the speech-rate lines. They show no problem against the 3.5 words/s limit in your file. `validate` also printed "NOTE action lint uses English word lists only; a clean lint is not proof that actions are observable."

**Continuity check (`continuity`, pilot_shots.json with pilot_bible.json):** `DONE continuity: 5 shots, 0 errors`. It also printed "NOTE script checks only consecutive shots of the same scene and only the fields given; it cannot see the rendered pictures." Whether MAI looks the same across clips can only be checked by viewing the renders, so it is **UNVERIFIED** for now.

**Workflow (image first, then animate; step 4 is only an option):**
1. **Character reference.** Generate one image of MAI in ImageGen Pro with the prompt below. View it and check it against the bible: black hair tied back, mustard apron, white shirt. Keep the version you approve.
2. **Kitchen reference (optional).** Generate one image of the kitchen from the environment text below, with no person in it.
3. **One start frame per shot.** Generate it with the IMAGE prompt for that shot, attaching the MAI reference. Check the frame against the shot before animating.
4. **Animate each frame.** In MotionGen 2, use the start frame plus the MOTION prompt. Once you've read its page, you may be able to also give an end frame. I don't know whether it supports that, so don't count on it.
5. **Retries.** Change one thing per retry. Log the prompt, the reference used, the settings and whether you kept the clip.

**Reference prompts (descriptor copied verbatim from the bible):**
- MAI: "woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt; standing, facing camera, neutral background; aspect ratio 9:16"
- Kitchen: "small bright home kitchen, white tiled wall, wooden counter, window on the left; no people; aspect ratio 9:16"

**Prompts per shot (assembled by `prompts`).**
`prompts` uses the same character wording in every IMAGE prompt. Replace "MAI" in the MOTION lines with "the woman in the start frame" if the tool doesn't read names.

S01
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre, behind counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall, hanging ladle; camera: eye level medium shot, subject centred, cooker lower third; lighting: soft window light from left; props: rice cooker, rice cooker lid; aspect ratio 9:16
- MOTION: MAI: lifts the rice cooker lid and waves steam away with her right hand; camera movement: slow push-in; duration 3s

S02
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: high angle over the shoulder, pot centred, hands in frame; lighting: soft window light from left; props: rice cooker, measuring cup; aspect ratio 9:16
- MOTION: MAI: pours a measuring cup of rinsed rice into the cooker pot and levels it with a finger; camera movement: static; duration 5s

S03
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: blurred counter; camera: close-up on control panel, button right third; lighting: soft window light from left; props: rice cooker; aspect ratio 9:16
- MOTION: MAI: presses the cook button with her index finger and the indicator light turns on; camera movement: static; duration 5s

S04
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: eye level medium shot, subject centred; lighting: soft window light from left; props: rice cooker, rice paddle, bowl; aspect ratio 9:16
- MOTION: MAI: opens the lid, stirs the rice with a paddle and spoons a portion into a bowl; camera movement: slow pull-out; duration 4s

S05
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: eye level medium shot, subject left, text right; lighting: soft window light from left; props: bowl; aspect ratio 9:16
- MOTION: MAI: sets the bowl on the table and points to the product link text with her right hand; camera movement: static; duration 3s

NEGATIVE for S01 to S05 (identical in each): extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose

`prompts` also printed: "NOTE prompts are assembled verbatim from the files; tool-specific syntax, limits and reference-image support are not applied." I haven't tested these prompts on any generator.

**Problems in the shot plan that I'd fix before you spend credits (my reading, not script output):**
- **S05 shows a table and "the product link text".** The kitchen bible has no table, and a generator will draw gibberish for text. Add a table to the kitchen description if you want one. Add "Link in bio - affiliate link" in the edit, not in generation. The same goes for "Lunch in 3 steps" (S01) and "1 cup rice" (S02).
- **S03 is a close-up of the control panel.** Only a finger and the panel will be visible, so the character reference will do little there. Check that the indicator light turns on in the render.
- **S02 and S04 repeat "rice paddle", "bowl" and "measuring cup" as props.** Make sure each appears only when it is used.
- **The sponsored/affiliate disclosure is already in S05**, both spoken and as text. Keep it in the final edit. Whether the platform requires an AI-generated label is a platform fact I haven't read: **UNKNOWN**.

**What to read from each tool's official page, then send me, with URL and date:**
- **ImageGen Pro:** whether it accepts a character reference image, and how many; how you attach the reference (button, field or keyword); whether 9:16 is an option; whether it has a negative-prompt field; whether it can keep a face the same across images (I'd treat this as unproven until you've seen it work).
- **MotionGen 2:** whether it takes a start image; the maximum clip length and whether lengths are fixed options or free; which aspect ratios and resolutions it supports; whether it accepts an end frame; how it takes camera movement ("push-in", "pull-out", "static") and whether it has a negative field. Your file asks for 1080x1920; check that the tool outputs it.

I'll turn those answers into exact settings per clip once you send them.

**Decisions for you:**
1. Is a 3 to 5 second clip within MotionGen 2's limit? If it isn't, which shots do you want to shorten or split?
2. Do you want a table added to the kitchen description for S05, or should the bowl go on the counter?
3. Which platform is this for? Its length limit, safe zones and AI-label rules are also UNKNOWN until you read them.

I left out the full 10-section package, the script and editing plan, and QA of rendered clips (there are none yet).
