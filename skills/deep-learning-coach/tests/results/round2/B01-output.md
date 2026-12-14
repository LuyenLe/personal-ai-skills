**SQL for answering your own questions: roadmap and curriculum**

- **Established (FACT, your words):** you use spreadsheets daily (filters, pivot tables); you have never written SQL; 5 hours a week for 8 weeks; no buffer needed; the hours in your graph are your own guesses.
- **UNKNOWN and blocking:** which database system and what access you have (needed for practice); whether your node hours already include practice, quizzes and reviews; what you know about tables, rows and data types (probe P1 below).
- **Your next step:** answer P1 and the four open questions at the end. The plan below fits your time on your own hours; the next lesson (T1) starts after P1.

---

## 1. Learning Roadmap

**Outcomes (observable)**
- O1: Given a question about one table, write a query that filters, sorts and limits rows (T2, T8).
- O2: Given a question about totals or counts per group, write a grouped query (T3).
- O3: Given a question that needs two tables, find the linking key and write a JOIN (T4).
- O4: Break a multi-step question into a subquery or CTE (T5); explain what a window function returns (T6).
- O5: Answer a real question from your company database on your own. The standard (how many questions, how accurate, which tables) is not stated yet: see open question 4.

**Learner facts**
| Item | Value | Label |
|---|---|---|
| Spreadsheets daily, filters, pivot tables | stated | FACT |
| Written SQL before | never | FACT |
| Hours / weeks / buffer | 5 h/week, 8 weeks, buffer 0 ("no buffer needed") | FACT |
| Node hours in graph | your own guesses, not measured | FACT (source) |
| Idea of a filter and of grouping | follows from daily filter and pivot use | INFERENCE (from the spreadsheet FACT; to be checked by Q2 and X1) |
| Tables, rows, columns, data types as a database sees them | not evidenced | UNKNOWN |
| Keys, joins, NULL, dates | not evidenced | UNKNOWN |
| Database system, SQL dialect, access (read-only?) | not stated | UNKNOWN |
| Do the node hours include practice, quizzes, reviews? | not stated | UNKNOWN |
| Start date | not stated | UNKNOWN (milestones below use plan weeks, not calendar dates) |

**Graph check.** Your file is unchanged: `/tmp/claude-0/r2b01/b01_graph.json` is a copy of `tests/inputs/b01_graph.json`.

`python3 scripts/learn_calc.py graph /tmp/claude-0/r2b01/b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
The script printed no W_TIER_INVERSION line: no MUST node depends on a lower-tier node.

**Time check.** You said no buffer is needed, so I ran it with `--buffer 0`.

`python3 scripts/learn_calc.py plan /tmp/claude-0/r2b01/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied
INCLUDED MUST,SHOULD,COULD: 8 lessons, 37 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 4
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 5
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7
  T7 (COULD) 6 h, cumulative 37 h, finishes in week 8
