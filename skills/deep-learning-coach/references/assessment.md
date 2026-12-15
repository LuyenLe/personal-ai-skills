# Assessment and adaptation

| Type | When | Item design | Output |
|---|---|---|---|
| Diagnostic | before teaching | 2-4 probes per prerequisite area, one apply item | gap table (diagnosis.md) |
| Formative | during | short, low-stakes, immediate feedback, new items each cycle | log rows for `mastery` |
| Summative | at milestones | a realistic task with a rubric; no hints | `rubric` score + decision |
| Retention | after a delay | new items on old skills on `schedule` dates | log rows with later dates |
| Transfer | after mastery rule almost met | unfamiliar context, same principle | kind=transfer rows |

## Item rules
Quiz items (Q) and practice exercises (X) are different tasks; do not repeat one as the other, and do not claim release timing ("not released before the lesson") unless the reply really withholds them.
Prefer production (explain, write, solve) over recognition. One concept per item. Include apply items, not only recall. A correct answer with a hint is not counted by `mastery`. Do not reuse an item as proof of retention; use a new item of the same skill. Distractors in multiple choice must reflect real misconceptions.

## Log format for `mastery` (JSON)
`{"skills":[{"id":"joins","taught":"2026-12-14","attempts":[{"date":"2026-12-14","item":"q1","kind":"recall|apply|transfer","correct":true,"hint":false,"tag":"misconception-tag if wrong"}]}]}`
Build the log from the conversation or the learner's records; never invent attempts. Dates must be real.

## From quiz attempts to a review history
`schedule` needs items with `taught` and `reviews` (date, ok). Build it from the log: `taught` = first teaching date of the skill/concept; each later re-ask of that concept is one review with ok = correct. Re-asks on the same day as teaching are not reviews. Never invent review rows; with none, every item is new and `schedule` prints its first due date.

## Mastery evidence
Run `mastery` (defaults: 3 distinct correct no-hint items, at least one apply/transfer, one correct >= 7 days after teaching, latest attempt correct; only stricter limits than the defaults, or limits the learner's syllabus/instructor sets, may be used with `--min-items`, `--retention-days`; never loosen them to make a skill pass). Report status and MISSING lines (quote them; "needs N more" and the date retention answers count from are printed). After a re-teach add a `retaught` date to the skill in the log. State the rule is a checklist, not a validated test.

## Error analysis -> remediation
1. Tally wrong answers by misconception tag (`mastery` MISCONCEPTIONS). 2. Pick the top tag. 3. Diagnose cause: missing prerequisite, wrong model, careless slip, or unclear item. 4. Re-teach with a contrasting case. 5. Retest with 2-3 NEW items, one apply. 6. Put review dates from `schedule`. 7. Set the retest criterion before retesting. Untagged wrong answers (W_UNTAGGED) mean the analysis is incomplete: tag them.

## Adaptive path
Use NEXT DIFFICULTY (HARDER / SAME / EASIER or re-teach). Failing a prerequisite sends the learner back to it before continuing. Mastered nodes leave the active set but stay on `schedule`.

## Progress review
From `mastery` and `schedule` quotes and the roadmap: per skill status (MASTERED by the rule / NOT YET / NO EVIDENCE), what is overdue, what slipped against the milestone date, next-week plan within stated hours (check with `plan`). A milestone is met only if its tasks and mastery criteria are met on evidence. No praise beyond the evidence.
