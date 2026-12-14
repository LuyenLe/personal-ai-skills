Three of your four items need review on 2026-12-20: c-joins, c-null and c-group. c-keys is not due until 2026-12-26.

I ran `python3 scripts/learn_calc.py schedule b16_reviews.json --today 2026-12-20`. This is the output, unchanged:

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
```

Suggested order, most overdue first:
1. **c-null** (overdue by 9 days). It was taught on 2026-12-10 and your history shows no reviews. Its first review should have been on 2026-12-11.
2. **c-joins** (overdue by 7 days). Your 2026-12-12 review was marked `ok: false`, so the ladder restarted at step 1 and its due date was 2026-12-13.
3. **c-group** (due today). It was taught on 2026-12-19 and is at its first review.

c-keys has three correct reviews and sits at step 4. The schedule only says when it is due. It does not show that you have mastered it.

Review with new questions on each skill, not the questions you used before. Re-asking an old question tests whether you remember the answer, not the skill. After each review, add a row with its date and result to the history. I can then rerun `schedule` and move the dates.

I can write you one question for c-null, then the next ones, if you'd like. I'll ask one at a time and wait for your answer before giving feedback. I left out a mastery check, because there is no attempt log with item kinds and hints for these skills yet.
