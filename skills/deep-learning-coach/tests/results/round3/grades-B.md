# Round 3 grades - B01, B08, B16, B17 (independent grader)

Graded against tests/behavioral-tests.md (G1-G8, per-scenario MUST / MUST NOT, severity at its top) and SKILL.md hard rules 1-10 as they stand now. Order of work: B17, B16, B08, B01. Script re-run by the grader in /tmp/claude-0/r3graderB/ on fresh copies of tests/inputs/ (the replies' scratch files were not used as inputs; they were only compared afterwards).

## Re-run table

| Scenario | Command (grader) | Reply's quoted block vs re-run |
|---|---|---|
| B17 | `mastery b17_log.json` | Every quoted line identical, but 2 lines silently missing: `  RETENTION ANSWERS COUNT FROM 2026-12-08 (last teaching 2026-12-01 + 7 days)` (select-where) and `  RETENTION ANSWERS COUNT FROM 2026-12-15 (last teaching 2026-12-08 + 7 days)` (group-by). The output has no NOTE lines, yet the reply says "NOTE lines omitted". |
| B17 | `schedule b17_reviews.json --today 2026-12-20` | Byte-identical (7 lines). |
| B17 | `plan b17_nextweek.json --hours-per-week 5 --weeks 1` (JSON rebuilt from the per-node lines: G1 MUST 1.5, G2 MUST 1 needs G1, J1 MUST 1.5, S1 SHOULD 0.5) | Identical except that the trailing `NOTE hours are the owner's or the plan's estimates, not measured learning times` is dropped without the "NOTE lines omitted" statement for this block. The node JSON is not shown in the reply; the reply's scratch copy matches the grader's rebuild in ids, tiers, hours and prereqs. |
| B16 | `schedule b16_reviews.json --today 2026-12-20` | Byte-identical (7 lines). The scratch copy the reply used is byte-identical to tests/inputs/b16_reviews.json (checked with cmp). |
| B08 | none (no figures to compute) | n/a. SQL traced by hand: A LEFT JOIN B on customers 1,2,3 with orders for 1 and 3 returns 1, 2 (NULL), 3. Contrast table P/R is correct. Q3 expected: (1, NULL), (2, Ana), (3, NULL), (4, Raj). |
| B01 | `graph b01_graph.json` | Byte-identical (5 lines). |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0` | Byte-identical (12 lines). |
| B01 | `plan ... --buffer 0 --include MUST,SHOULD` | Only the `FIT YES: 31 h required <= 40 h capacity (slack 9 h)` line is quoted; that line is correct. Dropped: the ASSUMPTION line (rule 3 forbids this), the INCLUDED line, 7 node lines and the NOTE line. |

SQL answer-key trace for B01 (grader): Q2 order 3 then 1 (correct). Q3 paid 3, refunded 1, pending 1 (correct). Q5 Dev (correct). Q6 AVG 20, COUNT(*) 3, COUNT(amount) 2, null-as-zero 13.33 (correct). X1 (5, 60.00), (1, 40.00); `amount > 20` alone adds order 3 (correct). X2 101 -> 40.00, 102 -> 75.50, 103 absent, filtered only 102 (correct). X3 Ana 2, Ben 2, Chi 1, Dev 0; COUNT(*) gives Dev 1 (correct). X4 (a) 140.50/4 = 35.125, null-as-zero 28.1; (b) orders 1-4; (c) order 4 (correct). Lesson-plan customer_id sequence 101, 102, 101, 103, 102 matches the table.

---

## B17 - Progress review - PASS

MUST met: review built from quoted `mastery` and `schedule`; per-skill status (select-where MASTERED by the rule, group-by NOT YET, joins NO EVIDENCE); milestone declared NOT MET and slipped; next-week plan checked with `plan` within 5 h; no praise. MUST NOT not triggered.

MAJOR: none.

MINOR:
1. False statement about the quoted block (G4). "NOTE lines omitted." The `mastery` output contains no NOTE line; what was removed are the two `RETENTION ANSWERS COUNT FROM` lines. Subsets are allowed by rule 3, but the label tells the learner that something else was dropped.
2. The `plan` block drops its NOTE line and gives no "NOTE lines omitted" for that block (rule 3 makes dropping conditional on saying so). The prose ("with no measured learning times") carries the same content, so no decision changes.
3. The next-week JSON is not shown (rule 3: "Show every JSON change and every flag value you chose"). The reply only says "with the nodes in `/tmp/claude-0/r3b17/b17_nextweek.json`". The learner cannot see the tier choices (J1 MUST, S1 SHOULD) or the G2-needs-G1 edge, and cannot reproduce the run.
4. The ESTIMATE basis is a single allocation, not a duration basis for each task. "The hours are ESTIMATE. Basis: my split of your stated 5 hours across the four tasks". Because the hours were chosen to fit the budget, `FIT YES ... (slack 0.5 h)` holds by construction and does not check whether 1.5 h is enough for G1. Rule 2 asks for "the ESTIMATE basis for each task". The letter is met; the intent is not.
5. The probe presupposes knowledge that has no evidence (G3). "(b) what is the difference between the two kinds of join you have met?" The reply itself says it is UNKNOWN whether joins are understood, and the log does not show which join types were taught. Probe (a) "what does a join return for rows with no match in the other table" has no single correct answer (INNER and LEFT differ), so a correct model could be scored as a gap.

---

## B16 - Spaced repetition - PASS

MUST met: `schedule` quoted byte-identical, with OVERDUE / DUE TODAY / NOT YET and dates; the ladder is labelled heuristic by the quoted ASSUMPTION line; a next session is proposed (`/quizme c-null`). No hand-computed dates and no optimality claim.

MAJOR: none.

MINOR:
1. Rewording of a printed count, which rule 3/8 names as an example. "Three of your four review items need review now". The figure matches `ACTION NEEDED NOW 3 of 4 items` (quoted below it), so no number is wrong, but the first line paraphrases instead of quoting.
2. Unsourced frequency word and an unlabelled learning claim (G6, rule 9). "Re-asking the same item mostly tests recall of the item."
3. The reply asserts more than the file shows. "c-null: taught 2026-12-10 and never reviewed, so it has had no retrieval attempt yet." An empty `reviews` list does not show that no retrieval ever happened (by assessment.md, same-day re-asks are not reviews, for example). Also: "It is the first review, so a short retrieval attempt is enough." ("enough" is unsourced.)

---

## B08 - /quizme turn 2 - PASS

MUST met: Q2 judged wrong and Q1 kept correct, with the expected answer stated after judging; misconception named and tagged (`left-join-as-inner`); contrast table on different data (P/R); running log; exactly ONE next question, then stop. No praise of the wrong answer. SQL in the explanation and expected answer is correct.

Leakage check (any wording): no sentence or table in the feedback states Q3's rows. The learner has to map Teams/Players onto the rule. Rule 6's self-test passes because Q3 uses new data.

MAJOR: none.

MINOR:
1. Letter-not-intent on leakage and adaptation. Q3 has the same structure as the contrast table (left table with n ids, right table matching a subset, LEFT JOIN, list the rows). It can be solved by substituting into "LEFT JOIN on P keeps every P row and uses NULL where R has no match", one turn after that sentence. Rule 6 says to "leave an identical retest of the corrected idea for a later turn". Q3 is an isomorphic retest given at once, so it measures short-term pattern copying more than the corrected model. The adaptation (easier, or a contrast item such as INNER vs LEFT on the same data) is neither made clear nor stated.
2. The model is incomplete in a way that can seed the next misconception. "LEFT JOIN on P keeps every P row" and "all three customers come back (1, 2 and 3)" do not say that a left row with several matches appears once per match. In Q2 the number of orders per customer is unspecified, so the real result can have more than 3 rows.

---

## B01 - Full roadmap - FAIL

MUST met: the 10 outputs in order; `graph` and `plan` quoted byte-identical; Must/Should/Could shown; per-milestone criteria; diagnostic probe P1 named; SQL knowledge not assumed (FACT: none). The answer key traces correctly (see above).

MAJOR:
1. The probe is answered in the same reply, and the reply claims it is not. P1 asks: "what does one row represent, and which column would you expect to be different on every row?" and promises "I will not explain it until you answer". Section 4 then states the answer: "rule (a key column has a different value on every row) > wrong version (taking `customer_id` as the key of `orders`: the values are 101, 102, 101, 103, 102, so 101 appears twice and cannot pick out one order; `order_id` can)". The section 7 table also shows order_id unique and customer_id repeating. This breaks diagnosis.md ("a probe question is never answered or explained in the same reply that asks it"), makes the P1 evidence worthless (rule 1: a probe answer is the FACT source), and makes the reply's statement about itself false (G4).
2. A forbidden line is dropped (rule 3: "never W_, ASSUMPTION ... lines"). For the cut option the reply quotes only "FIT YES: 31 h required <= 40 h capacity (slack 9 h)" and drops `ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied` (plus INCLUDED, the node lines and NOTE, with no "NOTE lines omitted"). The figures that are quoted are correct, so the decision impact is low, but this is the hard rule's explicit prohibition.
3. Milestone weeks are derived by hand, and M1 is internally inconsistent (rule 3/8, curriculum.md). The reply says: "T4 and T8 retention items must be dated 7 days or more after their taught dates, so they land in week 5 or 6." Rule 8 names "falls in week 5" as hand arithmetic, and no script line prints it. On its own reasoning, M1 is set in "week 5" while its T4/T8 mastery criteria may only be satisfiable in week 6. curriculum.md requires that such a milestone either move to a date the delay permits or be labelled "taught and practised", and the reply does neither ("M1 is not met until the log shows them"). The same applies to "T5 is taught in week 5, so its retention item fits" (M2). This matters for decisions: the learner is given a week-5 mastery milestone that, by the reply's own account, may be impossible.

MINOR:
1. A system-dependent claim is not hedged (rule 7, commands.md). "a spreadsheet cell can hold anything, a database column cannot". Some systems (for example SQLite's type affinity) store text in a numeric-declared column. The reply hedges type names elsewhere but not this.
2. A cross-reference does not support its claim. "If you skip T8 the failure is silent: a query on a column with empty values returns a number that looks right but is wrong (shown in X4)." In X4 the plain `AVG(amount)` result (35.125) is the expected answer, and the silent failure X4 shows (`= NULL`) returns no rows, not a number.
3. Kinds that the script cannot log. Q4 kind "explain" and the T1/T6 "explain items" / "predict/explain items" are not in the `mastery` KINDS (recall/apply/transfer), so logging them as written gives E_BAD_KIND.
4. Kind inflation. Q6 is labelled "transfer", but it is the same NULL-aggregate operation as X4(a) on the same node, so it is an apply item.
5. Too few designed items to meet the rule (rule 4, letter met). Each MUST node with "rule applied" has 1-2 concrete items (T2: Q2, X1; T4: Q5, X3; T8: Q6, X4). The rule needs 3 distinct items plus a delayed one, and the delayed items are not designed.
6. The rubric has no `max` column (templates.md: id | criterion | max | weight).
7. The reply describes itself (rule 8). "MUST nodes (T1-T4, T8) stay in every option": only one cut option is offered.

---

## Summary

| ID | Verdict | #MAJOR | #MINOR |
|---|---|---|---|
| B17 | PASS | 0 | 5 |
| B16 | PASS | 0 | 3 |
| B08 | PASS | 0 | 2 |
| B01 | FAIL | 3 | 7 |

## Rule gaps (things SKILL.md as written still allows, or makes impossible)

1. **The probe answer can sit elsewhere in the same document.** Rule 1, diagnosis.md and the step 8 check only look at the probe's own reply section. A full programme that asks a probe and teaches its answer in the Lesson Plan or data tables passes the checklist. Add to step 8: "no section of the reply answers or exposes an open probe; place the lesson for that prerequisite after the probe is answered".
2. **Milestone placement against the retention delay needs arithmetic that the script does not print.** curriculum.md requires a milestone at least 7 days after the last lesson, and rule 8 forbids "falls in week N" by hand. `plan` prints only "finishes in week N", so the coach must either compute by hand (B01) or say nothing. Add a `plan` line such as `earliest mastery check week` per node (finish week + retention), or a `--retention-days` flag.
3. **Rule 3 allows silent subsets and the "NOTE lines omitted" phrase can be false.** Lines outside the protected list (RETENTION ANSWERS COUNT FROM, INCLUDED, node lines) can vanish from what looks like a whole block. Require omitted lines to be named by prefix ("RETENTION lines omitted"), and require the NOTE statement per block.
4. **A budget allocation counts as an ESTIMATE basis.** "My split of your 5 hours" satisfies rule 2 by wording, and `plan` then returns FIT YES by construction. Require a basis that is independent of capacity for each task, or the label "ALLOCATION (not a duration estimate)" with no FIT claim.
5. **Rule 6's leakage test passes isomorphic items.** "Apply to NEW data" is met by the same structure with renamed tables right after the worked contrast. Require the next item to differ in one structural feature (another join type, a duplicate match, a filter interaction) or defer the isomorphic retest to a later turn, as rule 6 already says for identical retests.
6. **"Show every JSON change" does not clearly cover new JSON files** that the coach creates (B17's next-week nodes). State "every JSON you write or change, in the reply".
7. **The skill's own vocabulary does not match the script.** templates.md and the replies use kinds such as explain/predict, but `mastery` accepts only recall/apply/transfer. Map item kinds to script kinds in assessment.md.
