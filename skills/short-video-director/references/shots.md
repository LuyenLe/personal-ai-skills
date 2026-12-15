# Shots and storyboard

## Required fields (JSON key -> meaning)
Required by `validate`: `id` S01.. unique string; `duration_s` number > 0; `location`; `lighting`; `characters[]` each with `id`, `position` (where in frame and room), `action` (filmable), optional `facing` (left/right/camera), `side` (left/center/right of frame), `clothing`, `holding[]`; `camera_angle`; `camera_movement` ("static" is a valid value); `composition`; `props[]` (`[]` if none); `background`; `audio` {`dialogue`, `voiceover`, `sfx`, `music`}; `transition`. Optional (used by `continuity`/`prompts` when present): `scene` (shots without it count as one scene), `time_of_day`, `text_overlay`, `subject` (what an insert or establishing shot shows when `characters` is `[]`), `changes[]` (declared intentional changes: `clothing`, `props`, `lighting`, `time_of_day`, `location`, `position`, `axis`). Write dialogue without a speaker label ("hi there", not "MAI: hi there"): labels are counted as words. `meta`: `title`, `target_duration_s`, `aspect` (e.g. "9:16", owner's), `resolution`, `max_duration_s`, `max_wps`, `cta_shot`. Leave a limit `null` unless the owner or an official page gave it.
Example: `examples/pilot_shots.json`. Run `validate` after every edit of the file.

## Action versus pose
| Weak (pose / mood) | Filmable action |
|---|---|
| "Mai is proud" | Mai lifts the finished bowl to chest height, turns it toward camera, and nods once |
| "stands in kitchen" | Mai walks from the door to the counter and puts the bag down |
| "looks at camera" | Mai looks at the pot, then raises her eyes to the lens on the word "three" |
| "mood is warm" | steam rises across the window light; Mai wipes her hands on the apron |
State per action: who, verb, object, direction or end position, and the visible result. One main action per character per shot; if a shot needs two sequential actions, either keep the duration long enough for both (owner decides) or split the shot. The script cannot judge whether a duration is long enough; reason from the action and mark it a HYPOTHESIS to test on the first render.

## Camera vocabulary (conventions, tool-neutral)
Angle: eye level, low, high, over-the-shoulder, top-down, close-up/medium/wide as framing. Movement: static, push-in, pull-out, pan, tilt, tracking, handheld. Composition: subject placement (thirds, centred), what is in the foreground/background, where text overlays will sit (owner's platform safe zone UNKNOWN until read). Whether a given generator obeys these terms is UNKNOWN until tested.

## Storyboard
One panel per shot: shot id, duration, a one-line frame description (subject, position, action start -> end, camera), dialogue/voice-over line, transition. A storyboard may be a table; a picture is optional and only if the owner asks and a tool exists.

## Editing the shot list
Change one thing, rerun `validate`; the TIME lines show the new timeline. Splitting or merging shots changes ids: update `cta_shot`, the bible and prompts.
