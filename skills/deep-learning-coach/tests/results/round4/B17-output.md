**Milestone 1 (due 2026-12-15) is not met on evidence.** select-where is MASTERED by the rule; group-by is NOT YET. As of 2026-12-20 the milestone is 5 days past its date.

- FACT (your roadmap, your message): M1 = select-where and group-by mastered, due 2026-12-15; 5 hours available next week.
- FACT (your logs): attempts and review dates come from `b17_log.json` and `b17_reviews.json`.
- UNKNOWN: whether M1 also had observable tasks besides the mastery criteria. Your message names only the two mastery targets, so I judged those two.
- Your next action: answer the one question at the end.

## Learning Progress Review

`python3 scripts/learn_calc.py mastery b17_log.json` (default limits; lines omitted: none)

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

`python3 scripts/learn_calc.py schedule b17_reviews.json --today 2026-12-20` (lines omitted: none)

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
select-where: NOT YET, due 2026-12-24 in 4 day(s) (step 4, 3 reviews)
group-by: OVERDUE by 4 day(s), was due 2026-12-16 (step 1, 2 reviews)
joins: OVERDUE by 5 day(s), was due 2026-12-15 (step 1, 0 reviews)
SUMMARY 3 items: OVERDUE 2, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
ACTION NEEDED NOW 2 of 3 items (OVERDUE 2 + DUE TODAY 0)
```

| Skill | Status | What is missing | Review |
|---|---|---|---|
| select-where | MASTERED by the rule | nothing missing in the four checks | next review due 2026-12-24 (`schedule`: "NOT YET" there means not yet due) |
| group-by | NOT YET | the four MISSING lines above | OVERDUE by 4 day(s) |
| joins | NO EVIDENCE | no attempts logged | OVERDUE by 5 day(s) |

Milestone status: select-where met on evidence (including a correct answer on 2026-12-09 and 2026-12-10, after the 2026-12-08 retention date). group-by not met. The 2026-12-15 attempt (q3) came on the due date and was wrong, tagged where-vs-having, the same tag as q2. Two wrong answers on one tag point to a concept gap, not a one-off slip. The cause is still a hypothesis (see the question below). joins was not part of M1, so it does not change the milestone result. It is a review you have not started.

## Remediation Plan (triggered: where-vs-having x2)

Contrasting case, traced with numbers. Table `orders`: A 10, A 30, B 5, B 8 (customer, amount).

| Query | Step order | Result |
|---|---|---|
| `WHERE amount > 9 GROUP BY customer` with `SUM(amount)` | WHERE removes single rows first (B 5, B 8 are dropped), then groups | A 40 |
| `GROUP BY customer HAVING SUM(amount) > 9` | groups first (A 40, B 13), then HAVING keeps groups | A 40, B 13 |

Why they differ: WHERE tests one row before any grouping, so it cannot see a group total. HAVING tests the group after the aggregate exists. B has no row above 9 but a group total of 13.

Retest (new items, to be written fresh, not these tables): 3 items, at least one apply, no hints. Pass criterion set now: all 3 correct, no hint. This is a retest, not a mastery claim. Mastery still needs the `mastery` rule, which counts the delay from the re-teach date once you add a `retaught` date to the log.

## Next week: your 5 h (allocation, not effort estimates)

These task hours are an allocation of your 5 h, so FIT YES holds by construction. No hour figure here is an estimate of how long a topic takes.

`b17_nextweek.json`: N1 re-teach group-by (2 h), N2 joins first retrieval items (1.5 h), N3 new group-by apply items after N1 (1 h), N4 select-where review on its due date (0.5 h).
`python3 scripts/learn_calc.py plan b17_nextweek.json --hours-per-week 5 --weeks 1` (lines omitted: none)

```
ASSUMPTION capacity = 5 h/week x 1 weeks x (1 - buffer 0) = 5 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 4 lessons, 5 h required
  N1 (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  N2 (MUST) 1.5 h, cumulative 3.5 h, finishes in week 1, earliest retention check week 2
  N3 (MUST) 1 h, cumulative 4.5 h, finishes in week 1, earliest retention check week 2
  N4 (MUST) 0.5 h, cumulative 5 h, finishes in week 1, earliest retention check week 2
FIT YES: 5 h required <= 5 h capacity (slack 0 h)
RETENTION LAST EARLIEST CHECK week 2 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```

- The plan has no buffer, so one missed session leaves the 5 h short. Tell me if you want a buffer and I will rerun it.
- Order: N1 before N3; N4 on 2026-12-24; N2 is overdue now, so do it early in the week.
- A group-by mastery claim cannot come within this week: the plan prints "earliest retention check week 2" for N1 and N3. Group-by can only be "re-taught and practised" next week.
- Next review stays on `schedule`; re-run `mastery` and `schedule` after N3 with the new rows added.

Not covered here: resources, a visual study guide, or a new roadmap.

**Question for you (one, to find the cause):** for q2 and q3, what did you write or expect the query to do, and in your own words, when does a condition go in WHERE and when in HAVING? Your answer decides whether N1 re-teaches the concept or fixes a different step. Paste the two queries if you still have them (synthetic data only).
