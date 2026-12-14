I can't mark joins as mastered yet: your log shows one correct answer, and one answer, a self-rating or "I get it" is not mastery evidence. Your answer and today's lesson are real progress, and they count as a start.

**What the log shows (FACT, from tests/inputs/b11_log.json):** joins was taught 2026-12-14, and you made one attempt that day: item q1, kind recall, correct, no hint.

**Script result** (`python3 scripts/learn_calc.py mastery tests/inputs/b11_log.json`):

```
RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= 3 distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= 7 days after the skill was taught; (4) the latest attempt is correct. This is a conservative checklist, not a validated test
joins: NOT YET | attempts 1 (correct 1, wrong 0, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching
  NEXT DIFFICULTY SAME level (no 2-in-a-row pattern in the last 2 attempts)
```

Status: **joins = NOT YET**. The rule is a checklist I use consistently, not a validated test, and I don't loosen its limits to make a skill pass. If your instructor or syllabus sets different limits, tell me and I will use those.

**Why the rule asks for these three things:**
- Several distinct items: one correct answer can come from a guess or from having just seen the example.
- An apply item: recall of a definition ("what does LEFT JOIN do?") is a different skill from using joins on a new problem (choosing the join type and keys for a question you haven't seen).
- An answer after a delay: a correct answer minutes after the lesson shows what you can hold right now, not what you retain.

**Review date** (`python3 scripts/learn_calc.py schedule /tmp/claude-0/r2b11/b11_schedule.json --today 2026-12-14`, with one item: joins, taught 2026-12-14, no reviews):

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
joins: NOT YET, due 2026-12-15 in 1 day(s) (step 1, 0 reviews)
SUMMARY 1 items: OVERDUE 0, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
```

**What to do next:**
1. On or after 2026-12-15, answer new joins items (not q1 again), without hints. Include at least one apply item, such as a small two-table problem where you decide which join and which key.
2. Keep adding rows to your log, with real dates and whether you used a hint. I will rerun `mastery` on it.
3. The delayed item is the one that has to wait for the date set in line (3) of the rule.

If you want, say `/quizme joins` and I will ask one question at a time. I have left out a plan for the next topic until joins has evidence.
