# Migration validation: SQL checks for the migrated order data (SQLite)

**Goal.** Find out why finance sees mismatched order totals and "off" orders, by comparing `src_orders` (old system extract) with the migrated tables. Every query below is SELECT-only. Run them on a test copy or replica and not on production.

**Evidence status.** Nothing has been run against your data yet, so there are no findings in this reply, only checks. I did run all 17 queries on a small synthetic SQLite database to confirm they parse and execute. That proves the syntax, not your results. A non-empty result is a finding. It is not proof of root cause, so any cause is a `HYPOTHESIS` until traced.

## What I assumed and what is UNKNOWN
| ID | Item | Status | Impact |
|---|---|---|---|
| A-01 | Dialect is SQLite. The queries use `IS NOT` (NULL-safe compare), `typeof()`, `date()`, and an alias in `WHERE` (Q12). Other engines need changes. | ASSUMPTION | Q12 needs a subquery wrapper elsewhere. |
| A-02 | Tables and columns are exactly as in your DDL. No foreign keys are declared, so orphans are possible. | STATED IN your message | |
| A-03 | `order_id` is the business key matching `src_orders` to `orders`. | ASSUMPTION | If the migration renumbered ids, Q5 to Q7 will show everything as missing and extra. |
| A-04 | Money is compared at 2 decimals (`ROUND(x,2)`). | ASSUMPTION | Currencies with other minor units (JPY 0, KWD 3) need a different precision. |
| A-05 | Dates are ISO-8601 text. | ASSUMPTION | Q14 date checks and `paid_at < created_at` depend on it. |
| Q-01 | **Which totals does finance mean?** Source vs target, header vs line items, or orders vs payments? | UNKNOWN | The queries cover all three. Answering this tells you which results matter most. |
| Q-02 | Does `orders.total_amount` equal the sum of `qty * unit_price`? Or does it also include tax, shipping or discounts? | UNKNOWN | Q10 mismatches may be legitimate if the total includes other charges. |
| Q-03 | Are partial payments, refunds or several payments per order allowed? Must SHIPPED orders be paid? | UNKNOWN | These decide whether Q12's "underpaid" and "NEW with payment" rows are defects. |
| Q-04 | Was the old system's status vocabulary mapped to NEW/PAID/SHIPPED/CANCELLED? Is there a mapping table? | UNKNOWN | Status differences in Q6 may be intended. |
| Q-05 | Are all `orders.currency` values expected? Does `src_orders` hold amounts in a single currency? | UNKNOWN | `src_orders` has no currency column, so currency can only be checked on the target (Q15). |

`src_orders` has no date, currency or line-item data. The migrated side can be compared with the source only on `order_id`, `customer_id`, `total_amount` and `status`. Everything else can only be checked for internal consistency.

## How to run them
Run in order, from coarse to fine, and stop to explain the first level that fails before going deeper. **Every "find violations" query returning zero rows means "no violation found by this check". It does not prove the data is correct.** Also, `src_orders` has no declared key, so duplicates or NULL ids in it are possible (Q1, Q3). Duplicates would make the joins in Q6 and Q7 repeat rows.

### Level 0: profile and data types
```sql
-- Q1 row counts, distinct keys, NULL keys
SELECT 'src_orders' AS tbl, COUNT(*) AS row_cnt, COUNT(DISTINCT order_id) AS distinct_order_ids, COUNT(*) - COUNT(order_id) AS null_ids FROM src_orders
UNION ALL SELECT 'orders', COUNT(*), COUNT(DISTINCT order_id), COUNT(*) - COUNT(order_id) FROM orders
UNION ALL SELECT 'order_items', COUNT(*), COUNT(DISTINCT item_id), 0 FROM order_items
UNION ALL SELECT 'payments', COUNT(*), COUNT(DISTINCT payment_id), 0 FROM payments
UNION ALL SELECT 'customers', COUNT(*), COUNT(DISTINCT customer_id), 0 FROM customers;
```
**Read it:** `src_orders.row_cnt` should equal `distinct_order_ids` (unless the source legitimately repeats ids, which is `UNKNOWN`). A different count in `orders` is a lead, not an answer. Equal counts do not prove equal content, because missing and extra rows can offset each other. That is why Q5 is next.

