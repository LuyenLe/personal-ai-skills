Your 3 shots add up to 15 s, but I can't call them filmable yet. Two of the three describe feelings and poses, and a camera can only record what Mai does. Below is a version you can shoot, plus the things only you can tell me.

**What I checked (`video_calc.py validate orig.json`, your script as written)**
- `W_STATE_WORD S01 MAI: action names a state, not an observable movement: 'feels proud of her cooking'`
- `W_STATE_WORD S02 MAI: action names a state, not an observable movement: 'stands there smiling, mood is nostalgic'`
- `TOTAL_DURATION_S 15 (shots: 3)` and `OK target_duration_s 15 met within tolerance 0`
- The check did not flag S03, but "looks at camera, the atmosphere is warm" is still a pose plus an effect. The check only knows English word lists, so a clean result proves nothing. I rewrote S03 as well.

**Filmable version** (vertical 9:16, kitchen, one character, 5 s per shot)

| Shot | Time | What Mai does | Camera |
|---|---|---|---|
| S01 (proud) | 0-5 s | Lifts the finished dish from the counter to chest height, turns it toward the lens, nods once, then sets it back on the counter. | Eye-level medium shot, static |
| S02 (nostalgic) | 5-10 s | Picks up a worn wooden spoon from the counter, runs her thumb along the handle, then looks down at the steam rising from the dish. | Medium close-up, slow push-in |
| S03 (warm) | 10-15 s | Dips the spoon into the dish, lifts a spoonful toward the lens, raises her eyes to the lens, and smiles. | Close-up, static |

- The feelings now come from what she does. Pride is the lift and the nod. Nostalgia is the thumb on the worn handle. Warmth is the steam and the offered spoonful.
- The worn wooden spoon is my suggestion. I made it up so S02 has something to do, and it only works if you have such an object. Swap in a real keepsake from your kitchen if you have one.
- Whether 5 s is enough for each action is a HYPOTHESIS. The script cannot judge it, so test it on the first take. If S01 feels rushed, drop the "sets it back down" step or ask me to re-time.
- I ran `validate fixed.json`. It printed the same timeline (S01 0s-5s, S02 5s-10s, S03 10s-15s) and `TOTAL_DURATION_S 15 (shots: 3)`. The two `W_STATE_WORD` lines are gone.
- I ran `continuity fixed.json bible.json`. It printed `DONE continuity: 3 shots, 0 errors`, with no clothing, prop or direction warnings. Treat that as weak evidence: the fields below are still blank, so it only compared what I filled in.
- I left out these `validate` lines: `UNKNOWN meta.max_duration_s (platform limit not supplied...)`, `UNKNOWN meta.cta_shot not given`, and the English-only lint `NOTE`. The first two stay open until you answer the questions below.

**What I need from you (I didn't guess these)**
1. **Message:** what should a viewer understand or do after watching? Examples are "this is Mai's grandmother's recipe" and "follow for more", but I'm only guessing. Without it, S02 and S03 can't be justified beyond mood. Any CTA, and any sponsored or affiliate content that must be disclosed in the video, also depends on this.
2. **Platform:** you said no limits are known. Please read the maximum length and any safe-zone rules from the app you will post on and tell me. Until then they stay UNKNOWN, and I won't state any.
3. **The dish:** what is it, and in what bowl or plate?
4. **Mai's look:** what is she wearing? It must stay identical in all three shots.
5. **Kitchen and light:** time of day, where the window is, what is behind her. These fields are blank in my draft and need real answers.
6. **Sound:** any voice-over, dialogue, music or on-screen text? I put none in, so the draft is silent.
7. **Spoon:** do you have a real worn spoon, or another object tied to a memory?

Once you answer 1-6, I'll fill the shot list and character and kitchen descriptions, then build the image or video prompts. Tell me which tool you'll use, if any. I'll treat its limits as UNKNOWN until I read its official page.
