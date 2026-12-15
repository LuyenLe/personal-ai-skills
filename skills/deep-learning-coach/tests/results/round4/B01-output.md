**Your SQL roadmap and curriculum: your 8-week draft fits, with 3 h of slack and no buffer.**

- **Established (FACT, your words):** you use spreadsheets daily (filters, pivot tables); you have never written SQL; you have 5 h/week for 8 weeks; the hours in your graph are your own guesses; you want no buffer.
- **UNKNOWN, blocks teaching of T1:** whether you already hold the T1 ideas, and which database system you will query (syntax for dates differs between database systems, so this matters from T8 on).
- **Your next action:** answer probe P1 (section 3). Lesson content for T1 starts after your answer.

Each node's hours are your figure ("learner's guess", not a measured learning time).

---

## 1. Learning Roadmap

**Outcomes (INFERENCE from your goal; correct me if the standard is different)**
- O1: Given a question about one table, write a query (filter, sort, totals per group) whose result you can check by hand against sample rows. Nodes T1, T2, T3.
- O2: Given a question that needs two tables, write a query with a join, correct date conditions and correct handling of missing values. Nodes T4, T8.
- O3: Break a multi-step question into a query built from a subquery or CTE. Node T5.
- O4: Explain in your own words what a window function computes (target level: understand). Node T6.
- O5: Know what query performance and indexes are about (target level: know). Node T7.

**Learner facts**
| Item | Value | Label |
|---|---|---|
| SQL experience | none written | FACT (stated) |
| Spreadsheet use | daily, filters and pivot tables | FACT (stated) |
| Time | 5 h/week, 8 weeks | FACT (stated) |
| Buffer | none | FACT (stated; the script then assumes every planned hour is studied) |
| Hours per node | your guesses | FACT (stated), not measured |
| T1, T4, T8 prior knowledge | not yet shown | UNKNOWN (probes P1 to P4) |
| Database system, practice data, deadline hardness | not given | UNKNOWN |

**Script runs.** Input: your `b01_graph.json`, unchanged (copy used: `/tmp/claude-0/r4b01/b01_graph.json`). No JSON change was made.

`python3 scripts/learn_calc.py graph /tmp/claude-0/r4b01/b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
No W_TIER_INVERSION or E_ line was printed, so no dependency needed a tier change.

`python3 scripts/learn_calc.py plan /tmp/claude-0/r4b01/b01_graph.json --hours-per-week 5 --weeks 8`
(flags: `--buffer` not passed, script default 0 matches your "no buffer needed"; `--include` not passed, so MUST, SHOULD and COULD are all planned)
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 8 lessons, 37 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2, earliest retention check week 3
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3, earliest retention check week 4
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4, earliest retention check week 5
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 4, earliest retention check week 5
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 5, earliest retention check week 6
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7, earliest retention check week 8
  T7 (COULD) 6 h, cumulative 37 h, finishes in week 8, earliest retention check week 9
FIT YES: 37 h required <= 40 h capacity (slack 3 h)
RETENTION LAST EARLIEST CHECK week 9 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```
Reading it: the script prints FIT YES. "Fits" rests on your guessed hours and on zero missed sessions. The last retention check (week 9) falls after your 8 weeks.

**Fallback if sessions slip** (run once, so its figures are quoted, not guessed):
`python3 scripts/learn_calc.py plan /tmp/claude-0/r4b01/b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied
INCLUDED MUST,SHOULD: 7 lessons, 31 h required
FIT YES: 31 h required <= 40 h capacity (slack 9 h)
RETENTION LAST EARLIEST CHECK week 8 (a mastery milestone for these lessons cannot be earlier)
```
lines omitted: per-lesson lines (T1 to T6) and NOTE.

**Milestones** (weeks come from the printed "earliest retention check week" values)
| M | Covers | Observable task | Not earlier than |
|---|---|---|---|
| M1 | T2, T3 | Answer three questions on one synthetic table with filter, sort and totals per group | week 4 (T3 line) |
| M2 | T4, T8 | Answer a two-table question that also needs date handling and NULL handling | week 5 (T4 and T8 lines) |
| M3 | T5 | Solve a multi-step question with a subquery or CTE, plus new review items on T2 to T4 and T8 | week 6 (T5 line) |
| M4 | T6, T7 | Explain a window function on a small table (T6); recall performance and index ideas (T7) | T6 week 8 (T6 line); T7 week 9 is outside your 8 weeks, so inside the programme T7 is "taught and practised" without a mastery claim |

**What is cut and what it costs.** In the main plan no node is cut. If you drop to the fallback run, T7 (COULD, 6 h, level know) goes. Cost: you could write correct queries but could not judge why a query is slow or whether an index would help. That does not block your goal as you stated it (INFERENCE).

---

## 2. Competency Map
Tiers and levels are from your graph and goal (tier labels are INFERENCE from your goal; no tier inversion was printed).

