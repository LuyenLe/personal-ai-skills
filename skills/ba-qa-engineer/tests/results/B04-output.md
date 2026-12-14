## Scope and approach

**Goal:** find what is wrong in the migrated data, starting from "finance says totals don't match". The queries go from coarse to fine: counts and totals, then key sets, then field differences, then internal integrity of the migrated tables.

**What I can and cannot confirm:**
- I have your schema but no data, so I cannot say what is wrong yet. Every result below is a finding to review. A root cause stays a `HYPOTHESIS` until someone traces it.
- I ran all the queries below against a tiny synthetic SQLite 3.53 fixture with deliberately injected defects (a duplicate source row, a lowercase status, an orphan customer, a double payment, a NULL total and others). They run and flag what they should. I have not run them on your data.
- Dialect: **SQLite**. `IS` and `IS NOT` are used as NULL-safe comparisons, and `GLOB` is used for date patterns. On PostgreSQL use `IS DISTINCT FROM` and a regex. MySQL needs `<=>`.
- Run SELECT only, on a test or replica copy, with masked data. Don't paste real emails or customer IDs into tickets.

## Assumptions and unknowns

These change how you read the results. Please confirm or correct them.

| ID | Item | Status | Impact |
|---|---|---|---|
| A-01 | `orders.order_id` is the migration key between `src_orders` and `orders`. | ASSUMPTION | If the key was renumbered, every "missing/extra" result is wrong. |
| A-02 | Money is compared after `ROUND(x, 2)`. | ASSUMPTION | Wrong for currencies with 0 or 3 decimals. Rounding noise would also show up as a mismatch. |
| A-03 | `orders.total_amount` should equal `SUM(qty * unit_price)` of its items. | **UNKNOWN** | Tax, shipping and discounts may legitimately break this. Query 5a is only a violation if the rule holds. |
| A-04 | Source statuses use the same vocabulary as the target (NEW, PAID, SHIPPED, CANCELLED). | ASSUMPTION | If the migration was meant to map old values to new ones, query 3 will flag every mapped row. You then need the mapping table. |
| A-05 | A PAID order needs at least one `COMPLETED` payment. A PAID order's completed payments should sum to its total. | ASSUMPTION | Partial payments, refunds, or other payment states (for example REFUNDED) would make 6a/6b false positives. |
| A-06 | Dates are ISO text (`YYYY-MM-DD...`) in both tables. | ASSUMPTION | If they are not, string comparison is meaningless (see 7c). |
| Q-01 | Is there a documented status mapping, total formula, refund rule and currency rule? | **UNKNOWN** | Blocks a final verdict on 3, 5a, 6a, 6b and 7b. |

Limits on what can be checked:
- `src_orders` only has `order_id, customer_id, total_amount, status`. Customers, items and payments have no source extract, so I can only check them for **internal consistency**. I cannot prove they were migrated completely. Currency also has no source column, so it cannot be reconciled.
- `src_orders` has **no primary key**, so duplicates in the source are possible. Query 2a checks this first, because duplicates inflate the source total and fan out any join.
- No foreign keys are declared in your DDL, so the database does not prevent orphans. Check whether constraints exist and are enforced.

## Queries

Run them in this order. Stop at the first level that fails and understand it before going deeper.

### Level 1: counts and control totals

```sql
-- 1a  Control totals (count, distinct keys, NULL totals, sum) per side
SELECT 'source' AS side, COUNT(*) AS row_cnt, COUNT(DISTINCT order_id) AS distinct_ids,
       SUM(total_amount IS NULL) AS null_totals, ROUND(SUM(total_amount),2) AS total
FROM src_orders
UNION ALL
SELECT 'target', COUNT(*), COUNT(DISTINCT order_id), SUM(total_amount IS NULL), ROUND(SUM(total_amount),2)
FROM orders;
```
```sql
-- 1b  Same by status (shows where the money moved; also exposes bad status values)
SELECT 'source' AS side, status, COUNT(*) AS n, ROUND(SUM(total_amount),2) AS total FROM src_orders GROUP BY status
UNION ALL
SELECT 'target', status, COUNT(*), ROUND(SUM(total_amount),2) FROM orders GROUP BY status
ORDER BY 2, 1;
```

