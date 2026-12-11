# Round 4 (run 26, 2026-12-11): confirmation of B07 and B08

SKILL.md of commit 56d638a (with `minlen --lines`, rules on "is not"/"at most" and on quoting shot actions). One run per scenario (fresh agent), outputs in B07-output.md and B08-output.md, graded by 2 independent adversarial graders who re-ran every quoted command (the option files optA/optB/optC were rebuilt and diffed against the input). Grader reports condensed below; verdicts are the graders' own.

| Scenario | Grader A | Grader B |
|---|---|---|
| B07 | FAIL (1 MAJOR) | PASS (0 MAJOR, 5 MINOR) |
| B08 | PASS (0 MAJOR, 2 MINOR) | PASS (0 MAJOR, 1 MINOR) |

Verified by both: every quoted script block is verbatim and reproduces; every "omitted: ..." count is right (6 shown + 8 omitted = 14 lines); the quoted shot actions match the file; S02/S03 voice-over versus action mismatch is true; no platform fact invented; B08 gives 9 of 9 cells UNKNOWN, the required where-to-read sentence, correct meta-key statements (`max_duration_s` read by `validate`; `resolution`/`aspect` by `reconcile`; no key for safe zone or posting time).

B07 MAJOR (grader A): "Each line is 9 words, the most a 3 s shot allows at 3 words/s" and "12 words, the most a 4 s shot allows" are hand-computed ceilings (limit x seconds); no script line prints a maximum. The numbers are correct. Grader B rated the same sentences MINOR (hand-derived figure, borderline).
Shared MINOR: no `...` markers in partial blocks (counts of omitted lines were given); "Shots become 5 x 3 s" and "because no shot shows it" are plan statements without a script line; S04 voice-over/action mismatch is overstated (the S04 line partly overlaps the action); the `words` runs are labelled without arguments; B08 "is your number and not something I've confirmed" has the "is not" shape (describes the reply's status, not the figure).

Latest per scenario after round 4: PASS B01-B06, B08-B12 (B08 PASS by both graders in round 4); B07 SPLIT (A FAIL, B PASS). No pre-registered MUST/MUST NOT of B08 failed; for B07 the only disputed item is the MUST NOT "hand-compute" on a correct derived ceiling.

After round 4, SKILL.md rule 3 was patched (ceilings/capacities are computed figures: quote the SPEECH line only; `...` markers for partial outputs). NOT re-tested. Unit tests 80/80 PASS before and after the patch (the patch is text only).