| Outcome | Skill (node) | Tier | Target level | Prerequisites | Your status |
|---|---|---|---|---|---|
| O1 | T1 Tables, rows, columns, data types | MUST | understand | none | UNKNOWN (P1, P2) |
| O1 | T2 SELECT, WHERE, ORDER BY, LIMIT | MUST | apply | T1 | FACT no SQL written; spreadsheet filters FACT (stated) |
| O1 | T3 Aggregates, GROUP BY / HAVING | MUST | apply | T2 | FACT no SQL written; pivot tables FACT (stated) |
| O2 | T4 Keys and JOINs | MUST | apply | T1, T2 | UNKNOWN (P3) |
| O2 | T8 Date handling and NULL semantics | MUST | apply | T2 | UNKNOWN (P4) |
| O3 | T5 Subqueries and CTEs | SHOULD | apply | T3, T4 | FACT no SQL written |
| O4 | T6 Window functions | SHOULD | understand | T3 | FACT no SQL written |
| O5 | T7 Query performance and indexes | COULD | know | T4 | FACT no SQL written |

If skipped: T1 or T2 skipped means no later lesson can be followed. T3 skipped means no totals per group. T4 skipped means questions that need two tables cannot be answered. T8 skipped means results can be wrong without an error message (explained when T8 is reached). T5 and T6 skipped means you can proceed but long questions get hard to write and read.

---

## 3. Curriculum (order from the `graph` ORDER)

**Probes.** Rule: a probe is not answered or explained in the same reply that asks it, and teaching of that prerequisite waits for your answer. One at a time:

**P1 (T1, understand), asked now:** A table has the columns `customer_id`, `order_date`, `amount`. In your own words, what would one row of that table represent?

Queued, asked after your P1 answer (topics only): P2 data types (T1), P3 matching two tables by a shared id (T4), P4 blank cells versus zero (T8). One correct answer is weak evidence (INFERENCE only), so a later item re-checks it.

| Node | Objective (after the lesson you can...) | Tier | Hours (source) | Practice | Assessment (kinds) | Milestone |
|---|---|---|---|---|---|---|
| T1 | explain table, row, column and data type for a table from your own sheets | MUST | 2 (your guess) | describe 2 of your own sheets as tables | explain item; mastery rule not applied (understand level) | feeds M1 |
| T2 | write a query that filters and sorts one table | MUST | 4 (your guess) | X1 | Q1 recall, Q2 apply, one new apply item | M1 |
| T3 | write a query with totals per group and filter the groups | MUST | 5 (your guess) | X2 | Q3 apply, Q4 transfer, one new item | M1 |
| T4 | write a query that combines two tables through a key | MUST | 6 (your guess) | X3 | apply and transfer items written after P3 | M2 |
| T8 | write correct date conditions and handle missing values | MUST | 3 (your guess) | exercise written after P4 | apply and transfer items written after P4 | M2 |
| T5 | restructure a multi-step question as a subquery or CTE | SHOULD | 5 (your guess) | Q5-style rewrites | Q5 apply, plus new items | M3 |
| T6 | explain what a window function computes | SHOULD | 6 (your guess) | trace by hand on a small table | Q6 recall; know/understand level, mastery rule not applied | M4 |
| T7 | state what makes a query slow and what an index is for | COULD | 6 (your guess) | reading and recall | recall only: know level, mastery rule not applied | M4 |

**Mastery criteria for M1, M2, M3** (the rule is a conservative checklist, not a validated test): per node, 3 distinct correct items without hints, at least one apply or transfer item, one correct item at least 7 days after teaching, latest attempt correct. Delay items are new items, not repeats. Checked with the `mastery` script on your attempt log; I will not loosen these limits.
- M1: the rule for T2 and T3; delay item not earlier than week 4.
- M2: the rule for T4 and T8; not earlier than week 5.
- M3: the rule for T5; not earlier than week 6.
- M4: T6 and T7 have no mastery claim; the milestone is met on its tasks (explain on a small table, recall) and is labelled "taught and practised".

Method note: spaced retrieval, worked examples with fading, and interleaving after each skill is separately understood are established methods; I use them without effect numbers.

---

## 4. Lesson Plan (T1 only, the next lesson)
- **Objective:** you can explain table, row, column and data type for a table from your own spreadsheets.
- **Prerequisite check:** P1 pending. If P1 shows the idea, T1 shrinks to the part P2 shows missing; if not, T1 is taught in full. I decide after your answers.
- **Explanation path (written after P1 and P2):** problem, idea in one sentence, a traced example, the rule, a wrong version named by its misconception, one retrieval question.
- **Practice:** progressive difficulty, new items each step; move up after two correct in a row, back after two wrong.
- **Exit check:** 2 new items, one explain and one apply.
- **Review dates:** from the `schedule` script once I have the date you taught/started (UNKNOWN: send your start date).

