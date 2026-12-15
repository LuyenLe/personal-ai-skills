No, it is not ready to post. The verdict is NOT READY, because the checks below found four clip errors and two caption errors. Nothing was viewed or played, so everything that needs eyes or ears is still UNVERIFIED.

**What I ran:** `video_calc.py validate`, `reconcile` and `captions` on your shots, clips and SRT files. I did not open the clips, only the metadata you gave me.

**Blocking problems (the script's lines, verbatim):**

Clip list (`reconcile` on b06_shots.json and b06_clips.json):
- `E_MISSING_SHOT S03 has no rendered clip`. The "Press cook." shot has no clip.
- `E_REPEATED_SHOT S02 appears 2 times`. S02 is listed twice. Check whether the second entry is really S03, saved or named wrongly.
- `E_ASPECT S05 1920x1080 is not 9:16` and `E_RESOLUTION S05 1920x1080 vs required 1080x1920`. S05 is the CTA shot and is rendered landscape. It needs re-rendering at 1080x1920, because cropping or letterboxing would change the framing you planned ("subject left, text right").
- The script's summary line is `DONE reconcile: 5 planned, 5 clips, 4 errors`. The 5 clips only match the 5 planned shots by count, since one shot is missing and another is doubled.

Captions (`captions` on b06_shots.json and b06_captions.srt):
- `E_TEXT_DIFF replace planned='one cup' captions='two cups'`. The caption in cue 2 says "Rinse the rice, add two cups." The plan and voice-over say "add one cup", and the overlay says "1 cup rice". Fix the caption to "one cup", or tell me if two cups is the real amount. Then the plan, voice-over and overlay all need to change, and S02 may need a re-render.
- `E_CUE_OVERLAP cue 3 starts 8.200 before previous cue ends 8.400`. Cue 2 also runs past the end of S02, which ends at 8s. Move cue 3 to start after cue 2 ends, and end cue 2 at or before 8.0s.

**Passed:**
- `TOTAL_DURATION_S 20 (shots: 5)` and `OK target_duration_s 20 met within tolerance 0`.
- The durations of the four clips you have (S01, S04, S05 and the S02 entries) match the plan, with a difference of 0.
- The script printed no speech-rate or action-lint warnings for the plan. It checks English word lists only, so a clean lint does not prove the actions are filmable.

**Not judged, because you gave no limit:**
- Reading speed: cue 5 is the highest at `CPS cue 5 9.23 characters/s`, and I can't call it too fast without your limit.
- Platform max duration: `UNKNOWN meta.max_duration_s`. Read it on your platform's current page.
- Duration tolerance on the clips.
- Platform rules on an AI-generated label: UNKNOWN until you read them.

**Disclosure:** S05 has it both spoken ("Sponsored link.") and on screen ("Link in bio - affiliate link"). The two words differ, so decide which is accurate and use the same word in both places. S05 also has Mai pointing at "the product link text". That text is added in editing and is not in the footage, so either leave out the pointing or confirm you will place the text where she points.

**UNVERIFIED (not viewed or played, so I can't say these are fine):**
- Character consistency across shots (mustard apron, white shirt).
- Physical plausibility: the rice pour and level in S02, the finger press and indicator light in S03 (no clip yet), and the paddle and bowl handling in S04.
- Motion and camera continuity at the cuts.
- Visual artifacts, frozen frames and unintended poses.
- Whether the spoken audio matches the voice-over text, and sync.
- Whether the video makes its point. Ask a viewer to restate it in one sentence after one watch.

**Your next steps:**
1. Find or render S03, and work out what the second S02 entry is.
2. Re-render S05 at 1080x1920.
3. Fix the caption to "one cup" and the cue 2 and cue 3 timing.
4. Send me the updated clips and SRT, and I'll re-run all three checks.
5. Then watch the cut once and check the UNVERIFIED items at these timestamps from `validate`: S01 0-3s, S02 3-8s, S03 8-13s, S04 13-17s, S05 17-20s.
