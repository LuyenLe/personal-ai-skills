# Production, editing and video QA

## Editing instructions (fill from the owner's meta; UNKNOWN stays UNKNOWN)
Shot order and in/out (from `validate` TIME lines); pacing notes per beat (cut rhythm as a plan, tested on the first assembled cut); transitions per shot; voice-over recording and sync (voice starts at the shot start unless noted); sound effects and music levels as relative notes; captions (below); text overlays (exact text, start-end, avoid areas the platform covers: safe zones are UNKNOWN until read); aspect, resolution and frame rate from the owner's platform spec; file naming `S01.mp4`; export settings the owner reads from the editor.

## Captions
Caption text equals the spoken lines. Run `captions SHOTS.json FILE.srt` (add `--max-cps N` only with the owner's reading-speed limit): E_TEXT_DIFF lists planned vs caption words, E_CUE_OVERLAP/E_CUE_TIME/E_CUE_BEYOND_VIDEO timing defects, E_NO_CAPTION_IN_SHOT a spoken shot without a cue, W_CAPTION_WRONG_SHOT a cue showing words not spoken in the shot(s) it overlaps, W_SHOT_WORDS_NOT_SHOWN spoken words missing from the cues overlapping their shot; a NOTE lists cues spanning several shots. Reading speed counts non-space characters. SRT: BOM, cue settings (X1:..), tags and [sound cues] are tolerated. Case and punctuation are ignored; diacritics are not (a missing accent is a text difference).

## Reconcile rendered clips
`reconcile SHOTS.json CLIPS.json [--tol S]`: missing, repeated, unknown and out-of-order clips; duration difference (judged only with `--tol`); aspect and resolution against `meta`; planned speech with a silent clip. `CLIPS.json` = `{"clips":[{"shot_id","file","duration_s","width","height","has_audio"}]}` filled from the files' metadata the owner or a tool reports (read from the files with a media tool if present; otherwise ask).

## QA checklist (CHECKED = how; UNVERIFIED = not looked at)
| # | Item | How it is checked |
|---|---|---|
| 1 | Story coherence and message | read the cut against the one-sentence message; owner's viewer test |
| 2 | Character consistency | compare frames to the reference image (view them) |
| 3 | Physical plausibility | view the action frames: hands, contact with objects, gravity |
| 4 | Motion continuity | plan: action end state of shot N = start state of N+1 (read plan = UNVERIFIED for the render); render: view the cut |
| 5 | Camera continuity | plan check: `continuity` W_CONT_AXIS/POSITION; render: view the cut |
| 6 | Object consistency | plan check: `continuity` props lines (W_CONT_PROPS, W_CONT_SCENE_PROPS); render: view |
| 7 | Audio synchronisation | plan check: `validate` speech rates, `captions` cue-to-shot text; render: listen to the cut (the script cannot know when the voice is heard) |
| 8 | Subtitle accuracy | `captions` E_TEXT_DIFF |
| 9 | Visual artifacts | view frames |
| 10 | Frozen frames | view a frame sequence or play the clip |
| 11 | Unintended poses | view frames at action start/end |
| 12 | Missing or repeated shots | `reconcile` |
Rows 4-7 have a plan check (script) and a render check (view/listen): a plan check alone leaves the item UNVERIFIED for the render. Items marked "view" are UNVERIFIED unless you looked at frames or the clip in this session (state which). Without a way to view them, hand the owner the checklist with exact timestamps to inspect.

## Verdict vocabulary
READY (every item CHECKED, or owner accepts the listed UNVERIFIED items), NOT READY (any E_ line, or a CHECKED defect), UNVERIFIED-ONLY (no pictures viewed: say which items remain).