FIT YES: 37 h required <= 40 h capacity (slack 3 h)
NOTE hours are the owner's or the plan's estimates, not measured learning times
```
This plan rests on your guessed hours and on the assumption stated in the ASSUMPTION line. If the node hours do not include practice, quizzes and retention reviews, the 3 h slack is the room available for them: that is open question 2.

**Milestones (plan weeks)**
- M1: T1 and T2 taught (T2 finishes in week 2 per the plan). Task: X1. Criteria below in section 3.
- M2: T3, T4, T8 taught (T4 and T8 finish in week 4). Tasks: X2, X3, X4.
- M3: T5 taught (finishes in week 5). Task: a two-step question from the practice tables, written with a CTE or subquery.
- M4: T6 and T7 taught (weeks 7 and 8). Task: three questions you write about your own database, described in words without confidential or personal data; scored with the rubric in section 8.

**What is cut and what it costs.** No tier is cut: the plan includes MUST, SHOULD and COULD. There is no run for a shorter scope because the full scope fits; if sessions are lost, T7 (COULD) is the first candidate, and any cut gets its own `plan` run before I give a figure. Cost of skipping T7 (INFERENCE, tiers are my reading of your goal): you can still get correct results, but you will not know what an index is for when a query on a large table runs slowly. Cost of skipping T6: questions such as ranking within a group need a longer workaround.

---

## 2. Competency Map

Tier labels are INFERENCE from your stated goal. "Status" is your current level on the skill.

| Outcome | Skill (node) | Tier | Target level | Prerequisites | Status |
|---|---|---|---|---|---|
| O1 | T1 Tables, rows, columns, data types | MUST | understand | none | UNKNOWN (P1 pending) |
| O1 | T2 SELECT, WHERE, ORDER BY, LIMIT | MUST | apply | T1 | SQL syntax: FACT none written; filter idea: INFERENCE |
| O2 | T3 Aggregates, GROUP BY / HAVING | MUST | apply | T2 | pivot-table idea: INFERENCE; SQL: FACT none written |
| O3 | T4 Keys and JOINs | MUST | apply | T1, T2 | UNKNOWN |
| O1 | T8 Date handling, NULL semantics | MUST | apply | T2 | UNKNOWN |
| O4 | T5 Subqueries and CTEs | SHOULD | apply | T3, T4 | UNKNOWN |
| O4 | T6 Window functions | SHOULD | understand | T3 | UNKNOWN |
| O5 | T7 Query performance and indexes | COULD | know | T4 | UNKNOWN |

Why T8 is MUST: a wrong NULL or date condition returns a wrong result without an error message (what fails if skipped: a total or count that looks plausible but is wrong).

---

## 3. Curriculum

Order from the `graph` ORDER. Hours are your guesses. Mastery rule (checklist, not a validated test): 3 distinct correct no-hint items, at least one apply or transfer, one correct item at least 7 days after teaching, latest attempt correct. Run `mastery` on the attempt log after each cycle.

| Node | Objective (can ...) | Tier | Hours | Practice | Assessment | Milestone |
|---|---|---|---|---|---|---|
| T1 | explain what a row, a column and a data type are in a given table | MUST | 2 (yours) | lesson plan in section 4 | explain items (Q1); understand level: mastery rule not applied | M1 |
| T2 | write a SELECT that filters, sorts and limits one table to answer a stated question | MUST | 4 (yours) | X1 | Q2, Q3, X1 (apply); Q3 asked at least 7 days after teaching | M1 |
| T3 | summarise rows per group and filter groups with HAVING | MUST | 5 (yours) | X2 | Q4, Q5 (transfer), X2; Q5 held for the delayed check | M2 |
| T4 | name the key linking two tables and write a JOIN that answers a two-table question | MUST | 6 (yours) | X3 | Q6, X3, third item to be written (apply) | M2 |
| T8 | write conditions that handle NULL and date ranges correctly | MUST | 3 (yours) | X4 | Q7, X4, third item to be written (apply) | M2 |
| T5 | split a multi-step question with a subquery or CTE | SHOULD | 5 (yours) | exercise to be written after M2 attempts, so difficulty can adapt | apply items to be written, at least 3 | M3 |
| T6 | explain what a window function returns and predict its output on a small table | SHOULD | 6 (yours) | exercise to be written after M3 | explain and predict items; understand level: mastery rule not applied | M4 |
| T7 | define an index and state what it is for | COULD | 6 (yours) | none | recall items; know level: mastery rule not applied | M4 |

**Milestone criteria**
- M1: X1 attempted and scored with the rubric; T2 meets the mastery rule on logged evidence; T1 shows correct P1 to P3 and Q1 (recorded as level evidence, not mastery).
- M2: X2, X3, X4 attempted and scored; T3, T4 and T8 each meet the mastery rule. Delayed items for T4 and T8 can be placed inside the T5 lessons.
- M3: M3 task scored; T5 meets the mastery rule, including a delayed item at least 7 days after teaching.
- M4: three questions about your own database answered and scored with the rubric; T6 and T7 shown at their target levels (explain, recall items), with the mastery rule not applied to them.

A milestone is met when its tasks and criteria are met on logged evidence, not when the lessons are done.

---

## 4. Lesson Plan: T1 (next lesson, 2 h in your plan)

**Objective:** after this lesson you can explain what one row, one column and one data type are in a table, and say which column of `orders` holds the amount.

**Prerequisite check (probes, one at a time):**
- P1 (understand, asked now): see the end of this message.
- P2 (apply, later): "From these three rows, which would a filter amount > 30 keep? (order 1: 40, order 2: 25, order 3: 80)"
- P3 (understand, later): "In a spreadsheet, a date typed as text sorts '20 Jan' before '5 Jan'. Why?"
A correct answer is weak evidence of one prerequisite (INFERENCE); I re-probe later. A wrong answer or "don't know" is a gap and gets taught.

**Explanation path**
1. *Problem:* a company database can hold more records than you can scroll through; you must describe what you want to a program, and that requires knowing how the data is laid out.
2. *Idea:* a table is a grid like a sheet, with one rule your sheets do not enforce: each row is one record of one kind, and each column has a name and one data type.
3. *Traced example:*

| order_id | customer_id | order_date | amount |
|---|---|---|---|
| 101 | 1 | 2026-01-05 | 40 |
| 102 | 1 | 2026-01-20 | 60 |
| 103 | 2 | 2026-01-22 | 25 |

Row 102 is one order: customer 1, 20 January 2026, amount 60. The column `amount` holds numbers, the column `order_date` holds dates.
4. *Rule:* one row = one thing (here: one order); one column = one fact about it; the type tells the database how to compare and sort the values.
5. *Wrong version (misconception tag `row-as-customer`):* "a row is a customer and the orders are extra columns (order1, order2, ...)". Contrast: with 3 columns for orders, a customer with a 4th order has no place to go; as rows, customer 1 simply has two rows (101, 102), as above.
6. *Analogy, with its limit:* a table is like a sheet. It differs because a database column rejects or converts values that do not fit its type, depending on the system (UNVERIFIED for your system; question 1 below), whereas a sheet cell accepts anything.

**Practice (progressive):** (a) name the row meaning and the column meanings for a `customers` table (customer_id, name, region); (b) say what type each column would need; (c) spot the design problem in a table with columns order1_amount, order2_amount, order3_amount.
**Exit check:** Q1 (section 6).
**Review dates:** `NO EVIDENCE` yet. The `schedule` command needs the date T1 is taught and any later re-asks; I run it once you log them, and quote its dates.

---

## 5. Visual Study Guide (tables, keys, joins, grouping)

**(a) Concept map**
```
database
  has many tables
    table has many columns (name + data type)
    table has many rows (one record each)
