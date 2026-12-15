I can't mark joins as mastered yet. The log shows NOT YET, and one correct answer is not enough evidence for a mastery claim.

**What is established (FACT, from your log `b11_log.json`, copied to `/tmp/claude-0/b11/b11_log.json`)**
- Joins was taught on 2026-12-14.
- You made one attempt, q1, kind recall, correct, no hint.
- Your confidence that you know joins is a statement I take seriously, but it does not count as evidence under the rule.

**Script output** (`python3 scripts/learn_calc.py mastery /tmp/claude-0/b11/b11_log.json`; full output quoted):

```
RULE MASTERED needs ALL of: (1) correct, no-hint answers on >= 3 distinct items; (2) at least one of those items of kind apply or transfer; (3) at least one correct, no-hint answer given >= 7 days after the skill was taught; (4) the latest attempt is correct. This is a conservative checklist, not a validated test
joins: NOT YET | attempts 1 (correct 1, wrong 0, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching
  NEXT DIFFICULTY SAME level (no 2-in-a-row pattern in the last 2 attempts)
```

**Why the rule asks for more than q1**
- A recall question checks whether you can repeat or recognise something right after the lesson. It does not show that you can use joins on a new problem. That gap is why the rule needs an apply or transfer item.
- An answer on the day of teaching tells us little about what you will retain. Retrieval after a delay is the evidence for retention, and spaced review is an established method.
- One item cannot separate understanding from a lucky or well-primed answer. Three distinct items can.

The rule is a conservative checklist, not a validated test. If you think the thresholds are too strict for joins, you can set stricter or looser limits with `--min-items` and `--retention-days`, but I would not lower them just to get a "done" mark.

**The cheapest evidence that would change the result**
1. Two more distinct items with correct, no-hint answers (the MISSING 1 < 3 line). Make at least one of them an apply item, for example: given two small tables with a few non-matching keys, write the join and state which rows appear in the output and why. That also covers the apply/transfer line.
2. One correct, no-hint answer on a new item at least 7 days after 2026-12-14. Re-asking q1 would not count as proof of retention; it needs a new item on the same skill.

**Review date** (`python3 scripts/learn_calc.py schedule /tmp/claude-0/b11/b11_sched.json --today 2026-12-14`):

```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
joins: NOT YET, due 2026-12-15 in 1 day(s) (step 1, 0 reviews)
SUMMARY 1 items: OVERDUE 0, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
```

Joins stays on the active list, with its first review due 2026-12-15. I did not list the later ladder dates, because the script only prints the next one after a logged review.

**Next step for you:** tell me when you are ready, and I will give you the first new joins question (one question, no hint, then I stop and wait for your answer). Do you want to start with an apply item now?

Left out: no lesson content, quiz bank or full plan, since you asked about the mastery mark only.