```sql
-- Q2 stored type of every money column (SQLite stores whatever it is given)
SELECT 'src_orders' AS tbl, typeof(total_amount) AS stored_type, COUNT(*) AS n FROM src_orders GROUP BY 2
UNION ALL SELECT 'orders', typeof(total_amount), COUNT(*) FROM orders GROUP BY 2
UNION ALL SELECT 'order_items.unit_price', typeof(unit_price), COUNT(*) FROM order_items GROUP BY 2
UNION ALL SELECT 'payments.amount', typeof(amount), COUNT(*) FROM payments GROUP BY 2
ORDER BY 1, 2;
```
**Read it:** only `integer`, `real` (and `null`, which is a separate finding) are expected. Any `text` row means a value that could not be read as a number. `SUM()` silently counts it as 0, which is a common cause of totals that "don't match". Q2 is SQLite-specific because the engine does not enforce column types.

```sql
-- Q3 duplicate or NULL keys inside the source extract
SELECT order_id, COUNT(*) AS copies,
       COUNT(DISTINCT COALESCE(total_amount,'<null>') || '|' || COALESCE(status,'<null>')) AS distinct_versions
FROM src_orders GROUP BY order_id HAVING COUNT(*) > 1 OR order_id IS NULL ORDER BY order_id;
```
**Read it:** any row means the source itself is ambiguous. `distinct_versions > 1` means the source holds conflicting versions of one order, which the business must resolve. Do not pick one.

### Level 1: control totals and key sets (source vs target)
```sql
-- Q4 headline totals, including NULLs that SUM() ignores
SELECT (SELECT ROUND(SUM(total_amount), 2) FROM src_orders) AS src_total,
       (SELECT ROUND(SUM(total_amount), 2) FROM orders) AS tgt_total,
       (SELECT COUNT(*) FROM src_orders WHERE total_amount IS NULL) AS src_null_totals,
       (SELECT COUNT(*) FROM orders WHERE total_amount IS NULL) AS tgt_null_totals;
```
**Read it:** `src_total - tgt_total` is the gap finance may be seeing. Different values need an explanation (Q5 to Q7). Equal totals can still hide offsetting differences. If `tgt_null_totals > 0`, those orders contribute nothing to the sum.

```sql
-- Q5 keys missing from / extra in the target
SELECT 'missing_in_target' AS finding, s.order_id FROM src_orders s
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = s.order_id)
UNION ALL
SELECT 'extra_in_target', o.order_id FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM src_orders s WHERE s.order_id = o.order_id)
ORDER BY 1, 2;
```
**Read it:** `missing_in_target` means rows were lost or filtered. `extra_in_target` means rows were created, or ids were remapped (A-03), or the source extract is an incomplete slice. `NOT EXISTS` is used because `NOT IN` returns nothing when the subquery contains a NULL.

```sql
-- Q6 field-level differences on matched orders (NULL-safe)
SELECT s.order_id,
       s.customer_id AS src_customer, o.customer_id AS tgt_customer,
       s.status AS src_status, o.status AS tgt_status,
       s.total_amount AS src_total, o.total_amount AS tgt_total,
       ROUND(o.total_amount - s.total_amount, 2) AS delta
FROM src_orders s JOIN orders o ON o.order_id = s.order_id
WHERE s.customer_id IS NOT o.customer_id
   OR s.status IS NOT o.status
   OR ROUND(s.total_amount, 2) IS NOT ROUND(o.total_amount, 2)
ORDER BY s.order_id;

-- Q6b pattern summary of status changes
SELECT s.status AS src_status, o.status AS tgt_status, COUNT(*) AS n
FROM src_orders s JOIN orders o ON o.order_id = s.order_id
WHERE s.status IS NOT o.status GROUP BY 1, 2 ORDER BY n DESC;
```
**Read it:** a systematic pattern in Q6b (for example every `SHIPPED` becoming `PAID`) points to a mapping rule. Whether it is wrong depends on Q-04. A constant or proportional `delta` suggests rounding, a unit/currency issue or tax handling (all `HYPOTHESIS`). Scattered deltas suggest row-level corruption. A NULL target total against a numeric source total is also a mismatch, and `IS NOT` catches it.

