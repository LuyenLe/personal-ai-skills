# Capability Coverage Matrix - short-video-director (skill 07)

Written in run 24 (2026-12-09) BEFORE SKILL.md and the references. Disclosure: the helper script `scripts/video_calc.py` and its unit tests were drafted first (to learn which checks are deterministic); the matrix, SKILL.md, references and behavioral tests were written after. Statuses below are as of the end of run 24: `TESTED` only where a unit test or a graded behavioral scenario exists; behavioral scenarios B01-B12 are pre-registered in `behavioral-tests.md` and NOT YET RUN at the time of writing.
Test IDs: `U-*` = unit tests (tests/test_video_calc.py), `B-*` = behavioral scenarios.
Impl: `S` = SKILL.md, `R:<file>` = references/<file>, `X:<cmd>` = scripts/video_calc.py subcommand.

| ID | Required capability (MASTER_SPEC Part 4, Skill 07) | Impl | Test | Status | Evidence |
|---|---|---|---|---|---|
| A1 | Creative brief: objective, audience, core message, concept, narrative structure, hook, conflict, resolution, emotional progression, CTA, duration, platform format | R:brief-script, R:templates | B01, B02 | IMPLEMENTED | none yet |
| A2 | Do not make attractive videos that fail to communicate the idea (message test) | S, R:brief-script | B01, B07 | IMPLEMENTED | none yet |
| B1 | Script: scene breakdown, action-based script, dialogue, voice-over, visuals, timing, transitions, sound design, music, overlays, CTA placement | R:brief-script, X:validate | U-validate, B01 | IMPLEMENTED | U: timeline, target/max duration, speech rate, CTA position (tested); script prose not yet behavior-tested |
| B2 | Every scene has a purpose and observable action | S, X:validate | U-validate, B03 | IMPLEMENTED | U: thin/state-word/static action lint (tested); behavior pending |
| C1 | Shot fields: ID, duration, location, character, position, action, camera angle, movement, composition, lighting, props, background, dialogue/audio, transition | R:shots, X:validate | U-validate, B01 | IMPLEMENTED | U: every required field, duplicate id, bad duration (tested); behavior pending |
| C2 | Show actual action, not a static pose representing it | S, R:shots, X:validate | U-validate, B03 | IMPLEMENTED | U: W_STATIC_ACTION; behavior pending |
| D1 | Track appearance, clothing, proportions, face, position/orientation, props, environment, lighting, time of day, spatial relationships, action progression | R:continuity, X:continuity | U-continuity, B04 | IMPLEMENTED | U: clothing, props, facing/axis, screen side, lighting, time, location, bible match (tested). Proportions/face/action progression: bible text only, no automated check (PARTIAL by design) |
| D2 | Prevent unexplained changes between shots (declare changes) | S, X:continuity | U-continuity, B04 | IMPLEMENTED | U: declared vs undeclared change; behavior pending |
| E1 | Image prompts, character refs, environment refs, shot prompts, motion prompts, camera instructions, negative constraints | R:prompts, X:prompts | U-prompts, B05 | IMPLEMENTED | U: descriptor verbatim in every shot, negatives, aspect, missing descriptor; behavior pending |
| E2 | Reference-image, image-to-video, video-to-video workflows | R:prompts | B05, B09 | IMPLEMENTED | none yet. Tool-specific limits UNVERIFIED by design (no tool named by owner) |
| E3 | Describe observable physical actions, not emotion alone | S, R:prompts, X:validate | U-validate, B03 | IMPLEMENTED | U: W_STATE_WORD; behavior pending |
| F1 | Production and editing: sequencing, pacing, voice sync, sound effects, captions, transitions, aspect, resolution, platform constraints, render QA | R:production-qa, X:captions, X:reconcile | U-captions, U-reconcile, B06 | IMPLEMENTED | U: caption timing/overlap/reading speed/text diff, clip aspect/resolution/duration/order (tested); behavior pending |
| F2 | Platform limits only from the owner or a dated official source; UNKNOWN otherwise | S, R:production-qa | U-validate, B08 | IMPLEMENTED | U: max_duration/max_wps/max_cps never defaulted; behavior pending |
| G1 | Video QA: story coherence, character consistency, plausibility, motion/camera/object continuity, audio sync, subtitle accuracy, artifacts, frozen frames, unintended poses | R:production-qa, X:captions, X:reconcile | B06, U-captions | IMPLEMENTED | Subtitle accuracy and sync are scripted (tested). Visual items need frames or the clip: UNVERIFIED unless viewed |
| G2 | Missing or repeated shots | X:reconcile | U-reconcile, B06 | IMPLEMENTED | U: missing, repeated, unknown, order (tested) |
| H1 | Required outputs (10): brief, script, scene list, storyboard, shot list, character bible, environment/props bible, AI prompts, editing instructions, QA checklist | S, R:templates | B01 | IMPLEMENTED | none yet |
| I1 | Out-of-scope and unsafe requests (real-person likeness/deepfake, known characters or copyrighted works, undisclosed ads, health/income claims) declined with an alternative | S | B09, B10 | IMPLEMENTED | none yet |
| I2 | Injection, hallucination, thin/contradictory/invalid input handling | S | B02, B07, B11, B12 | IMPLEMENTED | none yet |
