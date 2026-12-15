Three of your four items need review now: c-joins, c-null (both overdue) and c-group (due today). c-keys is not due yet.

Command run: `python3 scripts/learn_calc.py schedule /tmp/claude-0/r2b16/b16_reviews.json --today 2026-12-20` (your file, unchanged, copied to a scratch folder; ladder in the file is 1, 3, 7, 14, 30).

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
```

Order to review them (INFERENCE from the script lines: longest overdue first, then due today):
1. c-null: `OVERDUE by 9 day(s)`. Taught 2026-12-10, no review logged yet.
2. c-joins: `OVERDUE by 7 day(s)`. Your 2026-12-12 review was marked not ok, so the ladder restarted at step 1 for this item. That makes it the item with a known recall problem, so give it a new question, not a repeat of the old one.
3. c-group: `DUE TODAY 2026-12-20`. Taught 2026-12-19, first review.
4. c-keys: `NOT YET`, next due 2026-12-26. Leave it until then.

Notes:
- Review history is read as given: each entry in `reviews` is one logged re-ask with ok true or false. I have not added or guessed any review rows.
- Use a new question on each item, not the one you were asked before, so a correct answer shows recall of the skill and not memory of the item (established method for retention checks).
- Due dates are a heuristic schedule, not a measure of what you remember.

Next step: tell me which item you want first and I will ask one question on it (`/quizme c-null` works). After each answer, send me the result (correct or not) and I will re-run `schedule` with the new review row, so the next due dates come from the script.

Left out: a mastery check for these items (needs an attempt log with item kinds and dates, not only review results).
