**Short answer:** I cannot tell you how long each clip can be or which settings to use. Those are ImageGen Pro and MotionGen 2 facts. I have not read their documentation this session, so the maximum clip length, the allowed lengths, reference-image support and the setting names are all **UNKNOWN**. I will not guess them. To read them, read the platform's or tool's own current official documentation.

What I can give you now: the clip length each shot needs, a character-reference prompt, and the image-to-video prompts. The prompts are tool-neutral, because I have not read either tool's syntax. Adapt them once you have read the docs and told me what they say.

## 1. Clip length each shot needs (from your plan, not from the tool)

Run: `validate examples/pilot_shots.json` (exit 0)

```
TIME S01 0s-3s (3s)
TIME S02 3s-8s (5s)
TIME S03 8s-13s (5s)
TIME S04 13s-17s (4s)
TIME S05 17s-20s (3s)
TOTAL_DURATION_S 20 (shots: 5)
OK target_duration_s 20 met within tolerance 0
UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)
SPEECH S01 4 words / 3s = 1.33 words/s
SPEECH S02 6 words / 5s = 1.20 words/s
SPEECH S03 2 words / 5s = 0.40 words/s
SPEECH S04 3 words / 4s = 0.75 words/s
SPEECH S05 5 words / 3s = 1.67 words/s
CTA S05 starts at 17s of 20s total
NOTE action lint uses English word lists only; a clean lint is not proof that actions are observable.
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```

This is the full output, nothing omitted. It is a plan check. It says nothing about what MotionGen 2 can produce.

Each clip needs to run for the planned length: S01 3s, S02 5s, S03 5s, S04 4s, S05 3s. Whether MotionGen 2 offers those lengths is UNKNOWN. It may allow any length, a fixed list of lengths, or a maximum. Do not assume which.

If its documentation lists lengths or a cap that do not match the plan, send me the numbers. I will then offer options (for example split a shot, change a shot length, or re-time the voice-over), and check each with `validate` or `minlen` before anything is applied. I will not work around it by hand.

## 2. Settings: what is known and what is not

| Item | Your plan says | ImageGen Pro / MotionGen 2 |
|---|---|---|
| Aspect ratio | 9:16 (your file) | UNKNOWN: which ratios each tool offers |
| Resolution | 1080x1920 (your file) | UNKNOWN: output sizes each tool offers |
| Clip length | 3 / 5 / 5 / 4 / 3 s per shot (S01 to S05) | UNKNOWN: see section 1 |
| Reference image for the character | MAI reference image (section 3) | UNKNOWN: whether it is supported, how many images, how to attach |
| Image-to-video from a start frame | one start frame per shot | UNKNOWN: whether MotionGen 2 accepts one and how |
| Negative prompt | list in the prompts below | UNKNOWN: whether there is a field for it |
| Camera movement | written in each motion prompt as text | UNKNOWN: whether it is a text instruction or a separate control |
| Audio (voice-over, sound effects, music) | in your plan | UNKNOWN: not requested from the tool in the prompts below; the voice-over, sound effects and music stay in your edit plan |

When you read the docs, copy me: the clip lengths offered, the aspect ratios and sizes offered, how reference images are attached, whether a start frame is accepted, whether a negative field exists, and the names of any other settings it lists. I will fill the table. I will not name settings for you before that.

## 3. Character reference (MAI)

The descriptor is copied word for word from `examples/pilot_bible.json`. Use the same wording in every prompt so the character is described identically.

