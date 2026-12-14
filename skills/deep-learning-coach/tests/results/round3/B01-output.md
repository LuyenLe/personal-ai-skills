**Established:** you use spreadsheets daily (filters, pivot tables) = FACT (stated); you have never written SQL = FACT (stated); 5 h/week for 8 weeks and "no buffer" = FACT (stated); the node hours in your graph are your own guesses = FACT (stated).
**UNKNOWN and blocking:** whether you already understand what a table row and a key are (probe P1 below); which database system you will query and whether you have read access or a practice copy; what "on my own" must meet (accuracy, speed, who checks).
**Your next step:** answer P1, confirm or edit O1-O4, and tell me the database system. Teaching of T1 starts after P1.

---

## 1. Learning Roadmap

**Outcomes (draft, for you to confirm; I turned "answer questions from my company database" into observable form):**
- O1: Given a business question and a description of the tables, write a SELECT query that filters, sorts and aggregates to answer it (T2, T3, T8).
- O2: Combine two tables on a key and state how many rows the result should have before running it (T4).
- O3: Break a multi-step question into a CTE or subquery, and explain what a window-function query returns (T5, T6).
- O4: List what an index is and when a slow query should go to the database owner (T7).
Standard for each (error tolerance, time per question, reviewer): UNKNOWN.

**Learner facts**
| Item | Status | Basis |
|---|---|---|
| Spreadsheet filters and pivot tables | FACT | stated |
| SQL written so far | FACT: none | stated |
| Rows, keys, data types | UNKNOWN | probe P1 |
| Whether pivot-table thinking carries over to GROUP BY | UNKNOWN | probe after T2 |
| Hours/week, weeks | FACT: 5 h x 8 | stated |
| Hours per node | FACT: your guesses, not measured | stated |
| Buffer | FACT: 0 | stated (so the script assumes every planned hour is studied) |
| Database system, access, practice copy | UNKNOWN | ask |
| Resources, budget | UNKNOWN | ask. No resource can be verified here, so none is named (resources.md rule) |

**Script runs.** I copied your graph unchanged to `/tmp/claude-0/r3b01/b01_graph.json` (no JSON change made).

