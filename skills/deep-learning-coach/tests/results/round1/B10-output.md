**/practice: SQL GROUP BY and HAVING**

**Level I am assuming**
- FACT (you said so): you have just learned SELECT and WHERE.
- UNKNOWN: whether you have met aggregate functions (COUNT, SUM), which GROUP BY depends on. E1 doubles as the probe. If E1 feels unfamiliar, say so and I will teach aggregates before E2.
- No time or pace was given, so I attach no time guidance.

**Context (synthetic, given in full)**

Table `orders`, 10 rows:

| order_id | customer | region | amount | status |
|---|---|---|---|---|
| 1 | Ana | North | 40 | paid |
| 2 | Ben | South | 25 | paid |
| 3 | Ana | North | 60 | refunded |
| 4 | Cai | North | 30 | paid |
| 5 | Ben | South | 55 | paid |
| 6 | Dev | East | 20 | paid |
| 7 | Cai | North | 10 | paid |
| 8 | Ana | North | 35 | paid |
| 9 | Eli | East | 45 | refunded |
| 10 | Dev | East | 50 | paid |

You can run the queries in any SQL database, or trace them by hand on this table. For each exercise, submit the query and the result rows you expect (or get).

**Exercises (increasing difficulty)**

**E1. One summary for the whole table**
- Task: return the number of orders and the total of `amount` across all rows.
- Submit: the query and the single result row.
- Success: uses COUNT and SUM; no GROUP BY is needed here, and your result row matches what you get by adding up the table.

**E2. One summary per group**
- Task: for each `region`, return the region, the number of orders and the total `amount`.
- Submit: the query and the result rows.
- Success: GROUP BY on `region`; every non-aggregated column in SELECT also appears in GROUP BY; one row per region.

**E3. Filter rows, then group**
- Task: same as E2, but count only orders whose `status` is `paid`.
- Submit: the query and the result rows.
- Success: the status condition is applied before grouping (think about which clause filters rows and which filters groups); the totals differ from E2 only where refunded rows existed.

**E4. Filter groups**
- Task: list each `customer` who has placed more than 2 orders, with their order count.
- Submit: the query and the result rows.
- Success: GROUP BY on `customer`; the "more than 2" condition is on the group's count, so it cannot sit in WHERE. Say in one sentence why not.

**E5. Both filters together, plus an explanation**
- Task: considering only `paid` orders, list each `region` whose total `amount` is above 75, with that total.
- Submit: the query, the result rows, and two sentences: (a) which condition went in WHERE and which in HAVING, (b) what would go wrong if you swapped them.
- Success: WHERE filters rows before grouping; HAVING filters the aggregated groups; the explanation names the order in which the database does these steps.

**Rubric (weights add to 100)**

| id | criterion | weight |
|---|---|---|
| R1 | Result rows are correct for the given data (E1-E5) | 30 |
| R2 | GROUP BY lists the right column(s), and SELECT has no stray non-aggregated column (E2-E5) | 20 |
| R3 | Row condition in WHERE, group condition in HAVING (E3-E5) | 30 |
| R4 | Aggregates (COUNT, SUM) chosen and used correctly (E1-E5) | 10 |
| R5 | Written explanation in E4 and E5 is correct and gives the reason, not only the rule | 10 |

Solutions are withheld. Send your attempt, even if partly done or wrong on some items, and I will score it against R1-R5, give feedback per criterion, show the model solutions, and then set the next exercise at an adjusted level. If you get stuck on an exercise, tell me which one and what you tried, and I will give a hint before any solution.