```sql
-- Q7 bridge: explains the headline gap from Q4 (assumes unique keys; see Q3)
SELECT 'missing_in_target (src amount)' AS component, COUNT(*) AS n, ROUND(COALESCE(SUM(s.total_amount),0),2) AS amount
FROM src_orders s WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = s.order_id)
UNION ALL
SELECT 'extra_in_target (tgt amount)', COUNT(*), ROUND(COALESCE(SUM(o.total_amount),0),2)
FROM orders o WHERE NOT EXISTS (SELECT 1 FROM src_orders s WHERE s.order_id = o.order_id)
UNION ALL
SELECT 'changed_total_on_matched (src - tgt)', COUNT(*), ROUND(COALESCE(SUM(s.total_amount - o.total_amount),0),2)
FROM src_orders s JOIN orders o ON o.order_id = s.order_id
WHERE ROUND(s.total_amount, 2) IS NOT ROUND(o.total_amount, 2);
```
**Read it:** `src_total - tgt_total` should equal `missing - extra + changed`. If it does, the gap is fully explained and you know how much comes from each cause. If not, check Q3 (duplicate source rows), Q2 (text amounts) and NULL totals (Q4 and Q14), because `SUM` ignores them.

### Level 2: integrity of the migrated data on its own
```sql
-- Q8 orphans (no foreign keys are declared, so nothing prevents them)
SELECT 'orphan_order(no customer)' AS finding, o.order_id AS id, o.customer_id AS ref FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)
UNION ALL
SELECT 'orphan_item(no order)', i.item_id, i.order_id FROM order_items i
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = i.order_id)
UNION ALL
SELECT 'orphan_payment(no order)', p.payment_id, p.order_id FROM payments p
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = p.order_id)
ORDER BY 1, 2;
```
**Read it:** orphan items or payments usually mean the parent order was not migrated (cross-check against Q5 `missing_in_target`). Orders without a customer mean the customers load is missing rows or ids differ.

```sql
-- Q9 status values as stored, exact (brackets reveal trailing spaces; case variants appear as separate rows)
SELECT 'orders.status' AS col, status AS raw_value, '[' || COALESCE(status,'<NULL>') || ']' AS shown, COUNT(*) AS n,
       CASE WHEN status IN ('NEW','PAID','SHIPPED','CANCELLED') THEN 'valid' ELSE 'INVALID' END AS verdict
FROM orders GROUP BY status
UNION ALL
SELECT 'payments.status', status, '[' || COALESCE(status,'<NULL>') || ']', COUNT(*), 'vocabulary UNKNOWN'
FROM payments GROUP BY status
ORDER BY 1, 4 DESC;
```
**Read it:** any `INVALID` order status (NULL, `paid`, `Shipped `, or an old-system code) is a finding against your valid list. Note that SQLite's `=` and `IN` are case-sensitive, so `paid` will not match `PAID`. That also hides the order from Q12's "PAID" check, so fix Q9 findings first. Payment statuses: only `COMPLETED` is defined for you. Anything else (for example `completed`, `SUCCESS`) means Q12 undercounts payments.

