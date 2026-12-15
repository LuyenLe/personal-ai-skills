# Character and scene continuity

## Bibles
**Character bible** per character: `id`, `descriptor` (one fixed sentence: age range, build, hair, face shape, clothing - reuse it word for word in every image prompt), `clothing` (exact), `default_props`, voice notes if audio, "must not change" list. **Environment bible** per location: `name` (exactly as used in `shots.location`), `descriptor` (layout, key objects, window/light direction, colours), time of day. **Negative constraints**: text of what to avoid (changing clothes, extra fingers, duplicate people, text artifacts). Example: `examples/pilot_bible.json`.

## What is tracked (spec list -> where)
| Item | Tracked by |
|---|---|
| Clothing, props held | shot fields + `continuity` (E_CONT_CLOTHING, W_CONT_PROPS, W_PROP_ORIGIN, W_BIBLE_CLOTHING) |
| Position, orientation, spatial relationships | `side`, `facing`, `position` + `continuity` (W_CONT_POSITION, W_CONT_AXIS) |
| Environment, lighting, time of day | `location`, `lighting`, `time_of_day` + `continuity` (W_CONT_LOCATION, W_CONT_LIGHTING, W_CONT_TIME) |
| Appearance, proportions, facial features | bible descriptor repeated verbatim in prompts (`prompts`); NOT automatically checked: needs viewing the renders (UNVERIFIED until viewed) |
| Action progression | written as start state -> end state per shot; next shot starts from the previous end state; reviewed by reading, not by script |

## Rules
- A change is intentional only if listed in the shot's `changes`. Otherwise treat the warning as a defect in the plan.
- Screen direction: if a character faces right in one shot of a scene and left in the next, the viewer reads a turn-around. Keep direction, or declare `axis` and show the character crossing.
- A held object must come from somewhere: in `props`, the bible, or the previous shot. Show pick-up and put-down as actions.
- Across scenes, the script does not compare shots; check clothing against the bible (W_BIBLE_CLOTHING).
- After `continuity`, list every remaining W_ line with one of: fixed (edit), declared (owner confirmed), accepted (reason). Never delete a warning to look clean.

## Reference-image consistency (method)
Generate or supply one reference image per character and per environment first; check it against the bible by viewing it; reuse the same reference and the same descriptor in every shot. Whether a tool accepts reference images or keeps a face stable across shots is UNKNOWN until read from its official documentation and tested; check each shot's result against the reference by viewing it. A declared per-shot change (`clothing`, `facing`, `holding`, `time_of_day`) is appended to the IMAGE prompt by `prompts`; the bible descriptor stays verbatim and the declared change is added after it, never edited into it.
