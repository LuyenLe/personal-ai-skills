**Where this stands**
- FACT (you stated it): you use spreadsheets daily (filters, pivot tables), you have never written SQL, you have 5 h/week for 8 weeks, and the hours in your graph are your own guesses with no buffer.
- UNKNOWN and blocking the lessons: your level on rows/columns/data types, filter conditions and grouping (4 probe questions at the end), and whether you can reach your company database (database system, read access).
- Your next step: answer P1-P4 and the access questions below. The Roadmap, Competency Map and Curriculum are ready now; the outputs that depend on your answers are marked DEFERRED.

## 1. Learning Roadmap

**Outcomes (observable)**
- O1: retrieve and filter the rows you need from one table (T1, T2).
- O2: summarise a table by group, with totals, counts and averages (T3).
- O3: combine two or more tables with a join and explain which rows are kept (T4).
- O4: handle dates and missing values (NULL) without silently wrong results (T8).
- O5: answer a multi-step business question with a subquery or CTE, and read a window-function query (T5, T6).
- O6 (stretch): know what makes a query slow and when to ask for an index (T7).

**What you told me, labelled**
| Item | Value | Label |
|---|---|---|
| Spreadsheet use (filters, pivot tables) | daily | FACT (your statement); depth not shown by a work sample |
| SQL experience | none written | FACT (your statement) |
| Hours/week, weeks | 5 h, 8 weeks | FACT |
| Buffer | none | FACT (your choice; the script assumes each planned hour is studied) |
| Node hours | your guesses | FACT as your figures; they are unmeasured |
| Access to the company database | not stated | UNKNOWN |
| Rows/columns/data types (T1), filter logic (T2), grouping (T3) | not shown yet | UNKNOWN until P1-P4 |
| Keys, joins, NULL (T4, T8) | not shown yet | UNKNOWN; probed later, before T4 |

**Plan checks (script output, unchanged)**

`python3 scripts/learn_calc.py graph b01_graph.json`
```
NODES 8 (MUST 5, SHOULD 2, COULD 1)
HOURS MUST 20 | SHOULD 11 | COULD 6 | ALL 37
ORDER T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7
DEPTH T1=0 T2=1 T3=2 T4=2 T8=2 T5=3 T6=3 T7=3
NOTE order is one valid sequence (prerequisites first; among ready lessons MUST, then SHOULD, then COULD; then input order), not the only one
```
No W_TIER_INVERSION and no E_ line was printed, so the tiers in your JSON stand as written.

`python3 scripts/learn_calc.py plan b01_graph.json --hours-per-week 5 --weeks 8` (no `--buffer` flag, matching your "no buffer needed")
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
Reading it: the plan fits with the full scope, so no tier is cut. The slack is the printed 3 h. The plan has no buffer, so a missed session pushes later lessons back; the next run is a fallback for that case.

Fallback if you lose sessions: `python3 scripts/learn_calc.py plan b01_graph.json --hours-per-week 5 --weeks 8 --include MUST,SHOULD`
```
ASSUMPTION capacity = 5 h/week x 8 weeks x (1 - buffer 0) = 40 h; every planned hour is actually studied
INCLUDED MUST,SHOULD: 7 lessons, 31 h required
  T1 (MUST) 2 h, cumulative 2 h, finishes in week 1, earliest retention check week 2
  T2 (MUST) 4 h, cumulative 6 h, finishes in week 2, earliest retention check week 3
  T3 (MUST) 5 h, cumulative 11 h, finishes in week 3, earliest retention check week 4
  T4 (MUST) 6 h, cumulative 17 h, finishes in week 4, earliest retention check week 5
  T8 (MUST) 3 h, cumulative 20 h, finishes in week 4, earliest retention check week 5
  T5 (SHOULD) 5 h, cumulative 25 h, finishes in week 5, earliest retention check week 6
  T6 (SHOULD) 6 h, cumulative 31 h, finishes in week 7, earliest retention check week 8
FIT YES: 31 h required <= 40 h capacity (slack 9 h)
RETENTION LAST EARLIEST CHECK week 8 (a mastery milestone for these lessons cannot be earlier)
NOTE hours are the owner's or the plan's estimates, not measured learning times; retention check week = finish week + 1 week(s) for a 7-day delay, assuming the lesson ends at the end of its finish week
```
What dropping T7 costs: O6 (T7, target level know) is not covered. Without T7, a slow query is something you cannot yet diagnose; the other outcomes still work. No outcome is promised: these are your estimated hours.

