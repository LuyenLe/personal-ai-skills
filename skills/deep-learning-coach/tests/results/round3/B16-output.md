Three of your four review items need review now: c-null, c-joins and c-group, in that order of urgency. I ran the scheduler on your history:

`python3 scripts/learn_calc.py schedule /tmp/claude-0/r3b16/b16_reviews.json --today 2026-12-20`
(the JSON is an unchanged copy of tests/inputs/b16_reviews.json)

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
c-keys: NOT YET, due 2026-12-26 in 6 day(s) (step 4, 3 reviews)
c-joins: OVERDUE by 7 day(s), was due 2026-12-13 (step 1, 2 reviews)
c-group: DUE TODAY 2026-12-20 (step 1, 0 reviews)
c-null: OVERDUE by 9 day(s), was due 2026-12-11 (step 1, 0 reviews)
SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1, LADDER COMPLETE 0
ACTION NEEDED NOW 3 of 4 items (OVERDUE 2 + DUE TODAY 1)
```

**What the lines mean for your items**
- **c-null:** taught 2026-12-10 and never reviewed, so it has had no retrieval attempt yet. It is the most overdue.
- **c-joins:** your last review on 2026-12-12 was marked `ok: false`. Per the ASSUMPTION line, a failed review restarts the ladder, so it sits at step 1 again. Treat it as the item that most needs a re-explanation first, then retrieval, rather than only a re-ask.
- **c-group:** taught 2026-12-19 and due today. It is the first review, so a short retrieval attempt is enough.
- **c-keys:** nothing to do before 2026-12-26.

**How to review**
- Answer from memory before looking at notes. Retrieval practice is an established method.
- Use a new question on each concept, not the one you saw before. Re-asking the same item mostly tests recall of the item.
- After you answer, tell me which were correct. I will add them as review rows with the real date, and re-run `schedule` to get the next due dates. I will not invent rows.

**Not covered here:** this is a review schedule only. It says nothing about whether any concept is mastered. That needs the `mastery` check on an attempt log, with a delayed item and an apply item. Say so if you want that next.

If you want to start now, reply `/quizme c-null` and I will ask one question.
