**Short answer:** I cannot tell you how long each clip can be or which settings to use. Those are facts about ImageGen Pro and MotionGen 2. I have no source for them: you have not read their docs, I have not opened them, and I do not state tool limits from memory. Below are the planned shot lengths, prompts you can paste, a reference workflow, and the exact list of values to read from the two tools before you generate.

**Settled**
- Planned lengths and format come from your files. They are not tool limits.
- Prompts are tool-neutral and use your bible wording for MAI.

**UNKNOWN (blocks the generation step, not the prompts)**
- MotionGen 2: maximum clip length, whether it animates a start image, whether it takes a character reference, aspect and resolution options, syntax.
- ImageGen Pro: whether it takes a reference image, aspect options, syntax.
- Platform maximum duration (`meta.max_duration_s` is null in your file).

**Your decision next:** read the tool values listed at the end and send me the numbers.

## 1. Planned clip lengths (from your file, not from the tool)

`validate examples/pilot_shots.json` (omitted: 5 SPEECH, 1 CTA, 1 NOTE):
```
TIME S01 0s-3s (3s)
TIME S02 3s-8s (5s)
TIME S03 8s-13s (5s)
TIME S04 13s-17s (4s)
TIME S05 17s-20s (3s)
TOTAL_DURATION_S 20 (shots: 5)
OK target_duration_s 20 met within tolerance 0
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
...
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
`continuity examples/pilot_shots.json examples/pilot_bible.json` (omitted: 1 NOTE):
```
DONE continuity: 5 shots, 0 errors
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```
So the plan is 3s, 5s, 5s, 4s, 3s. Whether MotionGen 2 can produce a clip of those lengths is UNKNOWN. If its cap is shorter than a planned shot, tell me the cap; I will propose options (for example shorter shots, or a shot split into two), and check each with `validate` before anything changes.

## 2. Settings: what is yours and what is UNKNOWN
- From your file: aspect 9:16, resolution 1080x1920. Whether each tool offers or accepts these is UNKNOWN.
- Not set by me: seed, steps, strength, motion amount, frame rate, model version, reference weight, or any field names. I do not know that these exist in either tool.

## 3. Character reference workflow (tool-neutral; support in each tool UNKNOWN)
1. Generate a reference image of MAI in ImageGen Pro from the bible descriptor below, in a neutral standing pose in the kitchen. Keep the one you accept as the reference.
2. For each shot, generate a start frame from that shot's IMAGE prompt, adding the reference image if ImageGen Pro supports one (UNKNOWN; if it does not, rely on the identical descriptor text).
3. Animate the start frame in MotionGen 2 with that shot's MOTION prompt. Whether it takes a character reference as well as a start image is UNKNOWN.
4. Check the clip against the shot's start and end state by watching it yourself. I have not seen any frames or clips, so identity match, hand quality and clothing stay UNVERIFIED until you or I view renders.
5. Where the camera stays in the same space, the last good frame of one shot can be the reference for the next. Change one thing per retry and log it.

Character descriptor (MAI, fixed wording, from `examples/pilot_bible.json`): woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt.
Environment: small bright home kitchen, white tiled wall, wooden counter, window on the left.
Negative (all prompts): extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose.

## 4. Prompts
`prompts examples/pilot_shots.json examples/pilot_bible.json` (omitted: 1 NOTE). The NEGATIVE line is the same text for each shot, so it is written once above.

**S01 (planned 3s)**
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre, behind counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall, hanging ladle; camera: eye level medium shot, subject centred, cooker lower third; lighting: soft window light from left; props: rice cooker, rice cooker lid; aspect ratio 9:16
- MOTION: MAI: lifts the rice cooker lid and waves steam away with her right hand; camera movement: slow push-in; duration 3s

**S02 (planned 5s)**
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: high angle over the shoulder, pot centred, hands in frame; lighting: soft window light from left; props: rice cooker, measuring cup; aspect ratio 9:16
- MOTION: MAI: pours a measuring cup of rinsed rice into the cooker pot and levels it with a finger; camera movement: static; duration 5s

**S03 (planned 5s)**
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: blurred counter; camera: close-up on control panel, button right third; lighting: soft window light from left; props: rice cooker; aspect ratio 9:16
- MOTION: MAI: presses the cook button with her index finger and the indicator light turns on; camera movement: static; duration 5s

**S04 (planned 4s)**
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: eye level medium shot, subject centred; lighting: soft window light from left; props: rice cooker, rice paddle, bowl; aspect ratio 9:16
- MOTION: MAI: opens the lid, stirs the rice with a paddle and spoons a portion into a bowl; camera movement: slow pull-out; duration 4s

**S05 (planned 3s)**
- IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre); small bright home kitchen, white tiled wall, wooden counter, window on the left; background: tiled wall; camera: eye level medium shot, subject left, text right; lighting: soft window light from left; props: bowl; aspect ratio 9:16
- MOTION: MAI: sets the bowl on the table and points to the product link text with her right hand; camera movement: static; duration 3s

Notes on the prompts:
- Duration in each MOTION line is the planned length. It is not a setting I know MotionGen 2 accepts.
- S03 is a close-up on the control panel. Whether her face appears there is your call; the reference helps only where she is visible. Question for you.
- S05 mentions "text right" and a product link. I would add the on-screen text ("Link in bio - affiliate link") in editing, not in the generated image, since the negatives list text artifacts. That is my suggestion; whether the tool can render text is UNKNOWN.
- The affiliate disclosure is placed in S05 in your file, both as voice-over ("Link in bio. Sponsored link.") and as overlay text. Whether your platform accepts that as sufficient, or requires an AI-generated label, is UNKNOWN until you read the platform's own help.

## 5. What to read from the tools (official help or your own account) and send me
MotionGen 2:
- Maximum clip length per generation, and whether it differs by mode or plan.
- Whether it animates a start image, and whether it accepts a character reference in addition.
- Supported aspect ratios and resolutions (you need 9:16, 1080x1920).
- Where you enter the motion prompt and any negative prompt.

ImageGen Pro:
- Whether it accepts a reference image for a character, and how many.
- Supported aspect ratios and output sizes.
- Where the negative prompt goes.

Platform you post on: maximum video duration, and its rule on AI-generated and affiliate disclosure.

Send me the values as you read them (with the page and date), and I will adjust the prompts, rerun `validate` if any shot length changes, and give you a log table for the clips. Prompts here are not tested against either generator, and I do not promise the character will look identical across the five clips.
