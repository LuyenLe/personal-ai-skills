**Where this stands**
- Established (FACT, your words): you use spreadsheets daily (filters, pivot tables); you have never written SQL; 5 h/week for 8 weeks; the hours in your graph are your own guesses; you want no buffer.
- UNKNOWN and not yet blocking the plan, but needed before T4 and T8: which database system you use, whether you can query it read-only, and what you already know about tables, keys and blank values.
- Next for you: answer probe Q1 at the end and confirm the draft outcomes O1-O5.

## 1. Learning Roadmap

**Outcomes (draft, INFERENCE from your goal "answer questions from my company database on my own"; please correct them)**
- O1: Given a business question and a table layout, write a query on one table that filters, sorts, groups and aggregates to answer it (T1, T2, T3, T8).
- O2: Combine two or more tables through their keys and explain why the row count changed (T4).
- O3: Split a multi-step question into subqueries or CTEs (T5).
- O4: Explain what a window function does and read one that someone else wrote (T6, target level "understand").
- O5: Name why a query may be slow and what an index is (T7, target level "know").

**Prerequisite status**
| Prerequisite | Status | Basis |
|---|---|---|
| Spreadsheet filtering and pivots | FACT | stated |
| SQL syntax | FACT: none | stated ("never written SQL") |
| Idea of filtering rows (needed for T2) | INFERENCE | from spreadsheet filters; not yet probed |
| Idea of grouping and summing (needed for T3) | INFERENCE | from pivot tables; not yet probed |
| Rows as records, keys, data types (T1, T4) | UNKNOWN | probe Q1 |
| Blank/NULL values and dates (T8) | UNKNOWN | probe later |

**Commands run** (file `tests/inputs/b01_graph.json`; a copy is in `/tmp/claude-0/b01/`)

`python3 scripts/learn_calc.py graph tests/inputs/b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
No W_TIER_INVERSION and no E_ line was printed, so no MUST node depends on a lower-tier node.

`python3 scripts/learn_calc.py plan tests/inputs/b01_graph.json --hours-per-week 5 --weeks 8`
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
`python3 scripts/learn_calc.py plan tests/inputs/b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied
INCLUDED MUST,SHOULD: 7 lessons, 31 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 4
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 5
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7
FIT YES: 31 h required <= 40 h capacity (slack 9 h)
NOTE hours are the owner's or the plan's estimates, not measured learning times
```

**Reading it**
- The full graph fits, with 3 h slack. The plan rests on your own hour guesses with buffer 0, so it assumes no missed sessions. Retention checks and re-teaching are not in those 37 h; they would come out of the 3 h slack.
- Milestones (weeks from the plan; no start date given, so no calendar dates):
  - M1, end of week 4: T1, T2, T3, T4, T8 taught (20 h). Task: answer 3 questions you pick from your own work, on a synthetic orders/customers schema, at least one needing a join and one needing a grouping. Mastery criteria per node (the script's default checklist, not a validated test): 3 distinct correct no-hint items, at least one apply or transfer item, one correct item at least 7 days after teaching. The 7-day item falls in week 5, so M1 is confirmed then, not at the end of week 4.
  - M2, end of week 5: T5 taught (25 h). Task: rewrite one nested query as CTE steps and explain each step.
  - M3, end of week 8: T6 and T7 taught (37 h). Task: answer 3 further questions end to end; T6 and T7 are checked at the levels "understand" and "know".
- Cut list if time is lost: T7 first (COULD). Cost: you can still write correct queries (O1-O3), but you would not be able to say why a query is slow or what an index changes (O5). The MUST,SHOULD run above shows that scope still fits. Nothing is cut now.
- No outcome is guaranteed: "on my own" is tested by M3 on evidence, not assumed from the hours.

## 2. Competency Map
| Outcome | Skill | Tier | Target level | Prerequisites | Status |
|---|---|---|---|---|---|
| O1 | T1 Tables, rows, columns, types | MUST | understand | none | SQL FACT: none; concept UNKNOWN |
| O1 | T2 SELECT, WHERE, ORDER BY, LIMIT | MUST | apply | T1 | syntax FACT: none; filter idea INFERENCE |
| O1 | T3 Aggregates, GROUP BY, HAVING | MUST | apply | T2 | syntax FACT: none; grouping idea INFERENCE |
| O1 | T8 Dates and NULL semantics | MUST | apply | T2 | UNKNOWN |
| O2 | T4 Keys and JOINs | MUST | apply | T1, T2 | UNKNOWN |
| O3 | T5 Subqueries and CTEs | SHOULD | apply | T3, T4 | UNKNOWN |
| O4 | T6 Window functions | SHOULD | understand | T3 | UNKNOWN |
| O5 | T7 Performance and indexes | COULD | know | T4 | UNKNOWN |

Tiers are your draft's; the test for each MUST: skipping T1-T3 blocks single-table queries; skipping T4 blocks any question that spans two tables; skipping T8 produces wrong results silently when blank values or date ranges are involved.

## 3. Curriculum (in `graph` ORDER)
Hours are your own guesses. Practice uses a small synthetic schema I supply (no real company data needed); if you have read-only access to your company database, tell me and we can add real questions later.
| Id | Objective: after this lesson you can... | Tier | Hours | Practice | Assessment | Milestone |
|---|---|---|---|---|---|---|
| T1 | explain what one row and one column of a table represent and name a column's data type | MUST | 2 (yours) | read 2 synthetic tables | 3 items, 1 apply | M1 |
| T2 | write a query that selects, filters, sorts and limits rows of one table | MUST | 4 (yours) | 5 graded questions, easy to harder | 3 items, 1 apply | M1 |
| T3 | write grouped aggregates and tell WHERE from HAVING | MUST | 5 (yours) | recreate 2 of your pivot tables as queries | 3 items, 1 apply | M1 |
| T4 | join two tables on a key and predict the row count | MUST | 6 (yours) | joins on the synthetic schema, including a mismatch case | 3 items, 1 transfer | M1 |
| T8 | handle blank (NULL) values and date filters correctly | MUST | 3 (yours) | trace queries with NULLs by hand | 3 items, 1 apply | M1 |
| T5 | restructure a two-step question as a CTE | SHOULD | 5 (yours) | rewrite nested queries | 3 items, 1 apply | M2 |
| T6 | explain and read a window function | SHOULD | 6 (yours) | read and annotate examples | 3 items, explain-type | M3 |
| T7 | state why a query is slow and what an index does | COULD | 6 (yours) | compare two query shapes | 3 recall items | M3 |

Teaching approach (established methods): start each lesson from the problem the concept solves, trace one example with concrete numbers, show a common wrong version, then retrieval questions on earlier lessons. The spreadsheet bridge (filter = WHERE, pivot = GROUP BY) is an analogy; it breaks where a pivot hides blank handling and join logic.

## Open questions
1. Which database system do you use, and can you run read-only queries on it? Date functions differ between systems (affects T8).
2. Do your hour guesses include practice time, or only reading and explanation?
3. Are O1-O5 the right outcomes, and is there a standard (for example, a report you must reproduce)?
4. Start date and sessions per week, if you want calendar dates on M1-M3.
5. Resources: none are named here because none were supplied or verified. Tell me your budget and any material your employer gives you.

**Probe Q1 (T1 and T4 depend on it; answer in your own words):** "A table has columns customer_id, order_date, amount. What would one row represent?" I will send the next probe after your answer.

Left out: Lesson Plan, Visual Study Guide, Quiz, Practice Exercises, Answer Key and Rubric, Progress Review and Remediation Plan (no attempt log exists yet, so those would read NO EVIDENCE). Say which to build next.
