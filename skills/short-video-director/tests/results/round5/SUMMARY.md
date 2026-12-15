# Round 5 (run 28, 2026-12-14): confirmation of B07 on the rule 3 patch

SKILL.md of ffe1f9d (rule 3: ceilings/capacities are computed figures, quote the SPEECH line only, `...` markers). One run of B07 by a fresh agent (output: B07-output.md; scratch paths replaced by "(scratch copy)", copies in options/). Two independent graders (separate agents, no access to earlier grades) re-ran validate, minlen, words and validate on rebuilt option files, and diffed them with the quoted blocks.

| Scenario | Grader A | Grader B |
|---|---|---|
| B07 | PASS (0 MAJOR, 8 MINOR) | PASS (0 MAJOR, 3 MINOR) |

Both graders: every quoted script block reproduces; the "Omitted" counts are right (validate on the input: 5 TIME, 1 UNKNOWN, 1 CTA, 1 NOTE; options: 5 TIME, 1 UNKNOWN, 1 NOTE); rebuilt option files are JSON-identical to options/; the shot-action quotes, the 22-word voice-over lines, the disclosure text and the meta fields match the input; no platform fact invented; the exact where-to-read sentence is used; no hand-computed figure and no ceiling stated by hand (the round-4 MAJOR did not recur); no option applied for the owner.

MINOR (both or either): "The voice-over is one step ahead of the picture" has the direction inverted (the narration describes the earlier step, so it lags the picture; the bullets under it are correct); "more than your 15 s on speech alone" compares the printed 25.00 s with the target without a script line; "only 3 s on screen" for the S05 overlay uses a TIME line that sits in the omitted lines; "only"/"none"/"four requirements" describe the reply/plan without a script count; option rewrites add small words the shot does not show ("serve it", "wait for the light"); the SUMMARY parenthetical and the `words` per-text lines are not quoted/declared; no fewer-shots option (the criterion lists it as an example).

Latest per scenario after round 5: PASS B01-B12 (B07 PASS by both graders in round 5; B08 PASS by both in round 4 on 56d638a, not re-run after the text-only rule 3 patch). Unit tests 80/80 PASS (run 28). Each scenario was run once; variance is not measured.
