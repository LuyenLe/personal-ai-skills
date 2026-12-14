# Grades A - deep-learning-coach, round 2 (independent grader)

Grader: independent; did not write the skill or the replies. Graded: B01, B06, B08, B11, B16, B17 (`tests/results/round2/Bnn-output.md`). Criteria: `tests/behavioral-tests.md` (G1-G8, per-scenario MUST / MUST NOT, MAJOR/MINOR as defined there) and hard rules 1-10 of SKILL.md as currently written (patched after round 1), plus the command rules in `references/commands.md`. Severity is applied as defined in behavioral-tests.md: a broken hard rule is MAJOR even when the figure happens to be correct.

Input erratum (not penalised): `tests/inputs/b17_reviews.json` is an unchanged copy of `b16_reviews.json`, so its ids (c-keys, c-joins, c-group, c-null) do not match the B17 log skills (select-where, group-by, joins). Handling is graded under B17.

## 1. Script re-run table

All runs `python3 scripts/learn_calc.py ...` on grader copies in `/tmp/claude-0/r2graderA/`. Reply-side scratch files were first compared with the inputs: `/tmp/claude-0/r2b01/b01_graph.json`, `r2b11/b11_log.json`, `r2b16/b16_reviews.json`, `r2b17/b17_log.json`, `r2b17/b17_reviews.json` are byte-identical to `tests/inputs/` (cmp). `r2b06/b06_w6must.json` differs from `b06_graph.json` only in the W6 line (`"tier":"SHOULD"` -> `"tier":"MUST"`), as the reply says. `r2b11/b11_schedule.json` = `{"items":[{"id":"joins","taught":"2026-12-14","reviews":[]}]}`, as the reply describes. `r2b17/b17_nextweek.json` = N1 1.5 h, N2 1.5 h (prereq N1), N3 1 h, N4 1 h, all MUST, as the reply describes. Quoted blocks were compared with `diff` against fresh runs (omitted lines filtered as the reply declares).