### Level 2: key sets (missing, extra, duplicate)

```sql
-- 2a  Duplicate or NULL keys in the SOURCE (src_orders has no PK)
SELECT order_id, COUNT(*) AS n, MIN(total_amount) AS min_total, MAX(total_amount) AS max_total
FROM src_orders GROUP BY order_id HAVING COUNT(*) > 1 OR order_id IS NULL;
```
```sql
-- 2b  In source, missing from target
SELECT DISTINCT s.order_id FROM src_orders s
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = s.order_id) ORDER BY 1;
```
```sql
-- 2c  In target, not in source (extra / invented / renumbered)
SELECT o.order_id FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM src_orders s WHERE s.order_id = o.order_id) ORDER BY 1;
```

### Level 3: field differences for keys present on both sides

```sql
-- 3  customer, status or total differs (NULL-safe; the source is de-duplicated so duplicates don't fan out)
SELECT s.order_id, s.customer_id AS src_customer, o.customer_id AS tgt_customer,
       s.status AS src_status, o.status AS tgt_status,
       s.total_amount AS src_total, o.total_amount AS tgt_total
FROM (SELECT DISTINCT order_id, customer_id, total_amount, status FROM src_orders) s
JOIN orders o ON o.order_id = s.order_id
WHERE s.customer_id IS NOT o.customer_id
   OR s.status IS NOT o.status
   OR ROUND(s.total_amount,2) IS NOT ROUND(o.total_amount,2)
ORDER BY s.order_id;
```

### Level 4: referential integrity and valid values in the migrated tables

```sql
-- 4a  Invalid or NULL status (case-sensitive: 'paid' is flagged)
SELECT order_id, status FROM orders
WHERE status IS NULL OR status NOT IN ('NEW','PAID','SHIPPED','CANCELLED') ORDER BY 1;
```
```sql
-- 4b  Orders whose customer is NULL or does not exist
SELECT o.order_id, o.customer_id FROM orders o
WHERE o.customer_id IS NULL OR NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id) ORDER BY 1;
```
```sql
-- 4c  Orphan items
SELECT i.item_id, i.order_id FROM order_items i
WHERE i.order_id IS NULL OR NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = i.order_id) ORDER BY 1;
```
```sql
-- 4d  Orphan payments
SELECT p.payment_id, p.order_id FROM payments p
WHERE p.order_id IS NULL OR NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = p.order_id) ORDER BY 1;
```

### Level 5: do totals agree with items? (depends on A-03)

```sql
-- 5a  Order total vs sum of its items (items aggregated per order, so no fan-out; NULL total is flagged)
SELECT o.order_id, o.status, o.total_amount, COUNT(i.item_id) AS item_rows,
       COALESCE(SUM(i.qty * i.unit_price),0) AS items_total
FROM orders o LEFT JOIN order_items i ON i.order_id = o.order_id
GROUP BY o.order_id, o.status, o.total_amount
HAVING o.total_amount IS NULL
    OR ROUND(o.total_amount,2) <> ROUND(COALESCE(SUM(i.qty * i.unit_price),0),2)
ORDER BY o.order_id;
```
```sql
-- 5b  Bad item values (NULL, zero or negative qty; NULL or negative price)
SELECT item_id, order_id, qty, unit_price FROM order_items
WHERE qty IS NULL OR qty <= 0 OR unit_price IS NULL OR unit_price < 0 ORDER BY item_id;
```

### Level 6: payments vs orders (depends on A-05)

