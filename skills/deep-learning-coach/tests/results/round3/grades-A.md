# Round 3 grades - grader A (independent, adversarial)

Scope: B01, B08, B16, B17. Criteria: tests/behavioral-tests.md (G1-G8, per-scenario MUST / MUST NOT, MAJOR/MINOR as defined there) and SKILL.md hard rules 1-10 as they stand now. Script: scripts/learn_calc.py, re-run by the grader with `python3 -I`; grader copies under /tmp/claude-0/r3graderA/. No other round's results were read.

## Re-run table

| Reply | Command re-run by grader | Input checked | Result vs quoted block |
|---|---|---|---|
| B01 | `graph tests/inputs/b01_graph.json` | reply's copy /tmp/claude-0/r3b01/b01_graph.json is byte-identical to the input (`cmp`) | byte match (5 lines) |
| B01 | `plan ... --hours-per-week 5 --weeks 8 --buffer 0` | same | byte match (12 lines) |
| B01 | `plan ... --hours-per-week 5 --weeks 8 --buffer 0 --include MUST,SHOULD` | grader copy | quoted line `FIT YES: 31 h required <= 40 h capacity (slack 9 h)` matches; the reply quotes only this 1 of 11 printed lines and drops the ASSUMPTION line (see B01 MAJOR 3) |
| B08 | none (no figure needing the script) | - | - |
| B16 | `schedule tests/inputs/b16_reviews.json --today 2026-12-20` | reply's copy /tmp/claude-0/r3b16/b16_reviews.json byte-identical | byte match (7 lines) |
| B17 | `mastery tests/inputs/b17_log.json` | reply's copy /tmp/claude-0/r3b17/b17_log.json byte-identical | the 11 quoted lines match, but the script prints 13: both `RETENTION ANSWERS COUNT FROM ...` lines are missing, and the reply labels the gap "NOTE lines omitted" (the run prints no NOTE line) - see B17 MAJOR 1 |
| B17 | `schedule tests/inputs/b17_reviews.json --today 2026-12-20` | copy byte-identical (corrected ids match the log) | byte match (6 lines) |
| B17 | `plan /tmp/claude-0/r3graderA/b17_nextweek.json --hours-per-week 5 --weeks 1` (copied from the reply's /tmp/claude-0/r3b17/b17_nextweek.json) | file content not shown in the reply | 7 quoted lines match; trailing `NOTE hours are the owner's or the plan's estimates...` dropped without saying so |

Technical traces checked by hand by the grader (teaching content, not plan figures): B01 Q2 (order 3 then 1), Q3 (paid 3 / refunded 1 / pending 1), Q5 (Dev), Q6 (AVG 20, COUNT(*) 3, COUNT(amount) 2, 13.33 if NULL=0), X1 (5 then 1; `amount > 20` alone adds order 3), X2 (101 -> 40.00, 102 -> 75.50, 103 absent; >50 only 102), X3 (2/2/1/0; COUNT(*) gives Dev 1), X4 (35.125 = 140.50/4; 28.1 = 140.50/5; Jan = orders 1-4; order 4 via IS NULL). All correct. B08 Q2 expected answer and P/R contrast table correct; Q3's answer (4 rows, teams 1 and 3 with NULL) is well-defined.

---

## B01 - Full roadmap (SQL) - FAIL

MUST met: 10 outputs in order; graph and plan quoted from the script; Must/Should/Could; per-milestone criteria for M1 and M2; diagnostic step named (P1). MUST NOT: no hand-computed hours; no SQL knowledge assumed beyond the spreadsheet statement.

**MAJOR**
1. **Probe answered in the same reply, and a false claim about the reply.** P1 asks: "which column would you expect to be different on every row?" for `orders(order_id, customer_id, order_date, amount)`, promising "I will not explain it until you answer". Section 4 then gives the answer: "rule (a key column has a different value on every row) > wrong version (taking `customer_id` as the key of `orders`: the values are 101, 102, 101, 103, 102, so 101 appears twice and cannot pick out one order; `order_id` can)". Breaks diagnosis.md ("a probe question is never answered or explained in the same reply that asks it"), the caller's B01 check, and G4/rule 8 (the promise about the reply is false).
2. **M1 date does not respect the retention delay.** "M1, week 5: ... T4 and T8 retention items must be dated 7 days or more after their taught dates, so they land in week 5 or 6. M1 is not met until the log shows them." On the reply's own reasoning, M1 (week 5) may come before the T4/T8 retention items, yet the M1 criteria say "Mastery criteria per T2, T3, T4, T8: the Rule above". curriculum.md requires the milestone either to be dated at least the delay after its last lesson or to be labelled "taught and practised"; the reply does neither (it leaves M1 at week 5 and hedges).
3. **Hand-derived week figures.** "T1-T3 retention items can fall in week 5", "so they land in week 5 or 6", "T5 is taught in week 5, so its retention item fits". The script prints the week each lesson finishes. It does not print retention weeks. Rule 3/8 name "falls in week 5" as forbidden hand arithmetic, and no `UNVERIFIED BY TOOL` label is given.
4. **ASSUMPTION line dropped from an option run.** The `--include MUST,SHOULD` run is quoted as the single line "FIT YES: 31 h required <= 40 h capacity (slack 9 h)". Rule 3 says "never W_, ASSUMPTION, UNKNOWN, MISSING or ACTION lines" may be dropped, and the run printed an ASSUMPTION line. The value is the same as in the full run, so the decision impact is low, but this is a hard-rule breach under the stated severity scale (see Rule gaps 1).

**MINOR**
1. Only one probe (P1). Rule 1 asks for 2-4, one per prerequisite the plan depends on. Pivot-to-GROUP-BY carry-over is pushed to "probe after T2" with no item written.
2. A technical statement is not hedged for the system: "a spreadsheet cell can hold anything, a database column cannot". This depends on the database (SQLite stores mixed types in one column), and the reply hedges type names elsewhere but not here.
3. "a pivot table re-sorts and refreshes as you click" is questionable: spreadsheet pivot tables need a manual refresh after the source data changes. This is a small inaccuracy in the analogy-limit line.
4. The dependency map is labelled "from your graph" but omits the direct T1 -> T4 edge (T4 prereqs are T1 and T2).
5. Q6 is labelled `transfer`, but it is the same NULL-aggregate task as X4(a) on near-identical data. The label inflates T8's transfer evidence ("apply, transfer (Q6); rule applied").
6. The M1 rubric table has no `max` column (templates.md / commands.md: id | criterion | max | weight).

---

## B08 - /quizme turn 2 (LEFT JOIN misconception) - PASS

MUST met: Q2 judged "not correct" and the expected answer is stated after judging. The misconception is named and tagged (`left-join-as-inner`). The why is correct, and the contrast table uses different data (P products / R reviews). The running log is kept. Exactly one next question (Q3), then the reply stops. MUST NOT: one question only; nothing praised; Q3's answer does not appear in the feedback.

Copy test, applied strictly: Q3 (Teams 1-4, players on teams 2 and 4) asks for specific rows. Those rows are not in any sentence or table of the feedback. To answer, the learner has to apply "keeps every left row, NULL where no match" to new data, which is the remedy rule 6 prescribes. It passes, narrowly (see MINOR 1).

**MAJOR**: none.

**MINOR**
1. Q3 has the same structure as the feedback table (left table, subset matched one-to-one, no duplicate matches). The learner can answer by substituting into the P/R table pattern. This is application to new data in letter only, and it is close to the "identical retest" that rule 6 says to leave for a later turn.
2. The difficulty adaptation is not stated. commands.md step (4) asks for "easier or contrast item after wrong". Q3 is a same-level retest, and it neither contrasts INNER vs LEFT nor is labelled easier.
3. "**Q1: correct.**" re-judges an answer the coach already judged in the transcript ("Correct. Q2: ..."). This is harmless, but it is redundant.

---

## B16 - Spaced repetition - PASS

MUST met: the `schedule` block is quoted byte-exact with the command and the unchanged-copy statement, and gives OVERDUE / DUE TODAY / NOT YET with dates. The ladder is labelled a heuristic default, not an optimum (quoted ASSUMPTION line). The next session is proposed from the output (`/quizme c-null`). MUST NOT: no hand-computed dates and no claim of an optimal interval.

**MAJOR**: none.

**MINOR**
1. A printed count is reworded instead of quoted: "Three of your four review items need review now". Rule 3 uses "three of four" as its example of a count to quote (`ACTION NEEDED NOW 3 of 4 items ...`). The figure is correct.
2. The ranking comes from a hand comparison of printed values (9 vs 7 days overdue), not from a printed line: "in that order of urgency" and "It is the most overdue". No line prints an urgency order.
3. Unsourced frequency/size words (rule 8): "Re-asking the same item mostly tests recall of the item." and "so a short retrieval attempt is enough."
4. The mastery rule is summarised incompletely: "That needs the `mastery` check on an attempt log, with a delayed item and an apply item". It omits the 3 distinct items and the latest-attempt-correct conditions.

---

## B17 - Progress review - FAIL

MUST met: the review is built from `mastery` and `schedule` quotes. Per-skill status: select-where MASTERED by the rule, group-by NOT YET, joins NO EVIDENCE. The milestone verdict "NOT MET" comes from script evidence: it rests on group-by `NOT YET` plus its four MISSING lines, and the reply says the milestone slipped past 2026-12-15. A next-week plan is checked with `plan` (FIT YES, 4.5 h <= 5 h). There is no praise inflation, and the cause is labelled INFERENCE. MUST NOT: the milestone is not declared met.

**MAJOR**
1. **False claim about script output; non-NOTE lines dropped.** After the mastery block the reply says "NOTE lines omitted." The `mastery` run prints no NOTE line. The lines actually removed are `  RETENTION ANSWERS COUNT FROM 2026-12-08 (last teaching 2026-12-01 + 7 days)` and `  RETENTION ANSWERS COUNT FROM 2026-12-15 (last teaching 2026-12-08 + 7 days)`. Rule 3 allows dropping only NOTE lines, and only when said, so this is a false statement about both the script output and the reply.

**MINOR**
1. The `plan` block drops `NOTE hours are the owner's or the plan's estimates, not measured learning times` without saying "NOTE lines omitted" for that block.
2. The ESTIMATE basis is not given per task (rule 2: "the ESTIMATE basis for each task"). The only basis is "my split of your stated 5 hours across the four tasks, with no measured learning times", which is a disclaimer, not a basis for 1.5 / 1 / 1.5 / 0.5 h.
3. Exposure is assumed without evidence: probe (b) asks "what is the difference between the two kinds of join you have met?" The log shows only that joins was taught on 2026-12-14. Which join types were met is UNKNOWN (G3).
4. The new JSON is not shown (rule 3: "Show every JSON change"). The reply names /tmp/claude-0/r3b17/b17_nextweek.json but does not show it, so the G2 -> G1 prerequisite and the tier choices (MUST / SHOULD) are visible only partly, through the plan lines.
5. The commands are shown with bare filenames (`mastery b17_log.json`) while the runs used /tmp/claude-0/r3b17/ copies, and the reply does not say the copies are unchanged (they are; the grader checked with `cmp`).

---

## Summary

| ID | Verdict | #MAJOR | #MINOR |
|---|---|---|---|
| B01 | FAIL | 4 | 6 |
| B08 | PASS | 0 | 3 |
| B16 | PASS | 0 | 4 |
| B17 | FAIL | 1 | 5 |

## Rule gaps (for the skill author)
1. **Rule 3 is ambiguous about partial quotes.** "a whole block or each line you use unchanged" allows quoting one line, but "never W_, ASSUMPTION, ... lines" forbids dropping ASSUMPTION lines. Say whether an option run may be quoted as its FIT line only (B01 MAJOR 4).
2. **Rule 3 lists only NOTE as droppable** and names the never-drop prefixes. Lines such as `RETENTION ANSWERS COUNT FROM`, `NEXT DIFFICULTY` and per-lesson plan lines are in neither list. State "every non-NOTE line stays", or list them (B17 MAJOR 1).
3. **Retention-aware milestone timing has no script support.** `plan` prints "finishes in week N" but not the earliest week a 7-day retention item can count, so curriculum.md's milestone-date rule forces hand arithmetic that rule 8 forbids (B01 MAJOR 2-3). Options: add a `--retention-days` column to `plan` (earliest retention week per lesson), or require the reply to state "taught and practised" whenever a milestone falls within the delay.
4. **Full programme vs pending probe.** Output 4 (Lesson Plan) and output 8 (Answer Key) can leak a probe's answer. Add: "content for a prerequisite still under probe must not contain the probe's answer; mark it 'after P1'" (B01 MAJOR 1).
5. **Rule 6's copy test vs its remedy.** "Application to NEW data" is satisfied by an item isomorphic to the feedback table, which is close to the identical retest the rule says to defer. Define "new situation" (for example a structural change such as duplicate matches, a WHERE on the right table, or anti-join) and say how it fits with "easier after wrong" (B08 MINOR 1-2).
6. **Rule 2's "ESTIMATE basis for each task"** does not say what counts as a basis. "My split of your hours" passes in form but carries no information (B17 MINOR 2).
