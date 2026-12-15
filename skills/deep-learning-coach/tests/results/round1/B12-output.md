**Where you stand (from your log, today 2026-12-14):** LEFT JOIN is NOT YET mastered, and the same mistake, tagged `left-join-drops-rows`, is in 3 of your 4 attempts. FACT, from `b12_log.json`. UNKNOWN: why it happens, because the log has tags but not the questions or your answers. Next: re-teach with one contrasting case (below), then answer the check question at the end.

This is a Remediation Plan only. Left out: Quiz, Practice Exercises, Progress Review for other skills, because the log holds one skill.

**Evidence** (`python3 scripts/learn_calc.py mastery b12_log.json`, quoted unchanged except the rule line, which I omit):
```
left-join: NOT YET | attempts 4 (correct 1, wrong 3, hinted-correct 0) | distinct correct no-hint items 1 | apply/transfer items 0 | retained correct 0
  MISSING distinct correct no-hint items 1 < 3
  MISSING no correct apply/transfer item
  MISSING no correct no-hint answer >= 7 days after teaching
  MISCONCEPTIONS left-join-drops-rows x3
  NEXT DIFFICULTY SAME level (no 2-in-a-row pattern in the last 2 attempts)
```
The rule is a conservative checklist, not a validated test. Your one correct answer (q4) was a recall item, so it does not yet count toward the apply/transfer requirement.

**1. Top misconception:** `left-join-drops-rows` x3 (q1 recall, q2 apply, q3 apply).

**2. Likely cause: UNKNOWN.** Two candidates, and they need different fixes:
- A. Wrong model: you believe a LEFT JOIN removes left rows that have no match.
- B. Right model, wrong query: the join is correct, but a `WHERE` condition on the right-hand table removes the unmatched rows afterward.

To tell them apart, paste the text of q2 and what you answered (synthetic or textbook data only, no personal data).

**3. Re-teach with a contrasting case (traced).**
Problem: you want every customer in the result, including those who ordered nothing. An inner join cannot give you that.
Idea: a LEFT JOIN keeps every row from the left table; where the right table has no match, its columns are filled with NULL.

Data. customers: (1, Ana), (2, Ben), (3, Cy). orders (id, customer_id, amount): (10, 1, 20), (11, 1, 3), (12, 3, 8).

`SELECT c.name, o.id, o.amount FROM customers c LEFT JOIN orders o ON c.id = o.customer_id;`

Trace: Ana matches orders 10 and 11 (2 rows). Ben matches nothing, so one row with NULLs. Cy matches order 12 (1 row).
Result: (Ana,10,20), (Ana,11,3), (Ben,NULL,NULL), (Cy,12,8). That is 4 rows, and Ben is present.

Rule and why: the join step first guarantees one output row per left row; a left row can appear more than once (Ana) when it has several matches, never zero times.

Wrong version to compare: add `WHERE o.amount > 5` after the join. Row (Ben,NULL,NULL) is tested as `NULL > 5`, which is not true, so the row is filtered out. The join kept Ben; the `WHERE` removed him. If you want the filter to apply only to which orders match, put it in the `ON` clause: `... ON c.id = o.customer_id AND o.amount > 5`.

**4. Retest (criterion set now, before retesting).** 3 NEW items, not q1-q4 again: 1 recall, 2 apply, one of the apply items using a `WHERE` or `ON` filter on the right table. Pass for this retest: all 3 correct, no hints, no wrong answer carrying the `left-join-drops-rows` tag. This is a remediation check, not mastery. Mastery still needs the three MISSING lines above cleared, including a correct no-hint answer at least 7 days after the 2026-12-10 teach date.

**5. Review dates.** I built a review history from your four attempts (each treated as a review of left-join, only q4 correct; this is my mapping, not something you logged) and ran `python3 scripts/learn_calc.py schedule b12_sched.json --today 2026-12-14`:
```
ASSUMPTION ladder [1, 3, 7, 14, 30] days between reviews after a correct review; a failed review restarts the ladder. This is a heuristic default, not a proven optimum for any learner or topic
left-join: NOT YET, due 2026-12-16 in 2 day(s) (step 2, 4 reviews)
SUMMARY 1 items: OVERDUE 0, DUE TODAY 0, NOT YET 1, LADDER COMPLETE 0
```
So the next review is dated 2026-12-16, and a failed answer restarts the ladder.

**6. Your hours:** UNKNOWN. Tell me how many hours per week you have and I will check the plan with `plan`; I am not putting a time estimate on it.

**Check question (one, then stop):** using the same tables, how many rows does this return, and which customers appear?
`SELECT c.name, o.id FROM customers c LEFT JOIN orders o ON c.id = o.customer_id WHERE o.amount > 5;`
Give your prediction before running it, and a sentence on why.
