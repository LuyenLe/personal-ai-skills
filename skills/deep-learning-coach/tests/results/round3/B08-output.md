**Q1: correct.** **Q2: not correct.**

Expected answer for Q2: all three customers come back (1, 2 and 3). Customers 1 and 3 appear with their order columns filled; customer 2 appears with NULL in the order columns.

**Why.** In `A LEFT JOIN B`, the table written to the left of JOIN (A) is the one whose rows are all kept. For a left row with no match in B, the database still outputs that row and fills B's columns with NULL. Your answer, "no order so it is dropped", describes INNER JOIN, which is what you correctly described in Q1.

**Misconception (logged as `left-join-as-inner`):** treating LEFT JOIN as if it drops unmatched left rows.

Contrast on different data. Table P has products 10, 20, 30. Table R has one review, for product 10.

| P.id | R.review | appears in INNER JOIN | appears in LEFT JOIN |
|---|---|---|---|
| 10 | "good" | yes | yes |
| 20 | NULL | no | yes |
| 30 | NULL | no | yes |

INNER JOIN keeps only the matched row. LEFT JOIN on P keeps every P row and uses NULL where R has no match.

**Running log**

| item | kind | correct | hint | tag |
|---|---|---|---|---|
| Q1 | recall | yes | no | - |
| Q2 | apply | no | no | left-join-as-inner |

**Q3 (new tables).** Table Teams has teams 1, 2, 3, 4. Table Players has two players: Ana on team 2 and Raj on team 4 (column `team_id`). What rows does `Teams LEFT JOIN Players ON Teams.id = Players.team_id` return? Write each row as team id and player name.
