**Weekly progress review, 2026-12-20**

- Established (FACT, from your log): select-where meets the mastery rule. group-by does not. joins has no attempts.
- Milestone 1 (due 2026-12-15, "select-where and group-by mastered") is **not met**. group-by is NOT YET on the evidence.
- UNKNOWN that affects next week: how your hours should split across tasks, and how the review items (c-...) map to the log skills (see Data checks).
- Your next action: answer the two questions at the end.

## Mastery evidence
`python3 scripts/learn_calc.py mastery tests/inputs/b17_log.json` (whole block, unchanged):

```
RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= 3 distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= 7 days after the skill was taught; (4) the latest attempt is correct. This is a conservative checklist, not a validated test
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

The rule is a conservative checklist, not a validated test.

| Skill | Status | What is missing |
|---|---|---|
| select-where | MASTERED by the rule | nothing on the checklist |
| group-by | NOT YET | the four MISSING lines above |
| joins | NO EVIDENCE | any attempt; taught 2026-12-14 per the log |

**Milestone 1:** the select-where half is met on evidence. The group-by half is not: its two apply attempts (2026-12-10 q2, 2026-12-15 q3) were both wrong, both tagged `where-vs-having`. The latest attempt, on the due date itself, was wrong.

## Review schedule
`python3 scripts/learn_calc.py schedule tests/inputs/b17_reviews.json --today 2026-12-20` (whole block, unchanged):

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
```

Overdue: c-joins (its 2026-12-12 review failed, so the ladder restarted) and c-null (never reviewed). Due today: c-group. c-keys is on track.

## Data checks (please confirm)
- The log has group-by taught 2026-12-08, but the review file has c-group taught 2026-12-19. These dates disagree. If c-group is the same skill, one date is wrong. I have not assumed they match.
- The log has joins taught 2026-12-14, but the review file has c-joins taught 2026-12-08. Same question.
- select-where has no row in the review file, so nothing is scheduled to keep it from fading. Mastered skills leave the active set but stay on the schedule. I can add a row once you confirm its taught date.
- c-null has no skill in the attempt log.

## Next week, within your 5 hours
No per-task hours have been given, so I have not split the 5 hours and have not run `plan`. Any split I wrote now would be an invented number. Priority order, from the evidence:

1. **group-by re-teach (top misconception, `where-vs-having` x2).** The log gives the tag, not the cause: missing prerequisite, wrong model, or careless slip. Your two wrong answers would settle that. Contrasting case to start from: table `orders(customer, amount)` with rows A 10, A 50, B 20. `WHERE amount > 15` removes rows before grouping, so the sums are A 50 and B 20. `HAVING SUM(amount) > 30` removes groups after grouping, so only A (sum 60) remains. Same threshold idea, different stage.
2. **group-by retest with NEW items** (the old q2 and q3 do not count as new evidence). The rule needs 2 more distinct correct no-hint items, at least one apply, with the latest correct. Set your pass criterion before you attempt them.
3. **Overdue and due reviews:** c-joins, c-null, c-group.
4. **joins:** it has no attempts. Attempt it only after group-by is repaired. Mastery stays UNKNOWN until it has logged evidence.

Not covered: a new roadmap date for Milestone 1. That is your decision once group-by has evidence.

## Two questions
1. Can you paste your wrong answers to group-by q2 and q3? That lets me name the cause rather than guess.
2. How many hours do you want for each of items 1-4 (or should I label them ESTIMATE with a stated basis)? Then I will run `plan` against your 5 hours/week and quote it.