```sql
-- Q10 header total vs line items (children aggregated first, so no fan-out)
SELECT o.order_id, o.status, o.total_amount, COALESCE(i.items_total, 0) AS items_total, COALESCE(i.n_items, 0) AS n_items,
       ROUND(o.total_amount - COALESCE(i.items_total, 0), 2) AS delta
FROM orders o
LEFT JOIN (SELECT order_id, SUM(qty * unit_price) AS items_total, COUNT(*) AS n_items FROM order_items GROUP BY order_id) i
       ON i.order_id = o.order_id
WHERE o.total_amount IS NULL
   OR ROUND(o.total_amount, 2) <> ROUND(COALESCE(i.items_total, 0), 2)
ORDER BY o.order_id;
```
**Read it:** `n_items = 0` means the order has a total but no lines (lines lost in migration, `HYPOTHESIS`). Whether a non-zero `delta` is a defect depends on Q-02, because shipping, tax or discount could explain it. Compare the pattern: if the delta is a consistent proportion or a fixed amount per order, that suggests a rule, not corruption. If `delta` equals the total of an item that Q11 flags, you have a candidate cause.

```sql
-- Q11 line-item sanity
SELECT 'item_qty_null_or_nonpositive' AS finding, item_id, order_id FROM order_items WHERE qty IS NULL OR qty <= 0
UNION ALL
SELECT 'item_price_null_or_negative', item_id, order_id FROM order_items WHERE unit_price IS NULL OR unit_price < 0
UNION ALL
SELECT 'item_duplicate_line', MIN(item_id), order_id FROM order_items GROUP BY order_id, product_id, qty, unit_price HAVING COUNT(*) > 1
ORDER BY 1, 2;
```
**Read it:** a duplicate line can be legitimate (the same product ordered twice), so it is a lead to compare with the source or ask the business, not proof. NULL or non-positive qty and price are suspicious on their face. Negative values may be legitimate discounts or returns (`UNKNOWN`). A NULL value makes `SUM` skip that line, which understates `items_total`.

### Level 3: payments vs orders
```sql
-- Q12 order status vs COMPLETED payments (payments aggregated first)
SELECT o.order_id, o.status, o.total_amount, COALESCE(p.paid, 0) AS completed_paid, COALESCE(p.n_completed, 0) AS n_completed,
       CASE WHEN o.status = 'PAID' AND COALESCE(p.n_completed, 0) = 0 THEN 'PAID but no COMPLETED payment'
            WHEN o.status = 'CANCELLED' AND COALESCE(p.n_completed, 0) > 0 THEN 'CANCELLED but has COMPLETED payment'
            WHEN o.status = 'NEW' AND COALESCE(p.n_completed, 0) > 0 THEN 'NEW but has COMPLETED payment'
            WHEN COALESCE(p.n_completed, 0) > 0 AND ROUND(p.paid, 2) > ROUND(o.total_amount, 2) THEN 'overpaid'
            WHEN o.status IN ('PAID','SHIPPED') AND COALESCE(p.n_completed, 0) > 0 AND ROUND(p.paid, 2) < ROUND(o.total_amount, 2) THEN 'underpaid (partial payments allowed? UNKNOWN)'
       END AS finding
FROM orders o
LEFT JOIN (SELECT order_id, SUM(amount) AS paid, COUNT(*) AS n_completed FROM payments WHERE status = 'COMPLETED' GROUP BY order_id) p
       ON p.order_id = o.order_id
WHERE finding IS NOT NULL
ORDER BY o.order_id;

-- Q13 possible duplicate payments
SELECT 'duplicate_payment' AS finding, order_id, amount, paid_at, COUNT(*) AS n FROM payments
GROUP BY order_id, amount, paid_at HAVING COUNT(*) > 1
ORDER BY order_id;
```
**Read it:** "PAID but no COMPLETED payment" and "overpaid" are the clearest signs of damage under your stated rules. The other labels depend on Q-03, so treat them as questions for the business. "Overpaid" combined with a Q13 hit suggests a duplicated payment load (`HYPOTHESIS`; confirm by checking whether the two rows are truly the same payment in the source system). Q12 only covers payments that match an order. Q8 covers payments that don't. Q12's `WHERE finding` alias is SQLite-specific.