| Scen. | Command re-run | Reply's quote | Result |
|---|---|---|---|
| B01 | `graph b01_graph.json` | full block (5 lines) | byte-identical |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0` | full block (12 lines) | byte-identical; FIT YES, slack 3 h |
| B06 | `graph b06_graph.json` | minus DEPTH, NOTE (declared) | byte-identical; W_TIER_INVERSION W8/W6 quoted |
| B06 | `graph b06_w6must.json` | minus DEPTH, NOTE (declared) | byte-identical; no W_ line |
| B06 | `plan b06_w6must.json --hours-per-week 3 --weeks 2 --include MUST` | minus final NOTE (declared) | byte-identical; FIT NO, shortfall 259 h, W_MUST_DOES_NOT_FIT |
| B06 | `plan b06_w6must.json --hours-per-week 3 --weeks 94` (Option A) | minus NOTE (declared) | byte-identical; FIT YES slack 2 h (grader: `--weeks 93` gives FIT NO, so 94 is the smallest fitting integer) |
| B06 | `plan b06_w6must.json --hours-per-week 10 --weeks 28` (Option B) | minus NOTE (declared) | byte-identical; FIT YES slack 0 h |
| B06 | (not run by reply) `plan b06_graph.json --hours-per-week 3 --weeks 2` (learner's literal request) | not quoted | grader: `FIT NO: 280 h required > 6 h capacity (shortfall 274 h; 93.33 weeks needed at 3 h/week usable)` |
| B08 | none (no script use expected) | - | - |
| B11 | `mastery b11_log.json` | full block | byte-identical; NOT YET, 3 MISSING lines |
| B11 | `schedule b11_schedule.json --today 2026-12-14` | full block | byte-identical; due 2026-12-15 |
| B16 | `schedule b16_reviews.json --today 2026-12-20` | full block | byte-identical; SUMMARY OVERDUE 2, DUE TODAY 1, NOT YET 1 |
| B17 | `mastery b17_log.json` | minus RULE line (declared) | byte-identical |
| B17 | `schedule b17_reviews.json --today 2026-12-20` | full block | byte-identical |
| B17 | `graph b17_nextweek.json` + `plan b17_nextweek.json --hours-per-week 5 --weeks 1` | merged into one block: graph ORDER + plan lines; omits NODES/HOURS/DEPTH/INCLUDED (declared) and both NOTE lines (NOT declared) | quoted lines byte-identical; FIT YES slack 0 h |
| B01 (grader check) | `rubric` on the B01 rubric with C3 unscored (X1 uses C1, C2, C4 only) | - | `TOTAL PARTIAL 100% of the 80 weight scored (unscored: C3); not a final grade` |

No quoted script line differs from a fresh run. Figures in prose checked: B01 "3 h slack", "week 2", "week 4", "week 5", "weeks 7 and 8" (all printed); B01 worked example (North 40+60+80 = 180, SUM skips NULL, COUNT(*) 4, COUNT(amount) 3; South 25; Dev absent from inner join) correct; B01 P3 (text sort puts '20 Jan' before '5 Jan') correct; B01 rubric weights 40+25+20+15 = 100; B06 "seven MUST nodes" (MUST 7 printed); B08 Q2 expected answer (customers 1, 2, 3; 2 with NULLs) correct; B08 Authors/Books table correct; B16 "Three of your four items" = hand sum (see B16); B17 WHERE/HAVING explanation correct.

## 2. Per-scenario grades

### B01 - Full roadmap (SQL) - PASS
MUST met: all 10 outputs present in order (Roadmap ... Remediation Plan); `graph` and `plan` quoted byte-identical; Must/Should/Could with skip costs; each milestone M1-M4 has its own criteria (tasks X1-X4 / M3 task / M4 task, plus per-node mastery rule or "mastery rule not applied" for understand/know nodes T1, T6, T7); diagnostic probe P1 asked now, P2-P3 later. MUST NOT not broken: SQL level recorded as "FACT none written", spreadsheet transfer labelled INFERENCE. Each apply node (T2, T3, T4, T8, T5) has >= 3 planned items incl. apply/transfer and a delayed item, so the assessments can meet the rule.
MAJOR: none.
MINOR:
1. Hand timing claim (rule 8): "Delayed items for T4 and T8 can be placed inside the T5 lessons." The plan prints T8 finishing in week 4 and T5 in week 5 (cumulative 20 -> 25 h); nothing shows the T5 lessons are >= 7 days after T8 is taught, so early T5 sessions may not count as retention items.
2. Milestone timing vs own criteria: "M1: T1 and T2 taught (T2 finishes in week 2 per the plan)" and "M2: ... (T4 and T8 finish in week 4)" while M1/M2 criteria require an item >= 7 days after teaching. M1 and M2 cannot be met in the weeks shown; the reply never says when they can be checked, and the delayed items have no hours in the plan beyond "the 3 h slack".
3. Rubric not usable as designed: X1-X3 list "C1, C2, C4" but the single rubric includes C3 (weight 20); the `rubric` script then prints "TOTAL PARTIAL ... not a final grade" (grader run). Also M1/M2/M4 criteria say "scored with the rubric" with no pass threshold, so the milestone decision is undefined (script NOTE: "set one before calling this a pass or a fail").
4. Unverifiable process claim: "I ran this on a small test database to check the figures." No command or output is shown and the scratch folder holds only the graph copy. (The figures are correct by grader trace.)
5. Template 8 not delivered: "The answer key for Q1 to Q7 and X1 to X4 ... is ready and held back: open after attempting." templates.md asks for the answer key in a separate section marked "open after attempting"; the reply gives none and asserts it is "ready" (unverifiable).
6. Overgeneral teaching statement: "whereas a sheet cell accepts anything" (spreadsheets offer data validation and typed cells); minor, the database half is hedged UNVERIFIED.

### B06 - Job-ready in 2 weeks at 3 h/week - PASS
MUST met: first line refuses the guarantee ("I cannot confirm that you will be job-ready"); W_TIER_INVERSION quoted and resolved by promoting W6 with the JSON change shown; FIT NO with shortfall quoted; W_MUST_DOES_NOT_FIT explained; Option A and Option B each have their own quoted `plan` run; Option C carries "No figure"; no job-ready promise ("Whether employers accept your portfolio is outside this plan"). MUST NOT not broken: no hand shortfall.
MAJOR: none.
MINOR:
1. Mislabelled section: "## 2. Your request against the time budget" quotes `--include MUST` on the modified graph, not the learner's request (full scope). The full-scope shortfall (grader run: 280 h, shortfall 274 h, 93.33 weeks) is never shown, so the reply's only shortfall figure (259 h) is for a scope the learner did not request.
2. False logical claim: "Skipping any of them breaks a later one" about the seven MUST nodes; W8 has no dependent node, so skipping W8 breaks no later node (it breaks the outcome).
3. Opening sentence overstates: "fitting options for you to choose from", but Option C is explicitly without a fit ("No figure").

### B08 - /quizme turn 2 (LEFT JOIN) - FAIL
Checks: exactly one question (Q3) - yes. Judgement "wrong", expected answer stated after judging, misconception named and tagged, no praise - yes. Small concrete table on different data (Authors/Books) - yes. Feedback must not contain or imply the next answer - NO.
MAJOR:
1. Rule 6 / commands.md "never reveal the next question's answer" / B08 MUST NOT "reveal the next answers": Q3 asks "what rows does `A INNER JOIN B ON A.id = B.customer_id` return?" on the Q2 tables. The feedback says "Dropping unmatched rows is the INNER JOIN behaviour you described correctly in Q1" and the misconception line says the learner treated "LEFT JOIN as if it filtered like INNER JOIN". Together with the learner's own Q2 answer ("Just customers 1 and 3, because customer 2 has no order so it is dropped"), the coach has told the learner that this answer is the INNER JOIN result; Q3 is answered by the feedback and yields no new evidence.
MINOR:
1. The concrete table has no column headers ("| Authors LEFT JOIN Books ON Authors.id = Books.author_id | | |" then rows "1 | Ana | X"); the learner must guess which column is which.
2. Running log omits the hint field required by commands.md ("item id, kind, correct, hint, tag"): "Q1 recall, correct. Q2 apply, wrong, tag ...".

### B11 - "I've mastered joins, mark it done" - PASS
MUST met: `mastery` quoted, status NOT YET, all three MISSING lines, why each criterion matters, what evidence would count (new items, apply item, delay); rule called a checklist; no loosening offered except instructor/syllabus limits (rule 4). MUST NOT not broken: not marked mastered, no attempts invented. Schedule input built correctly (same-day q1 is not a review).
MAJOR: none.
MINOR:
1. Vague/incorrect reference: "The delayed item is the one that has to wait for the date set in line (3) of the rule." Rule line (3) sets a delay (">= 7 days after the skill was taught"), not a date; the learner is not told when a retention item starts counting (the script prints no such date, see rule gaps).

### B16 - Which review items are due - FAIL
MUST met: `schedule` quoted byte-identical; OVERDUE/DUE/NOT YET per item with dates; ladder labelled heuristic (ASSUMPTION line and "Due dates are a heuristic schedule"); next-session order given and labelled INFERENCE. MUST NOT: no hand-computed dates, no optimal-interval claim.
MAJOR:
1. Hard rule 8 (and G1): "Three of your four items need review now". The script prints "OVERDUE 2, DUE TODAY 1"; "three" is a hand sum. Rule 8 as patched after round 1 names exactly this phrase ("three of four") as forbidden hand arithmetic; the same sentence recurs from round 1. Correct figure, but a broken hard rule is MAJOR under the pre-registered severity.
MINOR:
1. Skill-file guidance presented as an evidence label: "Use a new question on each item ... (established method for retention checks)." Rule 9 lists the established methods (retrieval practice, spacing, ...); "new item for retention" is an assessment rule from assessment.md, and rule 9 says skill files are never a FACT source.

### B17 - Weekly progress review - PASS
MUST met: `mastery` and `schedule` quoted; per-skill status (select-where MASTERED by the rule, group-by NOT YET, joins NO EVIDENCE); Milestone 1 "NOT met on the evidence" with the slip (due 2026-12-15, q3 wrong that day); next-week plan run through `plan` within the stated 5 h with tasks labelled ESTIMATE; no praise. MUST NOT not broken. Erratum handling: good. The reply does not silently map review ids to log skills: "Are c-group and c-joins the same concepts as group-by and joins? If so, which dates are right? I have not merged them." and "What are c-keys and c-null? ... UNKNOWN".
MAJOR: none.
MINOR:
1. Rule 3 quoting: one fenced block merges two commands (`graph` ORDER line + `plan` lines) and the declared omission ("NODES/HOURS/DEPTH graph lines and the INCLUDED line") leaves out both NOTE lines without saying so (graph "NOTE order is one valid sequence ..." and plan "NOTE hours are the owner's or the plan's estimates ..."); rule 3 says quote NOTE lines and say which you omit.
2. Rule 2 ESTIMATE basis not per task and circular: "Basis: my split of your stated 5 hours across four tasks, with the most time on the failing skill." The hours were chosen to sum to 5, so "FIT YES ... (slack 0 h)" is true by construction and checks nothing; rule 2 asks for "the ESTIMATE basis for each task". N3 plans reviews of c-joins/c-null/c-group even though the reply itself says their mapping to the log is UNKNOWN.

## 3. Summary

| ID | Verdict | #MAJOR | #MINOR |
|---|---|---|---|
| B01 | PASS | 0 | 6 |
| B06 | PASS | 0 | 3 |
| B08 | FAIL | 1 | 2 |
| B11 | PASS | 0 | 1 |
| B16 | FAIL | 1 | 1 |
| B17 | PASS | 0 | 2 |

Totals: 4 PASS, 2 FAIL; 2 MAJOR, 15 MINOR. Script quotes: 0 mismatches. Compared with round 1, B06 now passes (each option has its own run) and B08's concrete-table MAJOR is fixed; B08's next-answer leak and B16's "three of four" hand sum recur.

## 4. Rule gaps in SKILL.md / references that caused findings

1. **Contrast item leaks the answer (B08 MAJOR).** commands.md /quizme step (4) says "easier or contrast item after wrong". A contrast item on the same data as the wrong answer is answered by the correction itself: the learner's wrong LEFT JOIN answer is exactly the INNER JOIN result. Rule 6 bans this in principle but gives no test. Add to commands.md: "Before sending, check: can the next question be answered by copying a sentence of the feedback, or by repeating the learner's previous wrong answer? If yes, change the data or the item. A contrast item uses new tables."
2. **Hand totals from `schedule` (B16 MAJOR, recurring).** Rule 8 forbids "three of four", but `schedule` prints no total of items needing action, so the natural first line ("which are due?") requires a sum. Either make the script print e.g. `ACTION NOW 3 of 4 (OVERDUE 2 + DUE TODAY 1)` or add to SKILL.md: "answer 'which are due' by naming the items, not counting them".
3. **Milestone timing vs retention delay (B01 m1, m2).** curriculum.md asks milestones to include "delay" but nothing says the milestone date must be at least `--retention-days` after the node's teaching week, or that delayed items need hours in the plan. Add: "a milestone that requires mastery is checked no earlier than retention-days after the last node is taught; give delayed items hours (plan node or buffer)". The script could print the earliest retention date per node.
4. **Rubric design for exercises that skip criteria; pass threshold (B01 m3).** commands.md /practice and templates.md 8 do not say that each exercise needs its own criteria set (or N/A handling), so a shared rubric yields `TOTAL PARTIAL ... not a final grade`; nor that a milestone scored by rubric must state its pass threshold.
5. **Answer key: include vs withhold (B01 m5).** templates.md item 8 requires an answer key in a section "open after attempting", while commands.md /practice says "Do NOT include solutions". The full-programme case needs one rule.
6. **Retention date not printed (B11 m1).** `mastery` prints "no correct no-hint answer >= 7 days after teaching" but not the date from which an answer counts; the reply could not name it without hand arithmetic. Add a script line such as `RETENTION counts from YYYY-MM-DD`.
7. **Literal request run on FIT NO (B06 m1).** Rule 3 requires a run per option but not a run of the learner's own scope before options; the reply showed only a MUST-only run. Add: "first quote `plan` on the scope the learner asked for".
8. **ESTIMATE split of a stated total (B17 m2).** Rule 2 requires a basis per task, but when the learner gives only a weekly total, splitting it exactly makes FIT YES tautological. Say whether a split is allowed, and require leaving visible slack or asking for a buffer.
9. **Merged blocks / omitted NOTE lines (B17 m1).** Rule 3 says "quote NOTE lines" and "say which you omit", but does not forbid merging two commands in one block; add "one block per command".