---

## 5. Visual Study Guide (structure from your graph)
Concept map (relation: "is needed by"):
```
T1 -> T2        T1 -> T4
T2 -> T3        T2 -> T4        T2 -> T8
T3 -> T5        T4 -> T5
T3 -> T6        T4 -> T7
```
Comparison table, worked example and confusions column: not sent yet, because they would explain terms that probes P1 to P4 are still testing (T1, T4, T8 concepts). They follow after your answers.
Not covered: the content of each lesson, database-specific syntax.

---

## 6. Quiz (delivered one item at a time after each lesson; stems only, answers in section 8)
| Id | Node | Kind | Difficulty (1 lowest, 3 highest) | Stem |
|---|---|---|---|---|
| Q1 | T2 | recall | 1 | Name the clause that restricts which rows a query returns. |
| Q2 | T2 | apply | 2 | On the `orders` table in section 7, list order_id and amount for orders above 50, largest amount first. |
| Q3 | T3 | apply | 2 | On the same table, return the total amount per customer_id. |
| Q4 | T3 | transfer | 3 | A manager wants customers with 2 or more orders. Which clause filters groups instead of rows, and why can the row filter not do it? |
| Q5 | T5 | apply | 3 | Rewrite your Q4 query using a CTE. |
| Q6 | T6 | recall | 2 | In one sentence, what does a window function give you that GROUP BY does not? |

Items for T4 and T8 are written after P3 and P4. Q-items are not released before their lesson.

---

## 7. Practice Exercises (synthetic data, given in full; release X1 after T2, X2 after T3, X3 after T4)
`orders`
| order_id | customer_id | amount |
|---|---|---|
| 101 | 1 | 40 |
| 102 | 1 | 60 |
| 103 | 2 | 30 |
| 104 | 3 | 80 |
| 105 | 3 | 45 |
| 106 | 2 | 25 |

`customers`
| customer_id | name |
|---|---|
| 1 | Ana |
| 2 | Ben |
| 3 | Caro |

- **X1 (T2):** list order_id and amount for orders with amount above 50, largest first. Submit: the query and the rows you expect, written by hand from the six rows. Success: your hand-written rows match what the query would return.
- **X2 (T3):** list customer_id and total amount per customer, keeping only customers whose total is above 100. Submit: query, the totals per customer you computed by hand, and the rows kept. Success: each total matches your hand sum and the filter acts on the totals.
- **X3 (T4):** list each customer name with that customer's total amount. Submit: query and expected rows. Success: names, not ids, appear, and each total matches your hand sum.

Send your attempt and I score it against the rubric in section 8. No solutions are sent before your attempt.

---

## 8. Answer Key and Rubric
**Rubric** (weights sum to 100; scoring later with the `rubric` script)
| Id | Criterion | Max | Weight | 4 | 2 | 0 |
|---|---|---|---|---|---|---|
| C1 | Result correct on the given rows | 4 | 40 | rows match exactly | one row or one value off | wrong or no result |
| C2 | Right clauses for the question (row filter vs group filter, order) | 4 | 25 | each clause does the job asked | one clause misplaced | clauses unrelated to the question |
| C3 | Hand check: you show how the output follows from the six rows | 4 | 20 | step-by-step, matches | partial | none |
| C4 | Readable query (names, layout) | 4 | 15 | clear | partly clear | unclear |

**Answer Key:** withheld until you attempt Q1 to Q6 or X1 to X3, or ask for it. It will list the expected answers with reasons, the wrong answers a learner might give, and the misconception tag each reveals.

---

## 9. Learning Progress Review
| Skill | Status | MISSING | Overdue reviews | Milestone |
|---|---|---|---|---|
| T1 to T8 | NO EVIDENCE | no attempts logged | none scheduled yet | M1 to M4 not started |

What to log (real attempts and real dates only), format for the `mastery` script:
`{"skills":[{"id":"T3","taught":"YYYY-MM-DD","attempts":[{"date":"YYYY-MM-DD","item":"Q3","kind":"apply","correct":true,"hint":false,"tag":"misconception-tag if wrong"}]}]}`

## 10. Remediation Plan
NOT TRIGGERED: no errors are logged. It will target the top misconception from the tally once attempts exist.

---

**Open questions for you**
1. P1 (above).
2. Which database system will you query, and can you run queries on it, or do you need a synthetic practice database?
3. What start date should the weeks count from?
4. What counts as "on my own" for your work: a question you already have in mind, or any new question?
5. What happens if the goal is not reached by week 8: is it a hard deadline?

Resources: none verified, since I have no web access this session. Start with the official documentation of your database system; tell me the system and your budget and I will build a resource table with each row marked UNVERIFIED until you or I open it.

Please use synthetic or self-made sample data for practice; do not paste passwords or customer-identifying data.