### Level 4: format, nulls and duplicates in reference data
```sql
-- Q14 format and null checks (shape only, not a business rule)
SELECT 'bad_email_shape' AS check_name, customer_id AS id, email AS value FROM customers
WHERE email IS NOT NULL AND TRIM(email) <> '' AND TRIM(email) NOT LIKE '_%@_%.__%'
UNION ALL SELECT 'missing_email', customer_id, email FROM customers WHERE email IS NULL OR TRIM(email) = ''
UNION ALL SELECT 'non_positive_or_null_total', order_id, total_amount FROM orders WHERE total_amount IS NULL OR total_amount <= 0
UNION ALL SELECT 'order_date_not_iso', order_id, created_at FROM orders WHERE created_at IS NULL OR date(created_at) IS NULL
UNION ALL SELECT 'payment_date_not_iso', payment_id, paid_at FROM payments WHERE status = 'COMPLETED' AND (paid_at IS NULL OR date(paid_at) IS NULL)
UNION ALL SELECT 'payment_before_order', p.payment_id, p.paid_at FROM payments p JOIN orders o ON o.order_id = p.order_id WHERE p.paid_at < o.created_at
ORDER BY 1, 2;

-- Q15 currency profile (src_orders has no currency, so this can only be sanity-checked)
SELECT currency, COUNT(*) AS n, ROUND(SUM(total_amount), 2) AS total FROM orders GROUP BY currency ORDER BY n DESC;

-- Q16 duplicate customers by normalised email (a human decides which one to keep)
SELECT LOWER(TRIM(email)) AS norm_email, COUNT(*) AS n, MIN(customer_id) AS first_id, MAX(customer_id) AS last_id
FROM customers WHERE email IS NOT NULL AND TRIM(email) <> ''
GROUP BY LOWER(TRIM(email)) HAVING COUNT(*) > 1 ORDER BY norm_email;
```
**Read it:**
- **Dates (`date()` returns NULL).** A date that is not a valid ISO date (for example `07/12/2026`) is a format or time-zone mapping problem. Because the `payment_before_order` check compares text, it is only reliable if both columns are ISO text (A-05).
- **Currency (Q15).** Summing across currencies is meaningless. If you see more than one currency, or an unexpected or NULL one, finance's totals are not comparable until that is resolved.
- **Duplicate emails (Q16).** These are candidates, not confirmed duplicates.

## Putting the results together
Report each check as: check | query | expected | actual (count and example ids) | verdict | follow-up. Use `CONFIRMED` when the query output shows it, `HYPOTHESIS` for causes, and `UNKNOWN` where Q-01 to Q-05 decide it. A reasonable reading order against finance's complaint:
1. **"Totals don't match" between source and target:** Q1 to Q7. Q7 gives the amount attributable to each cause.
2. **"Totals don't match" between order header and lines:** Q10 and Q11, and Q2 for text amounts.
3. **"Orders look off":** Q9 (statuses), Q12 (status vs payment), Q8 (orphans), Q14 (dates, NULL totals).
4. **Sampling:** for each failing check, pick a few order ids and trace them through `src_orders`, `orders`, `order_items` and `payments` by hand before drawing conclusions.

## Questions that unblock the most (answer these and I will turn the results into a finding list)
1. Which totals does finance compare, and how (Q-01)? Please send a few example order ids if you have them.
2. Does `total_amount` include tax, shipping or discounts (Q-02)?
3. Rules for partial payments, refunds and multiple payments per order, and whether SHIPPED requires payment (Q-03). Without these I will not label Q12's softer rows as defects.
4. Was there a status mapping from the old system (Q-04)?

Paste the outputs (masked or synthetic ids only, no real customer emails) and I will classify each result, with an evidence status per finding. Remember that all these queries are read-only. Any fix (updates, reloads) belongs on a disposable copy first, inside a transaction you can roll back, and the decision on what to correct stays with you and the data owner.

TOOLS_RUN: none of the skill scripts (not needed for this request); ran an ad-hoc Python sqlite3 syntax check of the 17 queries on a synthetic in-memory database (python3 -I run.py in the B04 work folder)
