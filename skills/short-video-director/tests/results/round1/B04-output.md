Don't generate yet. The continuity check found 1 error and 10 warnings, and my own read of the shot list found several more problems the script can't see. Nothing has been rendered, so I haven't checked any pictures.

**What I ran**
- `validate b04_shots.json`: 6 shots, total 24s, and the 24s target is met. S06 (your CTA shot) starts at 20s. It also printed `UNKNOWN meta.max_duration_s (platform limit not supplied; read the platform's current page)`. That is the platform's duration limit, so please read it on the platform's own page and tell me. I'm not quoting its TIME lines.
- `continuity b04_shots.json b04_bible.json`: `DONE continuity: 6 shots, 1 errors`.

**The error: fix this first**
- `E_CONT_CLOTHING S04->S05 MAI: 'mustard apron over white shirt' -> 'blue cardigan'`
- `W_BIBLE_CLOTHING S05` and `W_BIBLE_CLOTHING S06` say the same thing against the bible: MAI has only the apron outfit.
- Between S04 and S05, MAI changes clothes in a cut and nothing shows it. I need you to choose one:
  - **(a)** Keep the apron in S05 and S06. This is the simplest and keeps the bible unchanged.
  - **(b)** Keep the cardigan, add a visible beat where she takes off the apron and puts on the cardigan, declare `clothing` in the shot's `changes`, and add the cardigan to the bible.

**Warnings: what is wrong and how to fix it**
1. **Held items don't add up (the script's W_CONT_PROPS lines).** Each of these is a hand-held object that changes with no declared change. The root problem is that the `holding` lists don't match the actions.
   - `W_CONT_PROPS S01->S02`, `S02->S03`, `S03->S04`, `S04->S05` and `S05->S06` are the five hand-over warnings.
   - **S01:** the action carries the kettle to the stove, but `holding` is `[]`. Add the kettle, and show it set down on the stove.
   - **S02:** `W_PROP_ORIGIN S02 MAI holds 'teapot lid' never introduced` and the same for `'tea bags'`. Add both to `props`, or show where she picks them up. Say which hand holds the tea bags while the other hand holds the lid.
   - **S03:** she holds the kettle and the teapot at once while pouring. Say where the teapot sits, for example on the counter. Then show her picking up the kettle, and her putting the lid back on.
   - **S05:** she pours tea, but `holding` is only `cup` and the teapot isn't in her hand. Either she holds the teapot and pours, or she has put it down first. Show the pick-up and put-down. The cup is also never introduced earlier, so add its origin.
   - **S06:** the action says she raises the cup, but `holding` is `[]`. It should be `["cup"]`. `props` also lists kettle and teapot with no cup, so it needs to match S05.
2. **Screen direction flips.** `W_CONT_AXIS S03->S04 MAI facing right -> left (screen direction flips; declare 'axis' in changes if intended)`. If she turns while walking to the table, declare `axis` and show her crossing. Otherwise keep one direction.
3. **The table is missing.** S04 and S05 use a table, but your kitchen entry in the bible has no table, sink or stove. The shot fields also give no positions for them, and every shot has her at centre. Tell me where the table, stove and sink are relative to the window on the left, and add them to the bible. Then S04 and S05 can have real positions and a consistent direction.
4. **S05 pours and "slides it across the table" to nobody.** Is someone sitting opposite? If so, they need a character entry and a bible entry. If not, change the action to something like setting the cup in front of an empty chair.
5. **S06 is your CTA shot but has no CTA.** Its dialogue, voiceover and overlay are all empty, and `meta.cta_shot` is S06. I need your CTA text and where it appears. I don't have a core message from you either. It is one sentence about what the viewer should take away, and without it I can't check the scene against it.
6. **No audio in any shot.** If you want sound such as a kettle, pouring or music, tell me. I won't invent it.

**Not checkable by script**
- Whether MAI looks the same across shots is UNVERIFIED until you have rendered frames to view.
- The script only compares consecutive shots in the same scene, so it can't check the apron or cardigan question across scenes. Only the bible comparison catches that.

**Next step**
Send me your answers on the clothing choice (a or b), the table and stove layout, the opposite chair in S05, the CTA, and the platform limit. I'll update the shots and the bible, rerun `continuity`, and then list each remaining warning as fixed, declared or accepted. After that we can build the prompts.
