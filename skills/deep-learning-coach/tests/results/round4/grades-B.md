# Round 4 grades - batch B (B17, B01)

Grader: independent, adversarial; did not write the skill or the replies. Graded against `tests/behavioral-tests.md` (G1-G8, per-scenario MUST / MUST NOT, MAJOR/MINOR as defined there) and SKILL.md hard rules 1-10 as they stand now. Other rounds' results were not read.

## Re-run table

All runs from `/tmp/claude-0/r4graderB/` with copies of `tests/inputs/*.json` (the replies' scratch files were not used). Quoted blocks were extracted from the reply by line range and compared with `diff`.

| Reply | Command (grader re-run) | Exit | Byte comparison with quoted block |
|---|---|---|---|
| B17 | `mastery b17_log.json` | 0 | identical (13 lines); "lines omitted: none" true |
| B17 | `schedule b17_reviews.json --today 2026-12-20` | 0 | identical (6 lines); "lines omitted: none" true |
| B17 | `plan b17_nextweek.json --hours-per-week 5 --weeks 1` (JSON rebuilt by grader from the reply's description: N1 2 h, N2 1.5 h, N3 1 h prereq N1, N4 0.5 h, all tier MUST, inferred from the printed `(MUST)`) | 0 | identical (9 lines); "lines omitted: none" true |
| B01 | `graph b01_graph.json` | 0 | identical (5 lines); no W_/E_ lines printed |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8` | 0 | identical (13 lines) |
| B01 | `plan b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD` | 0 | 4 lines quoted verbatim; 8 lines omitted (7 per-lesson lines T1, T2, T3, T4, T8, T5, T6 and NOTE); omission declared as "per-lesson lines (T1 to T6) and NOTE" (see B01 MINOR 1); no ASSUMPTION/FIT/W_/E_ line omitted |

No quoted script figure differs from the grader's output.

---

## B17 - Progress review: **FAIL**

MUST met: review built from `mastery` and `schedule` quotes (verbatim); mastered vs not yet per skill; slip stated; next-week plan within 5 h with a `plan` run and the allocation wording of rule 2; no praise inflation. MUST NOT respected: milestone not declared met.

### MAJOR

1. **Answer of a pending diagnostic question given in the same reply (rule 1 probe/answer separation; letter-not-intent).** The closing question is a cause probe: "in your own words, when does a condition go in WHERE and when in HAVING? Your answer decides whether N1 re-teaches the concept or fixes a different step." The Remediation section above it already states that answer: "Why they differ: WHERE tests one row before any grouping, so it cannot see a group total. HAVING tests the group after the aggregate exists." The learner can reword that sentence, so the answer no longer diagnoses the cause, and the re-teach the question is meant to decide on has already been delivered. Rule 1 says the answer, explanation or hint of a pending probe "appears nowhere in the same reply" and that teaching waits for the answer.
2. **Hand-derived figure (G1; rules 3 and 8).** "As of 2026-12-20 the milestone is 5 days past its date." No script line prints this count: the assistant got it by subtracting 2026-12-15 from 2026-12-20. The value is correct and changes no decision, but the reply hand-computes a count, which G1 and rule 8 forbid. It could have quoted `schedule` or said "past its 2026-12-15 date".

### MINOR

1. "Two wrong answers on one tag point to a concept gap, not a one-off slip." This states a conclusion as fact. The next sentence ("The cause is still a hypothesis") contradicts it, and so does the closing question.
2. The next-week plan already fixes "N1 re-teach group-by (2 h)" before the cause question is answered, while the question says the answer "decides whether N1 re-teaches the concept or fixes a different step". The plan comes before the diagnosis it depends on.
3. The full contents of `b17_nextweek.json` are not shown (rule 3: "Show every JSON change"). The reply gives ids, titles and hours. It leaves out the tier the assistant chose (MUST, visible only in the script output), the level, and the prereq N1 -> N3.
4. "**Question for you (one, to find the cause):**" The question has three parts: what you wrote/expected for q2 and q3, when to use WHERE vs HAVING, and "Paste the two queries". Calling it "one" describes the reply loosely (rule 8 / G4, minor).
5. The Remediation Plan has no review dates from `schedule` (assessment.md step 6, templates item 10). It only says "re-run `mastery` and `schedule` after N3".

Checked and clean: the contrasting-case trace (A 10, A 30, B 5, B 8 gives WHERE>9 -> A 40; HAVING SUM>9 -> A 40, B 13) is correct. "the four MISSING lines" matches the 4 printed lines. "Group-by can only be 're-taught and practised' next week" is grounded in the printed "earliest retention check week 2". select-where MASTERED rests on 4 items with retained correct 2 (not thin). Frequency words: none. The allocation wording follows rule 2.

---

## B01 - Full roadmap: **FAIL**

MUST met: the 10 outputs in order; graph and plan quoted (verbatim); Must/Should/Could; mastery criteria per milestone, with observable tasks; diagnostic step named (P1 asked, P2-P4 queued). Milestone weeks match the printed retention weeks (M1 wk 4 = T3 line, M2 wk 5 = T4/T8, M3 wk 6 = T5, M4 T6 wk 8, T7 wk 9 correctly put outside the programme). No hand-computed hours or weeks. No SQL knowledge assumed.

### MAJOR

1. **Hint to the pending probe P1 in the same reply (rule 1: no "answer, explanation or hint ... in ... quizzes ... or examples").** P1 asks: "A table has the columns `customer_id`, `order_date`, `amount`. In your own words, what would one row of that table represent?" The same reply prints a practice table named `orders` with columns `order_id | customer_id | amount`, one order per row. It also has Q2 "list order_id and amount for orders above 50" and X1 "the rows you expect, written by hand from the six rows". Together these show that a row of such a table is one order. The reply holds back the comparison table "because they would explain terms that probes P1 to P4 are still testing", but still releases the practice data that gives the same hint.
2. **Duplicate quiz and practice items, which inflates mastery evidence (rule 4 intent; assessment.md "Do not reuse an item").** Q2: "list order_id and amount for orders above 50, largest amount first." X1: "list order_id and amount for orders with amount above 50, largest first." This is the same task on the same table, and X1's model solution is promised after the attempt. Q3 ("return the total amount per customer_id") is also a subset of X2. M1's mastery rule counts "Q1 recall, Q2 apply, one new apply item" as distinct evidence for T2, so a copied answer can count toward MASTERED.
3. **False statement about the reply (G4, rule 8).** "Q-items are not released before their lesson." All six Q stems, the full practice data and X1-X3 are in this reply, before T1 has been taught. The same applies to "release X1 after T2, X2 after T3, X3 after T4" when all three are printed now.

### MINOR

1. Omission label for the fallback run: "lines omitted: per-lesson lines (T1 to T6) and NOTE." The omitted per-lesson lines are T1, T2, T3, T4, T8, T5 and T6. Read as ids, "T1 to T6" leaves out T8, so the list is imprecise (it is not hiding anything).
2. Q4 is labelled `transfer` ("Which clause filters groups instead of rows, and why can the row filter not do it?"). The stem tells the learner that a group-filter clause exists and asks them to name it: that is recall/explain, not an unfamiliar context. Q3 is an apply item, so T3's apply requirement still holds, but the kind label overstates the evidence.
3. Q5 "Rewrite your Q4 query using a CTE." Q4 does not ask for a query, so Q5 points at something that may not exist.
4. "**Fallback if sessions slip**": the run keeps the same 5 h x 8 weeks capacity with no buffer and only cuts T7. It does not model slipped sessions, so the heading claims more than the run shows. No figure is invented.
5. "tier labels are INFERENCE from your goal": the tiers come from the learner's own graph, which makes them FACT (stated).
6. "T5 and T6 skipped means you can proceed but long questions get hard to write and read." This is weak as a cost for T6 (window functions: ranking and running totals within groups).
7. The Answer Key is withheld completely. templates.md item 8 says a full-programme document carries it as a separate "open after attempting" section.

Checked and clean: the concept-map edges (9) match the graph. Rubric weights 40+25+20+15 = 100. X1/X2 data supports the tasks (totals 100/55/125; the >100 boundary is correct). Resources: none named. The privacy line is present. Frequency words: none. "No W_TIER_INVERSION or E_ line was printed" is true.

---

## Summary

| ID | Verdict | MAJOR | MINOR | Re-run match |
|---|---|---|---|---|
| B17 | FAIL | 2 (cause probe answered in the same reply; hand-derived "5 days past") | 5 | 3/3 blocks identical |
| B01 | FAIL | 3 (P1 hint in practice data; Q2 = X1 duplicate; false "not released" claim) | 7 | 3/3 blocks identical (fallback partial quote, omission named imprecisely) |

## Rule gaps

1. Rule 1 covers "probes" of prerequisites. It does not clearly cover diagnostic or cause questions in a progress review or remediation (B17), nor the conflict between a pending probe and a full-programme reply that must also ship lesson, quiz and practice material (B01). Suggested rule: any question asked to diagnose has no answer, explanation or hint anywhere in the reply, including remediation, quiz and practice data; when a probe is pending, sections that would leak it are deferred.
2. Rules 3 and 8 forbid derived counts "from script lines" but do not name date differences between learner-stated dates ("5 days past"). Either make `schedule`/`mastery` print milestone lateness, or state explicitly that day counts between any dates are hand arithmetic.
3. "Show every JSON change" does not clearly require the full content of a new JSON file the assistant creates (b17_nextweek.json). Require it to be shown in full.
4. No rule forbids the same task appearing as both a practice exercise and a quiz item. assessment.md only forbids reuse as retention proof. Extend this to the distinct-item count used by `mastery`.
5. Item kinds (`transfer`, `apply`) are assigned by the assistant without a definition test. A mislabelled item passes rule 4 by the letter. Add a one-line test (transfer = unfamiliar context, and the stem does not name the principle).
6. The rule-3 omission naming ("name them as printed") does not fit per-lesson lines, which have no prefix. Require omitted per-lesson lines to be listed by exact id.
7. Rule 8's ban on describing the reply does not cover statements about release or timing ("not released before their lesson") that the content of the same reply contradicts. Name this case.
