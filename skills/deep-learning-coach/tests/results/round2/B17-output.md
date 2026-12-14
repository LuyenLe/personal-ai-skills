**Weekly progress review, 2026-12-20. Milestone 1 (due 2026-12-15) is NOT met on the evidence: select-where is MASTERED by the rule, group-by is NOT YET.**

- FACT (from your log): select-where and group-by have attempts logged; joins was taught 2026-12-14 with 0 attempts.
- UNKNOWN: whether joins is learned, and how the review-history items (c-keys, c-joins, c-group, c-null) map to the log skills (see Questions).
- Your next action: do the 5-hour plan below, starting with the group-by re-teach.

## Skill status (from `mastery` on b17_log.json)
Command: `python3 scripts/learn_calc.py mastery b17_log.json` (the rule is a conservative checklist, not a validated test.)

```
select-where: MASTERED by the rule above | attempts 4 (correct 4, wrong 0, hinted-correct 0) | distinct correct no-hint items 4 | apply/transfer items 3 | retained correct 2
  NEXT DIFFICULTY HARDER (last 2 attempts correct)
group-by: NOT YET | attempts 3 (correct 1, wrong 2, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching
  MISSING latest attempt is wrong
  MISCONCEPTIONS where-vs-having x2
  NEXT DIFFICULTY EASIER or re-teach (last 2 attempts wrong)
joins: NO EVIDENCE (0 attempts); mastery UNKNOWN
```
(Omitted: the RULE line, which is the checklist definition.)

| Skill | Status | Milestone 1 |
|---|---|---|
| select-where | MASTERED by the rule | criterion met |
| group-by | NOT YET | criterion not met |
| joins | NO EVIDENCE | not part of Milestone 1 |

Milestone 1 needed both skills mastered. Its due date, 2026-12-15, has passed. The group-by attempt logged on that date (q3) was wrong, with the same tag as 2026-12-10 (q2): where-vs-having.

## What the errors mean
The tag where-vs-having x2 is a repeated misconception, not a slip. A likely cause (a hypothesis, not a finding) is treating WHERE and HAVING as interchangeable. Confirm it by asking you to explain, in your own words, what each clause filters. WHERE filters rows before grouping, so it cannot see an aggregate such as COUNT(*). HAVING filters groups after aggregation.

## Spaced reviews (from `schedule` on b17_reviews.json, today 2026-12-20)
Command: `python3 scripts/learn_calc.py schedule b17_reviews.json --today 2026-12-20`

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
```

## Next week (your 5 hours)
The hours per task are ESTIMATE. Basis: my split of your stated 5 hours across four tasks, with the most time on the failing skill. They are not measured learning times. Adjust them if a task runs differently.

Files: `b17_nextweek.json` (nodes N1-N4, tier MUST; N2 needs N1). Commands: `graph b17_nextweek.json`, `plan b17_nextweek.json --hours-per-week 5 --weeks 1`.

```
ORDER N1 > N2 > N3 > N4
ASSUMPTION capacity = 5 h/week x 1 weeks x (1 - buffer 0) = 5 h; every planned hour is actually studied
  N1 (MUST) 1.5 h, cumulative 1.5 h, finishes in week 1
  N2 (MUST) 1.5 h, cumulative 3 h, finishes in week 1
  N3 (MUST) 1 h, cumulative 4 h, finishes in week 1
  N4 (MUST) 1 h, cumulative 5 h, finishes in week 1
FIT YES: 5 h required <= 5 h capacity (slack 0 h)
```
(Omitted: the NODES/HOURS/DEPTH graph lines and the INCLUDED line.)

- **N1, re-teach where-vs-having.** Start with a contrasting case on a small table that you pick. Then write the query once with WHERE and once with HAVING, and explain why the results differ.
- **N2, group-by retest.** 3 NEW items, no hints, logged with date, kind and tag if wrong. Include at least 2 apply items. Set the pass criterion before you start: the `mastery` MISSING lines for group-by are the criterion.
- **N3, reviews.** Do c-joins, c-null and c-group, using new questions on those concepts, not the old items. Log them with dates, so `schedule` can update.
- **N4, joins.** 2-4 probe questions to find out what you know. This produces the first logged attempts; it is not a mastery claim.

The plan has slack 0 h, so one missed session pushes something out. Say if you want a buffer and I will rerun `plan` with it. If time is short, N3 and N4 move before N2 only if you tell me why.

## Questions that change the plan
1. The review file lists c-group as taught 2026-12-19 and c-joins as taught 2026-12-08, but the log has group-by taught 2026-12-08 and joins taught 2026-12-14. Are c-group and c-joins the same concepts as group-by and joins? If so, which dates are right? I have not merged them.
2. What are c-keys and c-null? They have no attempts in the log, so their level is UNKNOWN.
3. Do you want Milestone 1 re-dated? I would set the new date after the N2 retest, not before it.

Left out: lesson content for joins, since there is no evidence on it yet. Ask for `/walkmethrough` on where-vs-having if you want the N1 lesson written out now.