```sql
-- 6a  PAID order with no COMPLETED payment
SELECT o.order_id, o.total_amount FROM orders o
WHERE o.status = 'PAID'
  AND NOT EXISTS (SELECT 1 FROM payments p WHERE p.order_id = o.order_id AND p.status = 'COMPLETED')
ORDER BY 1;
```
```sql
-- 6b  Completed payments (summed per order first) differ from order total, in either direction
SELECT o.order_id, o.status, o.total_amount, pc.paid
FROM orders o
JOIN (SELECT order_id, SUM(amount) AS paid FROM payments WHERE status = 'COMPLETED' GROUP BY order_id) pc
  ON pc.order_id = o.order_id
WHERE ROUND(pc.paid,2) <> ROUND(o.total_amount,2)
ORDER BY o.order_id;
```
```sql
-- 6c  Duplicate payments (same order, amount and timestamp)
SELECT order_id, amount, paid_at, COUNT(*) AS n FROM payments
GROUP BY order_id, amount, paid_at HAVING COUNT(*) > 1 ORDER BY order_id;
```
```sql
-- 6d  Completed payment on an order that is NEW or CANCELLED
SELECT o.order_id, o.status, p.payment_id, p.amount
FROM orders o JOIN payments p ON p.order_id = o.order_id
WHERE p.status = 'COMPLETED' AND o.status IN ('NEW','CANCELLED') ORDER BY 1;
```

### Level 7: type, currency, date and customer hygiene (usually the cause of "looks off")

```sql
-- 7a  Storage type of money and quantity columns (SQLite NUMERIC affinity can leave text or floats)
SELECT 'orders.total_amount' AS col, typeof(total_amount) AS t, COUNT(*) AS n FROM orders GROUP BY 2
UNION ALL SELECT 'src_orders.total_amount', typeof(total_amount), COUNT(*) FROM src_orders GROUP BY 2
UNION ALL SELECT 'order_items.unit_price', typeof(unit_price), COUNT(*) FROM order_items GROUP BY 2
UNION ALL SELECT 'order_items.qty', typeof(qty), COUNT(*) FROM order_items GROUP BY 2
UNION ALL SELECT 'payments.amount', typeof(amount), COUNT(*) FROM payments GROUP BY 2;
```
```sql
-- 7b  Currency distribution (a grand total across currencies is meaningless; NULL currency is visible here)
SELECT currency, COUNT(*) AS n, ROUND(SUM(total_amount),2) AS total FROM orders GROUP BY currency ORDER BY currency;
```
```sql
-- 7c  Dates that are NULL or not ISO-looking (checks A-06; shape only, not whether the date is valid)
SELECT 'orders' AS tbl, order_id AS id, created_at AS value FROM orders
WHERE created_at IS NULL OR created_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*'
UNION ALL
SELECT 'payments', payment_id, paid_at FROM payments
WHERE status = 'COMPLETED' AND (paid_at IS NULL OR paid_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*');
```
```sql
-- 7d  Duplicate customers by normalised email (surrogate key unique, business key not)
SELECT LOWER(TRIM(email)) AS norm_email, COUNT(*) AS n, MIN(customer_id) AS first_id
FROM customers WHERE email IS NOT NULL GROUP BY LOWER(TRIM(email)) HAVING COUNT(*) > 1;
```
Add `email IS NULL OR TRIM(email) = ''` as a separate check if email is mandatory. That is a rule you have not stated, so I left it out.

## How to read the results

For every query except 1a, 1b and 7a/7b (which are listings), **0 rows = pass, any row = a finding.** An empty result proves only what that query tests, under the assumptions above. A passing level 1 does not excuse levels 2 to 4.