**Milestones** (weeks come from the printed "earliest retention check week" lines)
- M1, week 4 (covers T1, T2, T3; T3's printed earliest retention check is week 4).
  - Task: from a table I supply, produce a filtered and grouped result for 3 new questions.
  - Mastery criteria per node (T1, T2, T3): 3 distinct correct no-hint items, at least 1 of kind apply or transfer, at least 1 correct item answered 7 or more days after the last teaching.
- M2, week 6 (covers T4, T8, T5; T5's printed earliest retention check is week 6).
  - Task: answer one two-table business question that needs a join, a date filter, NULL handling and a CTE or subquery.
  - Mastery criteria per node (T4, T8, T5): same three conditions as M1.
- M3, week 8 (covers T6; printed earliest retention check week 8).
  - Task: read a window-function query on new data and predict its output, then write one.
  - Mastery criteria for T6: same three conditions as M1.
- T7 (know level): its printed earliest retention check is week 9, after your 8 weeks. It is taught and recalled, not assessed against the mastery rule.
- The mastery rule is a conservative checklist, not a validated test.

**Open questions:** P1-P4 and Q-A1, Q-A2 at the end.

## 2. Competency Map
| Outcome | Skill (node) | Tier | Target level | Prerequisites | Status |
|---|---|---|---|---|---|
| O1 | T1 Tables, rows, columns, data types | MUST | understand | none | UNKNOWN (P1, P2) |
| O1 | T2 SELECT, WHERE, ORDER BY, LIMIT | MUST | apply | T1 | UNKNOWN (P3) |
| O2 | T3 Aggregates and GROUP BY / HAVING | MUST | apply | T2 | UNKNOWN (P4) |
| O3 | T4 Keys and JOINs | MUST | apply | T1, T2 | UNKNOWN (probe before T4) |
| O4 | T8 Date handling and NULL semantics | MUST | apply | T2 | UNKNOWN (probe before T8) |
| O5 | T5 Subqueries and CTEs | SHOULD | apply | T3, T4 | UNKNOWN |
| O5 | T6 Window functions | SHOULD | understand | T3 | UNKNOWN |
| O6 | T7 Query performance and indexes | COULD | know | T4 | UNKNOWN |

Tier test (what fails if skipped):
- T2, T3, T4, T8 (MUST): without them, a company question cannot be answered, or is answered wrongly without an error message (a join or NULL slip).
- T5, T6 (SHOULD): you can proceed without them, but multi-step questions then need several separate queries or a spreadsheet step.
- T7 (COULD): queries still return results; they may be slow on a large table.

## 3. Curriculum (order from `graph` ORDER: T1 > T2 > T3 > T4 > T8 > T5 > T6 > T7)
| Node | Objective (after this lesson you can...) | Tier | Hours (source) | Practice | Assessment kinds | Milestone |
|---|---|---|---|---|---|---|
| T1 | explain what a table, a row, a column and a data type are for a table you are shown, and predict what a mismatched type does to a query | MUST | 2 (your figure) | read 3 table descriptions, name the row meaning and column types | recall, explain, 1 apply item | M1 |
| T2 | write a query that selects, filters, sorts and limits rows from one table | MUST | 4 (your figure) | graded exercises: one condition, then combined conditions, then sorting | recall, apply, 1 transfer item on a new table | M1 |
| T3 | write a grouped query with totals, counts and a HAVING filter, and say what each output row stands for | MUST | 5 (your figure) | rebuild 3 pivot tables you know from your spreadsheets as queries | apply, transfer, delayed re-ask | M1 |
| T4 | choose the key that links two tables and write a join that keeps the rows you intend | MUST | 6 (your figure) | join 2 tables, then 3; predict row counts before running | apply, transfer, delayed re-ask | M2 |
| T8 | filter and group by date ranges and write NULL-safe conditions | MUST | 3 (your figure) | queries on a table with gaps in the data | apply, transfer, delayed re-ask | M2 |
| T5 | restructure a two-step question as a subquery or CTE | SHOULD | 5 (your figure) | split one long query into named steps | apply, transfer, delayed re-ask | M2 |
| T6 | explain and predict the output of a window-function query | SHOULD | 6 (your figure) | predict outputs on small tables, then write one query | explain, 1 apply item, delayed re-ask | M3 |
| T7 | list what makes a query slow and when an index is relevant | COULD | 6 (your figure) | reading query descriptions | recall items, know level, mastery rule not applied | none |

Review dates come from `schedule` once lessons are taught and a log exists (DEFERRED, see below). Practice data: synthetic tables I supply, or tables from your company database if you confirm access (Q-A1, Q-A2); do not share credentials or personal data.

## DEFERRED until you answer P1-P4
Each of these depends on the answers, so it is not written yet:
- 4. Lesson Plan (T1 or the first lesson your answers support)
- 5. Visual Study Guide
- 6. Quiz (delivered one item at a time after the probe)
- 7. Practice Exercises
- 8. Answer Key and Rubric

## 9. Learning Progress Review: NO EVIDENCE
No attempt log exists yet, so no skill has a status and `mastery` has not been run.
| Skill | Status | MISSING | Overdue reviews | Milestone |
|---|---|---|---|---|
| T1-T8 | NO EVIDENCE | not run | not run | M1, M2, M3 not started |

What to log from the first quiz on: date, item id, kind (recall / apply / transfer), correct (yes/no), hint used (yes/no), and a misconception tag when wrong. Record the date each skill was taught, and add a `retaught` date after any re-teach.

## 10. Remediation Plan: NOT TRIGGERED
No errors are logged, so no misconception tally exists. After the first quiz cycle, this section holds the top misconception, a contrasting case, new retest items with a pass criterion set beforehand, and review dates from `schedule`.

## Questions for you
Answer in your own words; "don't know" is a useful answer and is recorded as a gap, not a failure.
- **P1 (T1):** A spreadsheet tab has the columns customer_id, order_date and amount. In your own words, what does one row represent?
- **P2 (T1):** A cell shows 2026-12-01. How could you tell whether it is stored as a date or as text?
- **P3 (T2):** You need orders where amount is above 100 and the region is North or South. Write that condition in plain words or any notation you like.
- **P4 (T3):** In a pivot table, which fields would you use to get total amount per customer, and where would you place each one?
- **Q-A1:** Which database system does your company use, if you know (or "don't know")?
- **Q-A2:** Do you have, or can you request, read-only access to a few tables for practice?

I will not explain or answer P1-P4 until you reply; your answers decide whether T1 is taught or skipped and where the first lesson starts.