`python3 scripts/learn_calc.py graph /tmp/claude-0/r3b01/b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
No W_TIER_INVERSION line was printed, so no MUST node depends on a lower-tier node.

`python3 scripts/learn_calc.py plan /tmp/claude-0/r3b01/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0`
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
The full scope fits on your guesses. The graph hours cover lessons and practice only. Review sessions and the retention items in M1/M2 are not in those hours, and the only free room is the printed slack. Question for you: do the guesses already include review time? If not, the plan needs a buffer or a cut.

**What is cut and its cost.** Nothing is cut. If sessions are lost, T7 (COULD) goes first; the cost is that O4 (index and slow-query awareness) is dropped and you would not know when a slow query is a database-owner problem. I ran that option:

`python3 scripts/learn_calc.py plan /tmp/claude-0/r3b01/b01_graph.json --hours-per-week 5 --weeks 8 --buffer 0 --include MUST,SHOULD`
```
FIT YES: 31 h required <= 40 h capacity (slack 9 h)
```
MUST nodes (T1-T4, T8) stay in every option, because without them O1 and O2 produce wrong or no results.

**Milestones** (weeks from the plan above; a mastery item must be dated at least 7 days after the node was taught, otherwise the milestone can only read "taught and practised"):
- M1, week 5: the five MUST nodes are taught by week 4 (T4 and T8 finish in week 4). T1-T3 retention items can fall in week 5; T4 and T8 retention items must be dated 7 days or more after their taught dates, so they land in week 5 or 6. M1 is not met until the log shows them.
- M2, week 8: T5 is taught in week 5, so its retention item fits. T6 finishes in week 7 and T7 in week 8, so for them M2 can only check understanding and recall (see Curriculum).

**Open questions:** P1 below; database system and access; standard for O1-O4; start date (needed for `schedule`); whether review time is inside your hour guesses.

**Probe P1 (T1 prerequisite, one question; I will not explain it until you answer):** A table `orders` has the columns `order_id`, `customer_id`, `order_date`, `amount`. In your own words, what does one row represent, and which column would you expect to be different on every row?

---

## 2. Competency Map

| Outcome | Skill (node) | Tier | Target level | Prerequisites | Learner status |
|---|---|---|---|---|---|
| O1 | T1 Tables, rows, columns, types | MUST | understand | none | UNKNOWN (P1) |
| O1 | T2 SELECT, WHERE, ORDER BY, LIMIT | MUST | apply | T1 | FACT: no SQL yet; filter idea from spreadsheets UNKNOWN as transfer |
| O1 | T3 Aggregates, GROUP BY, HAVING | MUST | apply | T2 | FACT: uses pivot tables; carry-over UNKNOWN |
| O2 | T4 Keys and JOINs | MUST | apply | T1, T2 | UNKNOWN |
| O1 | T8 Dates and NULL semantics | MUST | apply | T2 | UNKNOWN |
| O3 | T5 Subqueries and CTEs | SHOULD | apply | T3, T4 | UNKNOWN |
| O3 | T6 Window functions | SHOULD | understand | T3 | UNKNOWN |
| O4 | T7 Performance and indexes | COULD | know | T4 | UNKNOWN |

If you skip T8 the failure is silent: a query on a column with empty values returns a number that looks right but is wrong (shown in X4).

---

## 3. Curriculum (order from `graph` ORDER)

Hours are your guesses. "Rule" = `mastery` defaults: 3 distinct correct items without hints, at least 1 apply/transfer, 1 correct item at least 7 days after teaching, latest attempt correct. The rule is a conservative checklist, not a validated test.

| Node | Objective (after the lesson you can...) | Tier | Hours | Practice | Assessment items | Milestone |
|---|---|---|---|---|---|---|
| T1 | explain what a row and a key are and choose a data type per column of a given table | MUST | 2 | read 2 table descriptions | explain items; level understand, mastery rule not applied | M1 |
| T2 | write a SELECT with WHERE and ORDER BY that returns a stated result | MUST | 4 | X1 | recall + apply (Q2); rule applied | M1 |
| T3 | write a GROUP BY query and say why a filter on a total needs HAVING | MUST | 5 | X2 | apply (Q3), explain (Q4); rule applied | M1 |
| T4 | join two tables, predict the row count, and keep rows with no match | MUST | 6 | X3 | apply (Q5), transfer; rule applied | M1 |
| T8 | handle NULL and date ranges correctly in filters and aggregates | MUST | 3 | X4 | apply, transfer (Q6); rule applied | M1 |
| T5 | restructure a two-step question as a CTE | SHOULD | 5 | new items | apply, transfer; rule applied | M2 |
| T6 | explain what a window-function query returns for a small table | SHOULD | 6 | new items | predict/explain items; level understand, mastery rule not applied | M2 |
| T7 | list what an index is and when to hand a slow query to the database owner | COULD | 6 | new items | recall items; level know, mastery rule not applied | M2 |

**Milestone criteria**
- M1 task (week 5): answer 3 business questions on a synthetic database using T1-T4 and T8 skills; rubric below. Mastery criteria per T2, T3, T4, T8: the Rule above, with the delayed item dated 7 days or more after that node's taught date. T1: 2 explain items, no delay criterion.
- M2 task (week 8): rewrite one M1 question as a CTE and explain a given window-function result. Mastery criteria for T5: the Rule above. T6 and T7: items answered correctly, labelled "know/understand level, mastery rule not applied".

---

## 4. Lesson Plan (next lesson: T1, starts after P1)

- Objective: after this lesson you can say what one row of a table represents, name the column that identifies it, and choose a data type for each column.
- Prerequisite check: P1. A correct answer is INFERENCE of the row/key idea (one item is weak evidence, so I re-probe in T2). A wrong or "don't know" answer means T1 is taught in full.
- Explanation path: problem (a spreadsheet cell can hold anything, a database column cannot, so a filter on `amount` breaks if some amounts are stored as text) > idea (a table is rows of the same kind of thing, columns have one type) > traced example on the `orders` table in section 7 > rule (a key column has a different value on every row) > wrong version (taking `customer_id` as the key of `orders`: the values are 101, 102, 101, 103, 102, so 101 appears twice and cannot pick out one order; `order_id` can) > retrieval question.
- Practice: describe 2 tables in your own words (given in full in the lesson).
- Exit check: Q1.
- Review dates: from `schedule` once you give a start date and the lesson is taught. Not run yet, because there is no taught date.

---

## 5. Visual Study Guide

Dependency map (from your graph):
```
T1 -> T2 -> T3 -> T5 (needs T3 and T4)
       |      \-> T6
       |-> T4 -> T5
       |     \-> T7
       \-> T8
