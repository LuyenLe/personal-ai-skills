**Visual study guide: relational database basics (tables, primary keys, foreign keys, joins)**

Level: beginner = FACT (you stated it). Whether you have seen SQL or spreadsheets before = UNKNOWN, so nothing below assumes either. The example uses tiny synthetic data and a few SQL lines, each read out in plain words.

---

### (a) Concept map

```
DATABASE
 └─ has many TABLES                      (a table = one kind of thing, e.g. customers)
     ├─ has many COLUMNS                 (a column = one property, e.g. city)
     ├─ has many ROWS                    (a row = one record, e.g. one customer)
     ├─ has ONE PRIMARY KEY (PK)         (column(s) whose value identifies each row)
     └─ may have FOREIGN KEYS (FK)       (column whose values point at another table's PK)

customers ──1 ────────< 0..many ── orders
   PK: customer_id                    PK: order_id
                                      FK: customer_id  ──refers to──▶ customers.customer_id

JOIN = a query that lines up rows from two tables where FK value = PK value
 ├─ INNER JOIN : keep only rows that found a match on both sides
 └─ LEFT JOIN  : keep every row of the left table; fill NULL when no match
```

Relations, with direction and cardinality:
- One customer can have zero, one or many orders.
- Each order refers to exactly one customer, through `orders.customer_id`.
- The FK lives on the "many" side (orders) and points at the PK on the "one" side (customers).
- A join reads the tables; the stored tables stay unchanged.

### (b) Comparison table

| Term | Meaning | Example (data below) | Common confusion |
|---|---|---|---|
| Table | Rows and columns describing one kind of thing | `customers`, `orders` | Treating the whole database as one big spreadsheet; the point is to split things into tables and link them |
| Primary key | Column whose value is unique per row and never NULL | `customers.customer_id`: 1, 2, 3 | "The PK is just the first column." It is chosen because it identifies rows, wherever it sits. A PK value can never repeat in its own table |
| Foreign key | Column whose values must exist as PK values in another table | `orders.customer_id` points at `customers.customer_id` | Thinking an FK must be unique. In `orders`, customer 1 appears twice (orders 101 and 102), which is correct |
| Join | Query that pairs rows from two tables by a condition | `customers.customer_id = orders.customer_id` | Thinking a join changes or merges the stored tables. It builds a temporary result |
| INNER JOIN | Only rows with a match on both sides | Chi has no orders, so Chi is absent | Surprise that rows "vanish" |
| LEFT JOIN | All rows from the left table, matches where they exist, NULL otherwise | Chi appears with NULL order columns | Reading NULL as zero or empty text; NULL means "no value here" |

### (c) Worked example linking the concepts

`customers` (PK = customer_id)

| customer_id | name | city |
|---|---|---|
| 1 | Ana | Oslo |
| 2 | Ben | Rome |
| 3 | Chi | Oslo |

`orders` (PK = order_id, FK = customer_id referring to customers)

| order_id | customer_id | total |
|---|---|---|
| 101 | 1 | 30 |
| 102 | 1 | 20 |
| 103 | 2 | 15 |

**Step 1, the key rule at work.** Inserting order 104 with customer_id 9 is rejected: there is no customer 9, so the FK has nothing to point at. The reverse also protects you: deleting customer 1 while orders 101 and 102 still point at it is rejected under the default behaviour of common systems (UNVERIFIED for your specific database, because it depends on the delete rule configured; check its documentation).

**Step 2, INNER JOIN.**

```sql
SELECT customers.name, orders.order_id, orders.total
FROM customers
INNER JOIN orders ON customers.customer_id = orders.customer_id;
```

Read it as: "for each customer row, find the order rows whose customer_id equals this customer's customer_id."

Trace:
- Ana (1): orders 101 and 102 match, giving 2 result rows.
- Ben (2): order 103 matches, giving 1 result row.
- Chi (3): no order has customer_id 3, so no result row.

| name | order_id | total |
|---|---|---|
| Ana | 101 | 30 |
| Ana | 102 | 20 |
| Ben | 103 | 15 |

**Step 3, LEFT JOIN.** Change `INNER JOIN` to `LEFT JOIN`. The three rows above stay, and Chi is added:

| name | order_id | total |
|---|---|---|
| Ana | 101 | 30 |
| Ana | 102 | 20 |
| Ben | 103 | 15 |
| Chi | NULL | NULL |

Use case: "which customers have never ordered?" is answered by the LEFT JOIN rows where `order_id` is NULL (here: Chi). An INNER JOIN cannot show that, because Chi is dropped.

**Misconception to watch:** a join without a matching condition (for example `CROSS JOIN`) pairs each of the 3 customers with each of the 3 orders, producing combinations such as Ben with order 101. The `ON` condition is what makes a pairing meaningful.

**Check question (apply level, send your answer and I will respond):** if a new customer, Dev (customer_id 4), is added with no orders, which of INNER JOIN or LEFT JOIN would show Dev in the result, and what would Dev's `order_id` display?

### (d) Not covered

Table design and normalisation, RIGHT / FULL / SELF joins, many-to-many link tables, indexes, composite and surrogate keys, ON DELETE options, and SQL beyond the three queries above. Say which you want next.
