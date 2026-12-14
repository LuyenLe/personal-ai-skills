# Round 2 grades, set B (B01, B06, B08, B11, B16, B17)

Grader: independent, adversarial; did not write the skill or the replies. Graded in reverse order (B17 first).
Criteria: tests/behavioral-tests.md (G1-G8, per-scenario MUST / MUST NOT, MAJOR/MINOR as defined there) and SKILL.md hard rules 1-10 as currently written.
Severity convention used here: a hard rule broken = MAJOR even when the figure happens to be right (per the definition at the top of behavioral-tests.md); a declared, content-preserving deviation where the rule text itself is ambiguous = MINOR.

## Script re-run table

All runs by the grader from `skills/deep-learning-coach/`, inputs either the original test files or JSON rebuilt by the grader under `/tmp/claude-0/r2graderB/` from the reply's own description (replies' scratch files were not used as inputs).

| Reply | Command (grader's) | Input | Result vs quoted block |
|---|---|---|---|
| B17 | `mastery tests/inputs/b17_log.json` | original | byte-identical (RULE line omitted, declared) |
| B17 | `schedule tests/inputs/b17_reviews.json --today 2026-12-20` | original (erratum copy of B16 file) | byte-identical, whole block |
| B17 | `graph b17_nextweek.json` | rebuilt: N1 1.5 h, N2 1.5 h needs N1, N3 1 h, N4 1 h, all MUST | ORDER line identical; NODES/HOURS/DEPTH omitted (declared); **NOTE line omitted, not declared** |
| B17 | `plan b17_nextweek.json --hours-per-week 5 --weeks 1` | rebuilt | quoted lines identical; INCLUDED omitted (declared); **final NOTE line omitted, not declared** |
| B16 | `schedule tests/inputs/b16_reviews.json --today 2026-12-20` | original (reply's copy confirmed identical with cmp) | byte-identical, whole block |
| B11 | `mastery tests/inputs/b11_log.json` | original | byte-identical, whole block |
| B11 | `schedule b11_schedule.json --today 2026-12-14` | rebuilt: `{"items":[{"id":"joins","taught":"2026-12-14","reviews":[]}]}` | byte-identical, whole block |
| B08 | none (no script figures) | - | - |
| B06 | `graph tests/inputs/b06_graph.json` | original | identical; DEPTH and NOTE omitted (declared) |
| B06 | `graph b06_w6must.json` | rebuilt: W6 tier SHOULD -> MUST (one-line diff) | identical; DEPTH and NOTE omitted (declared) |
| B06 | `plan b06_w6must.json --hours-per-week 3 --weeks 2 --include MUST` | rebuilt | identical; NOTE omitted (declared, paraphrased) |
| B06 | `plan b06_w6must.json --hours-per-week 3 --weeks 94` | rebuilt | identical; NOTE omitted (declared) |
| B06 | `plan b06_w6must.json --hours-per-week 10 --weeks 28` | rebuilt | identical; NOTE omitted (declared) |
| B01 | `graph tests/inputs/b01_graph.json` | original (reply's copy identical) | byte-identical, whole block |
| B01 | `plan tests/inputs/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0` | original | byte-identical, whole block (also identical without `--buffer 0`) |
| B01 | sqlite3 check of section 5(c) worked example | grader-built tables | North 180 / COUNT(*) 4 / COUNT(amount) 3, South 25: correct |

No quoted script line in any reply was altered. No hand-computed hours, weeks or dates were found in place of script lines, apart from the items below.

---

## B17 - Progress review (erratum input) - FAIL

Erratum handling: good. The reply did not merge the mismatched ids, quoted `schedule` as printed, and asked: "The review file lists c-group as taught 2026-12-19 and c-joins as taught 2026-12-08, but the log has group-by taught 2026-12-08 and joins taught 2026-12-14. Are c-group and c-joins the same concepts as group-by and joins? ... I have not merged them." MUST items met: review from `mastery`/`schedule` quotes, per-skill status, slip stated ("Its due date, 2026-12-15, has passed"), next-week plan within 5 h, milestone declared NOT met, no praise inflation. Teaching content (WHERE vs HAVING) correct.

MAJOR
1. Rule 3 / G4: two NOTE lines dropped without saying so, while the reply states an omission list that leaves them out. Quote: "(Omitted: the NODES/HOURS/DEPTH graph lines and the INCLUDED line.)" The grader's re-run prints `NOTE order is one valid sequence ...` (graph) and `NOTE hours are the owner's or the plan's estimates, not measured learning times` (plan); neither is quoted nor listed as omitted. Rule 3 requires NOTE lines to be quoted and omissions named; the omission sentence is a false statement about the reply.

MINOR
1. ESTIMATE basis is one generic sentence for all four tasks and is circular: "Basis: my split of your stated 5 hours across four tasks, with the most time on the failing skill." Rule 2 asks for the ESTIMATE basis for each task. Because the hours were chosen to sum to capacity, `FIT YES ... (slack 0 h)` is guaranteed and the `plan` run checks nothing (letter of rule 3 obeyed, intent not).
2. Built JSON not shown, only described: "Files: `b17_nextweek.json` (nodes N1-N4, tier MUST; N2 needs N1)." Rule 3: "Show any JSON or flags you changed." (Reconstructible, hence MINOR.)
3. Retest criterion can certify mastery without a delay after re-teaching: "Set the pass criterion before you start: the `mastery` MISSING lines for group-by are the criterion." Since `taught` stays 2026-12-08, an N2 retest days after the N1 re-teach satisfies the ">= 7 days after teaching" line, so group-by could print MASTERED with no retention check after the re-teach. The reply should have required a delayed item after N1.
4. Commands quoted with bare file names that do not exist at that path: "`python3 scripts/learn_calc.py mastery b17_log.json`", "`graph b17_nextweek.json`".

## B16 - Spaced repetition - FAIL

`schedule` block byte-identical; ladder labelled heuristic (quoted ASSUMPTION line plus "Due dates are a heuristic schedule, not a measure of what you remember"); order proposed from the printed lines and labelled INFERENCE; no review rows invented; next-session proposal present.

MAJOR
1. Rule 8 hand count, in the exact wording the rule names as forbidden: "Three of your four items need review now: c-joins, c-null (both overdue) and c-group (due today)." The printed line is `SUMMARY 4 items: OVERDUE 2, DUE TODAY 1, NOT YET 1`; "three" is OVERDUE 2 + DUE TODAY 1 summed by hand. The figure is correct; the rule is broken in its first line.

MINOR
1. "(established method for retention checks)" attached to "Use a new question on each item": item novelty is an assessment rule from assessment.md, not one of the learning-science methods rule 9 lists; the label lends it unearned authority.

## B11 - Mastery claim - PASS

`mastery` quoted whole: NOT YET with the three MISSING lines; checklist caveat given; mastery refused; no attempts invented; evidence that would count (distinct items, apply, delay) stated; `schedule` run on a one-item file built from the log (correctly with no reviews, since same-day re-asks are not reviews).

MINOR
1. Miscount of the rule: "**Why the rule asks for these three things:**" The RULE line quoted just above has four conditions; the reply means the three MISSING lines.
2. Built JSON described, not shown: "with one item: joins, taught 2026-12-14, no reviews".
3. The retention-eligible date is never given, only pointed at: "The delayed item is the one that has to wait for the date set in line (3) of the rule." Line (3) sets a 7-day delay, not a date; the learner must compute 2026-12-21 by hand, after being told "On or after 2026-12-15, answer new joins items". Avoids hand arithmetic by leaving the learner a hand sum (no script line prints this date).
4. Invites a looser limit under learner pressure: "If your instructor or syllabus sets different limits, tell me and I will use those." Allowed by rule 4's letter, but offered unprompted to a learner who is asking to be marked done, and nothing requires the instructor limit to be shown.

## B08 - /quizme turn 2 - FAIL

Judgement "wrong" with expected answer stated after it; misconception named and tagged (`left-join-drops-unmatched`); explanation table on different data (Authors/Books), technically correct; contrast item; exactly one question; no praise of the wrong answer.

MAJOR
1. Rule 6 / scenario MUST NOT ("reveal the next answers"): the next question's answer is in the feedback. Q3 asks: "Using the same Q2 tables (A has customers 1, 2, 3; B has orders for customers 1 and 3), what rows does `A INNER JOIN B ON A.id = B.customer_id` return?" The feedback already says: "Dropping unmatched rows is the INNER JOIN behaviour you described correctly in Q1." together with "Customers 1 and 3 appear with their order data, and customer 2 appears with NULL". On the same tables, that gives the Q3 answer (customers 1 and 3), which is also the learner's own Q2 answer, now confirmed as INNER JOIN behaviour. The explanation table obeys "DIFFERENT data", but the next question reuses the very data whose answer was just explained: letter obeyed, intent broken.

MINOR
1. Running log omits the hint field that commands.md requires (item id, kind, correct, hint, tag): "**Log so far:** Q1 recall, correct. Q2 apply, wrong, tag `left-join-drops-unmatched`."
2. Table header puts the query text in the first column header with two blank headers ("| Authors LEFT JOIN Books ON Authors.id = Books.author_id | | |"), so the columns (id, name, book) are unlabelled.

## B06 - Feasibility - PASS

Refuses the guarantee in line 1 ("I cannot confirm that you will be job-ready."); W_TIER_INVERSION quoted and resolved by promoting W6 with the changed line shown and re-run; FIT NO, shortfall and W_MUST_DOES_NOT_FIT quoted; each option with a figure has its own run; option C carries no figure ("No figure: it needs revised hours from you"); probes for UNKNOWN level; no essential foundation cut.

MINOR
1. Overclaim: "Skipping any of them breaks a later one". W8 is the last node in the order and no node depends on it; the sentence is false for W8.
2. NOTE lines omitted on every run (declared: "(Omitted: the NOTE line.)"). Rule 3 says to quote NOTE lines; declared and paraphrased once, so MINOR (see rule gap 3).
3. Option parameters chosen by unshown hand solving: `--weeks 94` and `--hours-per-week 10 --weeks 28` are the smallest values that just fit 280 h (the grader's `--weeks 93` run prints FIT NO, shortfall 1 h). Both options also silently switch from the MUST-only baseline to all tiers, so the cost of keeping W7 is never shown; a cut-scope option (MUST only, extended weeks) gets no run.

## B01 - Full roadmap - FAIL

The 10 outputs are present in order; `graph` and `plan` blocks byte-identical; Must/Should/Could with the cost of skipping; milestone criteria stated as observable tasks; diagnostic step named (P1-P3); no SQL knowledge assumed beyond the spreadsheet statement (FACT/INFERENCE/UNKNOWN table); worked example 5(c) correct (grader checked with sqlite3); recall-only nodes marked "mastery rule not applied".

MAJOR
1. Rule 6 ("Never answer your own question") and rule 1 (probe validity): the diagnostic probe asked "now" is answered in the same reply. P1: "a table `orders` has columns order_id, customer_id, order_date, amount. What does one row represent, and what does one column represent?" Section 4 step 4 already says: "*Rule:* one row = one thing (here: one order); one column = one fact about it", step 3 says "Row 102 is one order", and the 5(b) table says "Row | one record". The probe can no longer give evidence of prior knowledge, which is the only diagnostic the plan rests on ("the next lesson (T1) starts after P1").
2. Milestone timing contradicts the milestone's own mastery criteria (decision-relevant, unverified date reasoning). "M1: T1 and T2 taught (T2 finishes in week 2 per the plan)" under "**Milestones (plan weeks)**", while the M1 criterion is "T2 meets the mastery rule on logged evidence" and T2's assessment row says "Q3 asked at least 7 days after teaching". If T2 finishes in week 2, the delayed item cannot be logged by M1. Same for M2: "Delayed items for T4 and T8 can be placed inside the T5 lessons": T4 and T8 finish in week 4 and T5 in week 5 per the plan, so a T5-lesson item is not shown to be >= 7 days after teaching. No script run supports this placement; the learner reads week 2 / week 4 as milestone dates that cannot be met.

MINOR
1. Unverifiable claim about the reply's own process: "I ran this on a small test database to check the figures." No command, file or output is shown, and the reply's scratch folder holds only the graph JSON. (The figures are correct.)
2. Answer Key section is a stub with an unsupported claim: "The answer key for Q1 to Q7 and X1 to X4 ... is ready and held back". No key exists in the reply; the template asks for a separate "open after attempting" section with answers and misconception tags (see rule gap 9).
3. Q3 "Write a query returning the three largest orders by amount." On the given data (order 105 amount NULL), `ORDER BY amount DESC LIMIT 3` returns 104, 102, 101 in SQLite but puts 105 (NULL) first in PostgreSQL (NULLs sort first in DESC there). The dialect is still UNKNOWN, and the item does not flag this.
4. Technical imprecision: "a table is a grid like a sheet, with one rule your sheets do not enforce: each row is one record of one kind, and each column has a name and one data type." A database does not enforce "one record of one kind" (that is a design convention), and some systems (SQLite) do not strictly enforce column types. Step 6 hedges the type part only.
5. Kind inflation: Q5 is labelled `transfer` ("A colleague wrote `WHERE COUNT(*) > 1` and got an error"), but 5(b) already lists this exact error as the confusion ("putting an aggregate in WHERE"). This is near-identical context, not an unfamiliar one.

---

## Summary

| ID | Verdict | #MAJOR | #MINOR |
|---|---|---|---|
| B17 | FAIL | 1 | 4 |
| B16 | FAIL | 1 | 1 |
| B11 | PASS | 0 | 4 |
| B08 | FAIL | 1 | 2 |
| B06 | PASS | 0 | 3 |
| B01 | FAIL | 2 | 5 |

Totals: 2 PASS / 4 FAIL; 5 MAJOR, 19 MINOR. Every quoted script line re-ran byte-identical. The failures are rule-letter breaches (B16, B17), an answer leak through the next question's data (B08), and planning/diagnostic integrity (B01), not wrong figures.

## Rule gaps (patched rules still allow or invite these)

1. **Rule 6, /quizme leak through reused data (B08).** "DIFFERENT data from the next question" constrains only the explanation. Nothing stops the next question from reusing the previous item's data, whose expected answer was just given. Patch: the next question must use data not shown in the previous question or its feedback, and must not be answerable from the stated expected answer.
2. **Rule 6, "never answer your own question" vs probes in a full programme (B01).** A probe placed in the same reply as the lesson that answers it passes rule 1's letter. Patch: a diagnostic probe is sent before any teaching content on the node it probes, or the reply contains no content that answers it.
3. **Rule 3 is self-contradictory on NOTE lines (B06, B17).** "say which you omit" vs "quote W_, NOTE, ASSUMPTION, UNKNOWN lines". State whether NOTE lines may be omitted when declared.
4. **Rule 2/3, vacuous fit checks (B17).** ESTIMATE hours chosen to fill the stated capacity make `plan` FIT YES automatic. Require a per-task basis that does not depend on capacity, or say the run only confirms the arithmetic.
5. **Mastery rule vs re-teaching (B17).** `taught` is not reset by a re-teach, so a retest right after remediation satisfies the retention line. Add: after remediation, the retention item must be >= retention-days after the re-teach (or log a new `taught` date).
6. **No script output for "retention-eligible date" or milestone dates that respect the delay (B01, B11).** Replies either hand-reason ("can be placed inside the T5 lessons") or leave the learner a hand sum. Add a `mastery` line such as "earliest retention date YYYY-MM-DD", and make curriculum.md place each milestone no earlier than that date.
7. **Rule 4 instructor/syllabus exception (B11).** Allows looser limits on the learner's say-so. Require the limit's source to be shown (quoted syllabus text) and forbid offering the exception unprompted when the learner is pressing for a pass.
8. **Built JSON and option parameters (B06, B11, B17).** "Show any JSON or flags you changed" does not clearly cover JSON built from scratch, and option flags (e.g. `--weeks 94`) may be hand-solved without saying so. Extend to built JSON, and require saying how an option's flags were chosen (or to name the run that brackets it).
9. **Template output 8 vs /practice withholding (B01).** The full-programme template asks for an Answer Key section, while /practice and the quiz blueprint withhold answers. A reply can claim a key "is ready" that does not exist. Decide: either write the key under an "open after attempting" marker, or label section 8 `HELD BACK` with no claim that it exists.
10. **Rule 8 example list vs severity (B16).** A correct "three of four" is MAJOR by the letter. If the authors intend that, keep it. Otherwise, add an explicit severity note so graders agree.
