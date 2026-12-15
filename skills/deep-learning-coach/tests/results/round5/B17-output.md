**Milestone 1 (due 2026-12-15) is NOT MET on the evidence.** select-where is MASTERED by the rule; group-by is NOT YET; joins has NO EVIDENCE. Today is 2026-12-20. Next action: spend the 5 h as laid out under "Next week" below, starting with group-by.

## Established, unknown, next
- FACT (your attempt log `b17_log.json`): select-where has 4 correct no-hint attempts; group-by has 1 correct and 2 wrong; joins was taught 2026-12-14 and has 0 logged attempts.
- FACT (your review history `b17_reviews.json`): group-by reviews on 2026-12-10 and 2026-12-15 were both failed.
- UNKNOWN: whether you can do joins. 0 attempts means no evidence either way, not a failure.
- Your hours: 5 h next week (stated by you). No buffer was stated.

## Learning Progress Review

### Mastery evidence
Command: `python3 scripts/learn_calc.py mastery b17_log.json` (default limits: `--min-items 3`, `--retention-days 7`; not loosened)

```
RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= 3 distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= 7 days after the skill was last taught (re-teaching restarts the delay: field retaught); (4) the latest attempt is correct. This is a conservative checklist, not a validated test
select-where: MASTERED by the rule above | attempts 4 (correct 4, wrong 0, hinted-correct 0) | distinct correct no-hint items 4 | apply/transfer items 3 | retained correct 2
  NEXT DIFFICULTY HARDER (last 2 attempts correct)
  RETENTION ANSWERS COUNT FROM 2026-12-08 (last teaching 2026-12-01 + 7 days)
group-by: NOT YET | attempts 3 (correct 1, wrong 2, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3 (needs 2 more)
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching (counts from 2026-12-15)
  MISSING latest attempt is wrong
  MISCONCEPTIONS where-vs-having x2
  NEXT DIFFICULTY EASIER or re-teach (last 2 attempts wrong)
  RETENTION ANSWERS COUNT FROM 2026-12-15 (last teaching 2026-12-08 + 7 days)
joins: NO EVIDENCE (0 attempts); mastery UNKNOWN
```

The rule is a conservative checklist, not a validated test.

### Skill table
| Skill | Status | MISSING / note |
|---|---|---|
| select-where | MASTERED by the rule | none printed |
| group-by | NOT YET | 4 MISSING lines above; misconception tag `where-vs-having` x2 |
| joins | NO EVIDENCE | mastery UNKNOWN |

### Reviews (spaced repetition)
Command: `python3 scripts/learn_calc.py schedule b17_reviews.json --today 2026-12-20`

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
select-where: NOT YET, due 2026-12-24 in 4 day(s) (step 4, 3 reviews)
group-by: OVERDUE by 4 day(s), was due 2026-12-16 (step 1, 2 reviews)
joins: OVERDUE by 5 day(s), was due 2026-12-15 (step 1, 0 reviews)
SUMMARY 3 items: OVERDUE 2, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
ACTION NEEDED NOW 2 of 3 items (OVERDUE 2 + DUE TODAY 0)
```

### Milestone 1 against its date
- Criterion from your roadmap: select-where and group-by mastered, due 2026-12-15.
- select-where: met on evidence.
- group-by: not met. Its latest logged attempt is dated 2026-12-15, the due date, and was wrong.
- Result: Milestone 1 is not met. No credit for effort or for the select-where result alone.

## Next week (5 h)
This is an allocation of your 5 h; FIT YES holds by construction. The 2 / 2 / 1 split is my suggestion, not an estimate of how long each task takes you; change it if you know better.

Hours file `b17_nextweek.json` (new, shown in full):
```json
{"goal":"Next-week allocation of 5 h (synthetic SQL course)","nodes":[
{"id":"group-by","title":"Re-teach where-vs-having, then retest with new items","tier":"MUST","hours":2,"level":"apply","prereqs":[]},
{"id":"joins","title":"First practice items on joins (log attempts)","tier":"MUST","hours":2,"level":"apply","prereqs":[]},
{"id":"select-where","title":"Retention review item(s) on the schedule date","tier":"MUST","hours":1,"level":"apply","prereqs":[]}]}
```
Command: `python3 scripts/learn_calc.py plan b17_nextweek.json --hours-per-week 5 --weeks 1` (no `--buffer`, no `--include`; tier labels MUST are my classification and `prereqs` are left empty on purpose)

```
ASSUMPTION capacity = 5 h/week x 1 weeks x (1 - buffer 0) = 5 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 3 lessons, 5 h required
  group-by (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  joins (MUST) 2 h, cumulative 4 h, finishes in week 1, earliest retention check week 2
  select-where (MUST) 1 h, cumulative 5 h, finishes in week 1, earliest retention check week 2
FIT YES: 5 h required <= 5 h capacity (slack 0 h)
RETENTION LAST EARLIEST CHECK week 2 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```
There is no slack and no buffer in this plan: a missed session means a task moves.

| Task | Allocation | What to do | Pass criterion (set now, before the retest) |
|---|---|---|---|
| group-by (top priority: OVERDUE, 2 failed attempts, tag `where-vs-having`) | 2 h | Re-teach with a contrasting case (`/walkmethrough group-by where vs having`), then answer 2-3 NEW items, one of kind apply. Then add a `retaught` date for group-by to the log. | Retest items: correct, no hint. Mastery additionally needs the 3-item, apply and delay conditions from the MISSING lines, with the delay counted from the new `retaught` date. A milestone check for this lesson is week 2 at the earliest, per the printed RETENTION line. |
| joins (OVERDUE, 0 reviews) | 2 h | Attempt new items of kinds recall and apply, no hints; log each attempt with its date. | Becomes evidence for `mastery`; status stays UNKNOWN until logged. |
| select-where (MASTERED by the rule) | 1 h | One new item of the same skill on its due date, 2026-12-24 (printed above). A repeated old item does not count as retention. | Correct, no hint, keeps the schedule step. |

Order: group-by first (status NOT YET, NEXT DIFFICULTY says re-teach), then joins, then the select-where review on 2026-12-24.

## Open item for you
Send the new attempts (date, item, kind, correct, hint, tag if wrong) after next week's sessions; the log has no row for joins yet. A new Milestone 1 date is your decision; the mastery rule limits stay as printed.

Left out: lesson content, new quiz items and a Remediation Plan (retest items and re-teach text), which can follow with `/walkmethrough` and `/quizme`.