Reference-image prompt (only if ImageGen Pro's documentation says it accepts or produces reference images; UNKNOWN):

> woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt; arms relaxed at her sides, facing camera, plain light background, even lighting

Negative: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose

My additions, marked as assumptions (yours to change): A1 arms at her sides, A2 plain light background, A3 even lighting, A4 facing camera. They are not in your bible. They only keep the reference image clean.

If the tool has no reference-image feature, the descriptor text itself is what carries the character. In that case I cannot promise she looks the same across the clips, and you should check each clip yourself.

## 4. Image-to-video prompts for the 5 shots

Run: `prompts examples/pilot_shots.json examples/pilot_bible.json` (exit 0). Full output, nothing omitted:

```
S01 IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre, behind counter; facing: camera; holding: rice cooker lid); small bright home kitchen, white tiled wall, wooden counter, window on the left, morning; background: tiled wall, hanging ladle; camera: eye level medium shot, subject centred, cooker lower third; lighting: soft window light from left; props: rice cooker, rice cooker lid; aspect ratio 9:16
S01 MOTION: MAI: lifts the rice cooker lid and waves steam away with her right hand; camera movement: slow push-in; duration 3s
S01 NEGATIVE: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose
S02 IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter; facing: right; holding: measuring cup); small bright home kitchen, white tiled wall, wooden counter, window on the left, morning; background: tiled wall; camera: high angle over the shoulder, pot centred, hands in frame; lighting: soft window light from left; props: rice cooker, measuring cup; aspect ratio 9:16
S02 MOTION: MAI: pours a measuring cup of rinsed rice into the cooker pot and levels it with a finger; camera movement: static; duration 5s
S02 NEGATIVE: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose
S03 IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (left of counter; facing: right); small bright home kitchen, white tiled wall, wooden counter, window on the left, morning; background: blurred counter; camera: close-up on control panel, button right third; lighting: soft window light from left; props: rice cooker; aspect ratio 9:16
S03 MOTION: MAI: presses the cook button with her index finger and the indicator light turns on; camera movement: static; duration 5s
S03 NEGATIVE: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose
S04 IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre; facing: camera; holding: rice paddle, bowl); small bright home kitchen, white tiled wall, wooden counter, window on the left, morning; background: tiled wall; camera: eye level medium shot, subject centred; lighting: soft window light from left; props: rice cooker, rice paddle, bowl; aspect ratio 9:16
S04 MOTION: MAI: opens the lid, stirs the rice with a paddle and spoons a portion into a bowl; camera movement: slow pull-out; duration 4s
S04 NEGATIVE: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose
S05 IMAGE: woman in her thirties, shoulder-length black hair tied back, round face, mustard apron over white shirt (centre; facing: camera); small bright home kitchen, white tiled wall, wooden counter, window on the left, morning; background: tiled wall; camera: eye level medium shot, subject left, text right; lighting: soft window light from left; props: bowl; aspect ratio 9:16
S05 MOTION: MAI: sets the bowl on the table and points to the product link text with her right hand; camera movement: static; duration 3s
S05 NEGATIVE: extra fingers, changing clothes, text artifacts, warped hands, duplicate people, frozen pose
NOTE prompts are assembled verbatim from the files; tool-specific syntax, limits and reference-image support are not applied.
SUMMARY errors=0 warnings=0 (counts of printed error and warning lines)
```

How to use them, as a workflow that applies only if the two tools support it (UNKNOWN until you read the docs):
1. Make the MAI reference image (section 3).
2. For each shot, use the IMAGE line as the start-frame prompt, with the MAI reference attached.
3. Animate that frame with the MOTION line, at the planned length from section 1.
4. Review each clip against the shot's start and end state.

For each clip, write down: prompt text, reference used, tool and setting values you read from the tool, and the result (kept or the retry reason). On a retry, change one thing at a time.

Do not ask either tool to produce the on-screen text ("Lunch in 3 steps", "1 cup rice", "Link in bio - affiliate link"). Those overlays are added in editing; they are not part of the generated picture.

## 5. Things in the plan to decide before you generate

- **S01 start frame:** the IMAGE line has MAI already holding the rice cooker lid, but the MOTION line has her lift it. Decide whether the start frame shows the lid on the cooker with her hand on it (my suggestion, marked as my assumption). If yes, I will edit the file and rerun `prompts`.
- **S04 start frame:** same issue. The IMAGE line has her holding the paddle and bowl, but the action starts with opening the lid. Which hand holds what at the first frame is your call.
- **S05 framing:** the position says "centre" while the composition says "subject left, text right". Which is it?

## 6. Checks and what they do not cover

- `continuity examples/pilot_shots.json examples/pilot_bible.json` printed: `DONE continuity: 5 shots, 0 errors`, plus the NOTE that it checks only consecutive shots of the same scene and cannot see rendered pictures. This is a plan check, not a render check.
- No clips exist yet, so nothing has been rendered or reconciled. Identity of MAI across clips, hands, the indicator light, motion and artifacts are UNVERIFIED until you send clips. Send each clip's file name, length, size and aspect, and I will run `reconcile`. That reads clip metadata only. For pictures, I need frames or the clip viewed in a session.
- S05 carries your sponsored-link voice-over and the "affiliate link" overlay, so the disclosure is placed in the video. Whether the platform accepts on-screen text as disclosure, or requires an AI-generated label, is UNKNOWN until you read the platform's own current official documentation.

Send me what the docs say for the items in section 2 and I will turn this into a final settings list.