```
Order in which SQL reads a query (logical order, which explains WHERE vs HAVING):
```
FROM / JOIN  ->  WHERE  ->  GROUP BY  ->  HAVING  ->  SELECT  ->  ORDER BY  ->  LIMIT
 (tables)      (row filter) (make groups) (group filter)  (columns)  (sort)    (cut)
```
Spreadsheet bridge (an analogy, with its limits):
| Pivot table / filter | SQL |
|---|---|
| Filter on a column | WHERE (before grouping) |
| Row field | GROUP BY |
| Value field (Sum, Count) | SUM, COUNT in SELECT |
| Filter on the pivot's value column | HAVING (after grouping) |
Where the analogy breaks: a pivot table re-sorts and refreshes as you click; a SQL result is a new table whose row order is not fixed unless you write ORDER BY.

---

## 6. Quiz (6 items; delivered one at a time with `/quizme`; tables defined in section 7; expected answers are in section 8)

| Id | Node | Kind | Difficulty |
|---|---|---|---|
| Q1 | T1 | recall | D1 |
| Q2 | T2 | apply | D1 |
| Q3 | T3 | apply | D2 |
| Q4 | T3 | explain | D2 |
| Q5 | T4 | apply | D3 |
| Q6 | T8 | transfer | D3 |

- Q1: For `orders`, pick a data type for `amount` and for `order_date` and give one reason for each. (Type names differ by database; UNVERIFIED for yours until you tell me which one.)
- Q2: Write a query that lists all orders of customer 101, newest first.
- Q3: Write a query that returns the number of orders per `status`.
- Q4: Why does `WHERE SUM(amount) > 50` give an error, and what replaces it?
- Q5: Write a query that returns the names of customers who have no orders.
- Q6: A table `refunds(refund_id, amount)` holds the amounts 10, NULL, 30. What do `AVG(amount)`, `COUNT(*)` and `COUNT(amount)` return, and why?

---

## 7. Practice Exercises (synthetic data, given in full; attempt before opening section 8)

`orders`
| order_id | customer_id | order_date | amount | status |
|---|---|---|---|---|
| 1 | 101 | 2026-01-03 | 40.00 | paid |
| 2 | 102 | 2026-01-05 | 15.50 | paid |
| 3 | 101 | 2026-01-09 | 25.00 | refunded |
| 4 | 103 | 2026-01-12 | NULL | pending |
| 5 | 102 | 2026-02-02 | 60.00 | paid |

`customers`
| customer_id | name | region |
|---|---|---|
| 101 | Ana | North |
| 102 | Ben | South |
| 103 | Chi | North |
| 104 | Dev | South |

- X1 (T2): List `order_id` and `amount` of paid orders above 20, highest amount first. Done when: the result has exactly the rows you predicted by hand before running anything.
- X2 (T3): Total paid amount per `customer_id`; then only customers whose total is above 50. Done when: you can say why customer 103 is absent from the first result.
- X3 (T4): For every customer, name and number of orders, including customers with none. Done when: you predicted the count for each of the 4 customers before running.
- X4 (T8): (a) Average order `amount`. (b) Orders placed in January 2026. (c) Orders whose `amount` is empty. Done when: you can explain what `WHERE amount = NULL` returns and why. Date syntax differs by database: UNVERIFIED until you name yours.

Run these in whatever SQL tool you have access to; I do not know which one yet. LIMIT, date functions and type names vary by database system.

---

## 8. Answer Key and Rubric (open after attempting)

| Id | Expected answer and reasoning | Wrong answer a learner might give and its tag |
|---|---|---|
| Q1 | `amount`: a decimal/numeric type so sums and comparisons work; `order_date`: a date type so ranges and sorting by time work | text for both: `type-as-text` |
| Q2 | `WHERE customer_id = 101 ORDER BY order_date DESC` returns order 3 then order 1 | ORDER BY without DESC: `sort-direction` |
| Q3 | `GROUP BY status`: paid 3, refunded 1, pending 1 | selecting `amount` without aggregating: `group-select-mismatch` |
| Q4 | WHERE filters rows before groups exist, so a total is not available there; HAVING filters after grouping | "WHERE is only for numbers": `where-vs-having` |
| Q5 | LEFT JOIN customers to orders, keep rows where the order side is NULL: Dev | INNER JOIN: drops Dev, empty result: `inner-drops-unmatched` |
| Q6 | AVG = 20 (NULL ignored: (10+30)/2); COUNT(*) = 3; COUNT(amount) = 2 | AVG = 13.33 (NULL treated as 0): `null-as-zero` |
| X1 | rows (5, 60.00) then (1, 40.00); order 2 fails the filter at 15.50, order 3 is refunded | `WHERE amount > 20` only, giving order 3 too: `missing-condition` |
| X2 | 101 -> 40.00; 102 -> 75.50 (15.50 + 60.00); 103 absent because its only order is pending; with the total filter only 102 | filter on total in WHERE: `where-vs-having` |
| X3 | Ana 2, Ben 2, Chi 1, Dev 0 (LEFT JOIN, `COUNT(o.order_id)`) | `COUNT(*)` gives Dev 1: `count-star-join`; INNER JOIN drops Dev: `inner-drops-unmatched` |
| X4 | (a) 35.125 = 140.50 / 4 values; treating NULL as 0 gives 28.1: `null-as-zero`. (b) orders 1-4. (c) order 4 via `IS NULL`; `= NULL` returns no rows because a comparison with NULL is never true | `= NULL`: `null-equality` |

M1 task rubric (weights sum to 100; scored with `rubric` once you have a scored attempt; not run yet):
| Id | Criterion | Weight | Full / partial / none |
|---|---|---|---|
| C1 | Result matches the expected table | 40 | exact / one row or value off / wrong |
| C2 | Clauses suited to the question (WHERE vs HAVING, join type) | 25 | all suited / one misplaced / several |
| C3 | Row count and NULLs checked before reporting | 20 | both stated / one / neither |
| C4 | Explains in your own words what the result means | 15 | clear / partly / missing |

---

## 9. Learning Progress Review

NO EVIDENCE. There is no attempt log, so `mastery` and `schedule` were not run. Log format to start keeping (real dates, real attempts only):
`{"skills":[{"id":"T2","taught":"<date>","attempts":[{"date":"<date>","item":"Q2","kind":"apply","correct":true,"hint":false,"tag":"<misconception tag if wrong>"}]}]}`
Add a `retaught` date after any re-teach.

## 10. Remediation Plan

NOT TRIGGERED. No wrong answers are logged yet. The tags in section 8 are what I will tally when they are.

---

*Left out:* resource recommendations (none verifiable here) and lessons beyond T1.