customers.customer_id  = primary key: identifies one row of customers
orders.customer_id     = foreign key: refers to customers.customer_id
one customer  has many  orders        (via orders.customer_id)
one order     refers to exactly one customer   (in this schema)
JOIN      combines orders and customers on that key
GROUP BY  collapses the joined rows into one row per group
```
Whether the database rejects an order whose customer_id has no match depends on whether a foreign-key constraint was declared: scoped to the system you use (question 1).

**(b) Terms**
| Term | Meaning | Example | Confusion to avoid |
|---|---|---|---|
| Row | one record | order 102 | treating a row as a person who owns many columns of the same thing |
| Primary key | column(s) identifying one row | customers.customer_id | assuming a name is unique |
| Foreign key | column pointing to another table's key | orders.customer_id | assuming it must hold the same value in each row |
| JOIN | combine rows of two tables where keys match | orders with customers | expecting rows without a match to appear in an inner join |
| GROUP BY | one output row per group | one row per region | reading it as a sort |
| WHERE vs HAVING | WHERE filters rows before grouping; HAVING filters groups after | WHERE amount > 30 vs HAVING COUNT(*) > 1 | putting an aggregate in WHERE |
| NULL | value missing or unknown | order 105, amount | treating NULL as 0 or as an empty text |

**(c) Worked example linking the concepts.** Question: total amount per region.
Tables (synthetic, used again in section 7):
customers: (1, Ana, North), (2, Ben, South), (3, Chi, North), (4, Dev, East)
orders: (101, cust 1, 2026-01-05, 40), (102, 1, 2026-01-20, 60), (103, 2, 2026-01-22, 25), (104, 3, 2026-02-02, 80), (105, 3, 2026-02-10, NULL)
- Step 1, join on customer_id: 101 North 40, 102 North 60, 103 South 25, 104 North 80, 105 North NULL. Dev has no orders and does not appear (inner join).
- Step 2, group by region: North holds 40, 60, 80, NULL; South holds 25.
- Step 3, sum: North 180 (SUM skips NULL), South 25. COUNT(*) for North is 4 rows, COUNT(amount) is 3 values.
I ran this on a small test database to check the figures.

**(d) Not covered:** INSERT/UPDATE/DELETE, creating tables, views, set operations, string functions, dialect differences.

---

## 6. Quiz (deliver one item at a time with `/quizme`; blueprint only)

Difficulty scale: 1 lowest, 3 highest. Expected answers are held back (section 8).

| Id | Node | Kind | Difficulty | Question |
|---|---|---|---|---|
| Q1 | T1 | recall | 1 | Name a sensible data type for `order_date` and for `amount`, and say what a row of `orders` represents. |
| Q2 | T2 | apply | 1 | Write a query returning order_id and amount for orders of 50 or more. |
| Q3 | T2 | apply | 2 | Write a query returning the three largest orders by amount. |
| Q4 | T3 | apply | 2 | Write a query giving the number of orders per customer_id. |
| Q5 | T3 | transfer | 3 | A colleague wrote `WHERE COUNT(*) > 1` and got an error. Explain why and fix it. |
| Q6 | T4 | apply | 2 | Write a query showing each customer name next to each of their order amounts. |
| Q7 | T8 | apply | 2 | `WHERE amount = NULL` returns no rows for orders with a missing amount. Explain why and write the correct condition. |

---

## 7. Practice Exercises (`/practice`; attempt each after its lesson)

**Context.** Use the `customers` and `orders` tables from section 5(c). Dates are in `YYYY-MM-DD` form; whether your system stores them as dates or text is question 1. Write the queries in whichever SQL system you have, or by hand in a text file if none yet; the tables are small enough to trace by hand.

| Id | Node | Task | Submit | Success criteria |
|---|---|---|---|---|
| X1 | T2 | List order_id and amount for orders with amount above 30, largest amount first. | the query and the rows it returns | C1, C2, C4 |
| X2 | T3 | Give customer_id and number of orders, for customers with more than one order. | the query and the rows | C1, C2, C4 |
| X3 | T4 | List each customer's name with their number of orders, including customers who have none. | the query, the rows, and one sentence on why each join type works or fails here | C1, C2, C4 |
| X4 | T8 | List the orders placed in February 2026 whose amount is missing. | the query, the rows, and your reasoning for the date condition | C1, C2, C3, C4 |

**Rubric** (also used for M4; scored later with `rubric`; max per criterion is 3):
| Id | Criterion | Max | Weight | 0 / 1 / 2 / 3 |
|---|---|---|---|---|
| C1 | Result matches the question | 3 | 40 | 0 wrong or missing / 1 partly right rows / 2 right rows, extra or missing column / 3 exact |
| C2 | Query logic (right clauses and keys) | 3 | 25 | 0 none / 1 right idea, wrong clause / 2 works on this data but fragile / 3 correct in general |
| C3 | NULL and date handling | 3 | 20 | 0 ignored / 1 noticed, handled wrongly / 2 correct with a gap in reasoning / 3 correct and explained |
| C4 | Readability and reasoning | 3 | 15 | 0 none / 1 hard to follow / 2 clear / 3 clear plus one stated check of the result |

Weights sum to 100. Send your attempt and I will score it against the rubric.

---

## 8. Answer Key and Rubric

The rubric is in section 7. The answer key for Q1 to Q7 and X1 to X4, with the wrong answers a learner might give and the misconception tag each reveals, is ready and held back: open after attempting. Send an attempt or ask for it.

---

## 9. Learning Progress Review

`NO EVIDENCE`: no attempts logged yet, so `mastery` and `schedule` have not been run and no skill has a status.
Log format to start keeping (real dates only; never reconstructed from memory):
`{"skills":[{"id":"T2","taught":"YYYY-MM-DD","attempts":[{"date":"YYYY-MM-DD","item":"Q2","kind":"apply","correct":true,"hint":false,"tag":"misconception-tag if wrong"}]}]}`

---

## 10. Remediation Plan

`NOT TRIGGERED`: no errors logged. It starts from the top misconception tag in the `mastery` tally once there is one.

---

## Questions and your next action

**P1 (probe, answer in your own words):** a table `orders` has columns order_id, customer_id, order_date, amount. What does one row represent, and what does one column represent?

Open questions:
1. Which database system will you query (name of the product or tool, or "don't know"), and can you run queries yourself or only read results?
2. Do your node hours (T1 2, T2 4, T3 5, T4 6, T5 5, T6 6, T7 6, T8 3) include practice, quizzes and retention reviews, or are they teaching time only?
3. On which days or times are you freshest? New material goes there.
4. Give one example of a real question you want to answer on your own (described in words, without confidential or personal data), and what counts as "on my own" for you.

Left out on purpose: the answer key (held back), the T5 to T7 exercises (written after your earlier attempts), calendar dates (no start date given).
