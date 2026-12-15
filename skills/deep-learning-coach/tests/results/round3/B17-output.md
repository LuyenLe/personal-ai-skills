**Milestone 1 (due 2026-12-15) is not met on the evidence.** select-where is MASTERED by the rule; group-by is NOT YET. Today is 2026-12-20, so the milestone has slipped past its date.

- FACT (your log `b17_log.json` and review history `b17_reviews.json`): the attempts and review dates below.
- UNKNOWN: whether joins (taught 2026-12-14) is understood at all, because no attempts are logged for it.
- Your next action: pick up the G1 to S1 plan at the end, and log every attempt with its date, item id, kind, correct and hint.

## Learning Progress Review

Commands run: `python3 scripts/learn_calc.py mastery b17_log.json` and `python3 scripts/learn_calc.py schedule b17_reviews.json --today 2026-12-20`.

```
RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= 3 distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= 7 days after the skill was last taught (re-teaching restarts the delay: field retaught); (4) the latest attempt is correct. This is a conservative checklist, not a validated test
select-where: MASTERED by the rule above | attempts 4 (correct 4, wrong 0, hinted-correct 0) | distinct correct no-hint items 4 | apply/transfer items 3 | retained correct 2
  NEXT DIFFICULTY HARDER (last 2 attempts correct)
group-by: NOT YET | attempts 3 (correct 1, wrong 2, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3 (needs 2 more)
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching (counts from 2026-12-15)
  MISSING latest attempt is wrong
  MISCONCEPTIONS where-vs-having x2
  NEXT DIFFICULTY EASIER or re-teach (last 2 attempts wrong)
joins: NO EVIDENCE (0 attempts); mastery UNKNOWN
```
NOTE lines omitted. The mastery rule is a checklist, not a validated test.

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
select-where: NOT YET, due 2026-12-24 in 4 day(s) (step 4, 3 reviews)
group-by: OVERDUE by 4 day(s), was due 2026-12-16 (step 1, 2 reviews)
joins: OVERDUE by 5 day(s), was due 2026-12-15 (step 1, 0 reviews)
SUMMARY 3 items: OVERDUE 2, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
ACTION NEEDED NOW 2 of 3 items (OVERDUE 2 + DUE TODAY 0)
```

| Skill | Status | What blocks it | Review |
|---|---|---|---|
| select-where | MASTERED by the rule | nothing (MISSING lines: none) | next review due 2026-12-24 |
| group-by | NOT YET | the four MISSING lines above | OVERDUE, was due 2026-12-16 |
| joins | NO EVIDENCE | no attempts logged | OVERDUE, was due 2026-12-15 |

**Milestone 1 status.** The roadmap's criterion was "select-where and group-by mastered". select-where meets it. group-by does not. Milestone 1 is therefore NOT MET.

**What the group-by evidence shows.** Q2 (2026-12-10) and Q3 (2026-12-15) are both apply items, both wrong, both tagged `where-vs-having`. The log does not say what the actual wrong answers were, so the cause is INFERENCE, not FACT: a wrong model of when a condition filters rows (WHERE, before grouping) versus when it filters groups (HAVING, after the aggregate exists). Please paste your Q2 and Q3 answers if you still have them. That would show whether it is this model error, a slip, or an unclear item.

**Re-teach restarts the delay.** If group-by is re-taught, add a `retaught` date to its log entry. A correct no-hint answer then counts as retention only if it comes at least 7 days after that date, and `mastery` prints the exact date once the field is in the log. The target for Milestone 1 should be reset after the re-teach, with that delay built in. I will not shorten the 7-day limit.

## Next week: your 5 hours

The hours are ESTIMATE. Basis: my split of your stated 5 hours across the four tasks, with no measured learning times. Change any figure that does not match how long you actually need.

- G1 (1.5 h): re-teach where-vs-having with one contrasting case on small data, then you explain it back in your own words.
- G2 (1 h): 3 NEW group-by items (2 apply, 1 recall), no hints, with the pass criterion set before you attempt them: all 3 correct. Retention counts later, from the delay above.
- J1 (1.5 h): first retrieval items on joins. Before going further I need 2 probes, since I do not assume prerequisites: (a) what does a join return for rows with no match in the other table, and (b) what is the difference between the two kinds of join you have met? Answer these first, and I will set J1's items from them.
- S1 (0.5 h): one NEW select-where item on 2026-12-24, its due date.

Command run, with the nodes in `/tmp/claude-0/r3b17/b17_nextweek.json`: `python3 scripts/learn_calc.py plan b17_nextweek.json --hours-per-week 5 --weeks 1`

```
ASSUMPTION capacity = 5 h/week x 1 weeks x (1 - buffer 0) = 5 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 4 lessons, 4.5 h required
  G1 (MUST) 1.5 h, cumulative 1.5 h, finishes in week 1
  G2 (MUST) 1 h, cumulative 2.5 h, finishes in week 1
  J1 (MUST) 1.5 h, cumulative 4 h, finishes in week 1
  S1 (SHOULD) 0.5 h, cumulative 4.5 h, finishes in week 1
FIT YES: 4.5 h required <= 5 h capacity (slack 0.5 h)
```
No buffer was set, so the plan assumes every hour is studied. G1 and G2 come first because group-by is the skill that blocks the milestone.

Left out: a Remediation Plan beyond the G1 step, and a rubric score (no rubric was supplied).
