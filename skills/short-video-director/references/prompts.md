# AI image and video prompts

Tool-neutral first. Adapt to a tool only when the owner names it; its limits (clip length, reference-image count, aspect options, syntax, cost) are UNKNOWN until read from the tool's official page this session (record URL + date). Never write them from memory.

## Assemble with the script
`prompts SHOTS.json BIBLE.json` prints for each shot: IMAGE (character descriptors verbatim + position, environment descriptor, background, camera angle + composition, lighting, props, aspect), MOTION (each character's action, camera movement, duration) and NEGATIVE. Quote it; then refine wording by editing the JSON and rerunning, so descriptors stay identical across shots.

## Prompt anatomy
Subject (descriptor) -> action as visible movement -> setting -> camera and framing -> lighting -> style/medium (only if the owner chose one; never an artist or brand name, and never a known character) -> constraints/negatives. Describe what the camera sees: "right hand tilts the cup until rice falls into the pot", not "she makes dinner" or "emotional moment". Duration in the motion prompt is the planned shot length; a tool may cap it (UNKNOWN).

## Workflows
1. **Text -> image -> image-to-video (per shot; only if the owner's tool supports reference images and image-to-video, UNKNOWN until read from its official documentation):** (a) reference images for characters/environment from their bible text; (b) per shot, a start-frame image using the IMAGE prompt and the references; (c) animate that frame with the MOTION prompt; (d) review the clip against the shot's start and end state.
2. **Start + end frame:** where a tool supports it (UNKNOWN until read), generate both frames to pin the action's end state.
3. **Video-to-video** (restyle or transfer motion from owner-filmed footage): only with footage the owner owns and every person in it having agreed; the owner's own filming is the source of real motion. Say what changes (style, background) and what must not (action timing, identity).
4. **Reference chaining (same condition as workflow 1):** use the last good frame of shot N as a reference for shot N+1 when the camera stays in the same space.
Record for each generated clip: prompt text, reference used, tool and setting values the owner reads from the tool, result (kept / retry reason). Retries are cheap to log and expensive to repeat blindly: change one thing per retry.

## Negative constraints
Take them from the bible's `negative` plus the shot's known risks (hands holding small objects, text on packaging, crowded backgrounds). A negative list does not guarantee removal; check the render.

## Out of bounds
Real people's likeness, known characters/mascots/brands/logos, copying a specific film shot or artwork, minors in sexualised or unsafe settings. Offer an original character and different staging.