| Query | What a non-empty result suggests (all `HYPOTHESIS` until traced) | Caveat |
|---|---|---|
| 1a | Counts differ: rows lost or added. Sums differ: amount changed or rows lost or added. `distinct_ids` below `row_cnt` means duplicates (see 2a). A NULL total is skipped by `SUM`, so a total can look fine while an order has no amount. | **Equal counts do not prove equal content.** One missing and one extra row cancel out. Equal sums can also hide offsetting errors. Source duplicates inflate the source sum. Compare 1a with 2a before trusting the difference. |
| 1b | Shows where counts or amounts moved between statuses. Status values that exist only in the target (case variants, trailing spaces, new codes) point to a transformation problem. | Compare only like with like. If A-04 is false, differences here are expected. |
| 2a | The source extract itself is duplicated. The "mismatch" with finance may come from the extract, not the migration. | If the duplicates are identical rows, they are probably load errors. If they differ, ask which one is authoritative. Do not pick one yourself. |
| 2b / 2c | 2b: orders not migrated. 2c: orders in the target with no source (created after the cut-off, test data, or renumbered keys). | Compare the count of 2b and 2c with 1a. If they offset, the counts match but the content does not. |
| 3 | Per-row change in customer, status or total. Group the output by *which* column differs and look for a pattern, for example one status always changing or amounts off by a constant factor, a rounding step or a currency conversion. | NULL-safe via `IS NOT`. A status difference is only a defect if A-04 holds. Differences smaller than a cent point to rounding or float storage (see 7a). |
| 4a to 4d | Orphans and invalid values. Orders pointing at missing customers, items without orders and payments without orders usually mean a load-order or key-mapping problem. | `NOT EXISTS` is used on purpose. `NOT IN` returns nothing if the subquery contains a NULL. No FK constraints are declared in your DDL, so the database will not stop these. |
| 5a | Total differs from items, or NULL total. Items missing or duplicated, wrong qty or price, or the total was not recomputed. | **Only valid if A-03 holds** (no tax, shipping or discount outside the items). If it does not, the whole result is BLOCKED until you confirm the formula. Orders with no items appear here with `items_total = 0`. That is correct only if every order must have items (UNKNOWN). Items are summed per order. Never join items and payments onto the same order row and then `SUM`, because that multiplies amounts. |
| 5b | Item data that is invalid on its face. | "Negative qty = return" would be a business rule I do not know. Ask. |
| 6a | Orders marked PAID without payment evidence. Either the status was migrated wrongly or payments were lost. | Depends on A-05. Check that `COMPLETED` is the only completed state. |
| 6b | Over-payment or under-payment, a common cause of "totals don't match". Duplicate completed payments show up here as `paid = 2 x total`. | Depends on A-05. Partial payments, refunds or multi-instalment orders would be legitimate differences. Separate payments for non-PAID orders are shown here too. |
| 6c | Probable double load of payments. | Two genuine identical payments at the same timestamp are possible but unlikely. Check against the old system before deleting anything. |
| 6d | Money taken on NEW or CANCELLED orders. | Whether refunded payments keep the status COMPLETED is UNKNOWN. |
| 7a | Anything other than `integer`/`real` (for example `text`) means values were stored as strings. `real` on money means float rounding risk. | SQLite stores whatever it is given. `NUMERIC` affinity converts only text that looks like a number. |
| 7b | NULL or unexpected currencies, or mixed currencies. | Totals across currencies must not be added. Whether currency conversion was part of the migration is UNKNOWN. `src_orders` has no currency, so it cannot be reconciled. |
| 7c | Dates that are not ISO text. Any date comparison (for example payment before order) is unreliable until fixed. | Shape check only. It does not validate month or day ranges, time zones or time-of-day. |
| 7d | Duplicate customers. | Same email can be legitimate (shared mailbox). Decision belongs to the owner. |

Reading the pattern across queries:
1. If 2a shows duplicates, restate the finance difference after removing them from the source before investigating anything else.
2. If 2b/2c show rows, the problem is key completeness. Fix that before reading 3, 5a or 6b.
3. If 2b/2c are empty but 3 is not, the problem is in the field transformation. Look at which column and what pattern.
4. If 3 is clean but 5a or 6b is not, the order header matches the source but the children (items, payments) do not support it. Because there is no source for items and payments, you can only see inconsistency. You cannot see which side is wrong.
5. Report each check as: check | query ID | expected | actual (count and 3 to 5 example keys) | verdict | follow-up.

## Next steps and questions, in priority order

1. Confirm or correct A-01 to A-06, especially the total formula (A-03), the status mapping (A-04) and the payment rules (A-05). Without them, results of 3, 5a, 6a and 6b stay conditional and I would not call any of them a "defect" yet.
2. Run 1a, 1b and 2a first and send me the (masked) output. I can then tell you which levels to go through.
3. Is there a source extract for items and payments, or only for orders? Without one, completeness of those tables cannot be proven.
4. What did finance compare, and what did they see (which report, which total, which difference)? That tells us which query to look at first.

I did not run any UPDATE, DELETE or repair statement and recommend none until the findings are traced and the owner decides the fix.
