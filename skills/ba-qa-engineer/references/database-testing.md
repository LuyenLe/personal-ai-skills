# Database testing reference (capabilities E1-E13)

Purpose: validate that stored data is correct, complete, consistent and changes only as intended. All SQL below is ANSI-style and was executed against a synthetic SQLite fixture (source repository `skills/ba-qa-engineer/tests/test_sql_examples.py`, not shipped in a standalone install: each query is extracted from this file and its result is compared with defects injected on purpose). Other engines need dialect changes (string concatenation, date functions, `LIMIT`/`TOP`, boolean literals, null-safe comparison: PostgreSQL `IS DISTINCT FROM`, MySQL `<=>`, SQLite `IS NOT`; the queries here use portable explicit NULL handling instead). **State the dialect and the schema you assumed; if the real schema is unknown, mark column/table names `ASSUMED` and ask.**

## Safety rules
Validation queries are SELECT-only and run against test/replica data. Never run UPDATE/DELETE/DDL on a shared or production database. A data-changing test (e.g. checking a batch job) runs only on a disposable copy, inside a transaction you can roll back, and you do not write it for the user's real environment. Use synthetic or masked data (no real personal data); add `LIMIT`/date filters on big tables; never paste credentials or connection strings into deliverables.

## Assumed names and conventions (declare these in every deliverable; adapt the SQL)
| Assumption in the queries below | Check against the real system |
|---|---|
| Table/column names (`orders`, `order_items`, `payments`, `customers`, `src_orders`) | real schema; mark `ASSUMED` if not supplied |
| Money precision `ROUND(x, 2)` | currency minor units differ (JPY 0, KWD 3); use the business precision |
| Status vocabulary `NEW/PAID/SHIPPED/CANCELLED`, payment status `'COMPLETED'` | the requirement's status list |
| Text dates in ISO-8601 so string comparison orders correctly | real column type and time zone |
| Surrogate key unique; business key = `order_id` / normalised email | real keys and constraints |

## Fixture schema (no foreign keys declared on purpose, so integrity violations can exist; in a real review check whether constraints exist and are enforced)
```sql
-- id: schema
CREATE TABLE customers(customer_id INTEGER PRIMARY KEY, email TEXT, status TEXT, created_at TEXT);
CREATE TABLE orders(order_id INTEGER PRIMARY KEY, customer_id INTEGER, status TEXT, total_amount NUMERIC, currency TEXT, created_at TEXT);
CREATE TABLE order_items(item_id INTEGER PRIMARY KEY, order_id INTEGER, product_id INTEGER, qty INTEGER, unit_price NUMERIC);
CREATE TABLE payments(payment_id INTEGER PRIMARY KEY, order_id INTEGER, amount NUMERIC, status TEXT, paid_at TEXT);
CREATE TABLE src_orders(order_id INTEGER, customer_id INTEGER, total_amount NUMERIC, status TEXT);
CREATE TABLE orders_before(order_id INTEGER, status TEXT, total_amount NUMERIC);
```

## 1. Reconciliation (E7, E13): from coarse to fine
Order of checks: row counts -> control totals -> key sets (missing/extra) -> field-level differences -> sampled record walk-through. Stop at the first level that fails and explain it before going deeper.
```sql
-- id: sql_count_recon
SELECT (SELECT COUNT(*) FROM src_orders) AS src_cnt, (SELECT COUNT(*) FROM orders) AS tgt_cnt;
```
```sql
-- id: sql_sum_recon
SELECT (SELECT ROUND(SUM(total_amount), 2) FROM src_orders) AS src_total,
       (SELECT ROUND(SUM(total_amount), 2) FROM orders) AS tgt_total;
```
```sql
-- id: sql_missing_in_target
SELECT s.order_id FROM src_orders s
LEFT JOIN orders o ON o.order_id = s.order_id
WHERE o.order_id IS NULL
ORDER BY s.order_id;
```
```sql
-- id: sql_extra_in_target
SELECT o.order_id FROM orders o
LEFT JOIN src_orders s ON s.order_id = o.order_id
WHERE s.order_id IS NULL
ORDER BY o.order_id;
```
```sql
-- id: sql_field_mismatch
SELECT s.order_id, s.status AS src_status, o.status AS tgt_status, s.total_amount AS src_total, o.total_amount AS tgt_total
FROM src_orders s
JOIN orders o ON o.order_id = s.order_id
WHERE s.status <> o.status
   OR (s.status IS NULL AND o.status IS NOT NULL) OR (s.status IS NOT NULL AND o.status IS NULL)
   OR (s.total_amount IS NULL AND o.total_amount IS NOT NULL) OR (s.total_amount IS NOT NULL AND o.total_amount IS NULL)
   OR ROUND(s.total_amount, 2) <> ROUND(o.total_amount, 2)
ORDER BY s.order_id;
```
Set-based alternative (portable `EXCEPT`, which treats NULLs as equal, so it is NULL-safe; `MINUS` in Oracle). Run both directions; for wide tables compare a row hash/checksum built from the same column list on both sides instead:
```sql
-- id: sql_except_recon
SELECT 'in_source_not_target' AS side, order_id, status, total_amount FROM
  (SELECT order_id, status, total_amount FROM src_orders EXCEPT SELECT order_id, status, total_amount FROM orders)
UNION ALL
SELECT 'in_target_not_source', order_id, status, total_amount FROM
  (SELECT order_id, status, total_amount FROM orders EXCEPT SELECT order_id, status, total_amount FROM src_orders)
ORDER BY 2, 1;
```
Pitfalls: equal counts do not prove equal content (offsetting missing/extra rows); `NULL <> x` is not true, so mismatches against NULL need explicit checks (above); compare decimals after rounding to the business precision; mind time zones/trimming/case/encoding in text keys; a LEFT JOIN with a filter on the right table in WHERE silently turns into an inner join (put the condition in ON).

## 2. Integrity, nulls, duplicates, inconsistent data (E6, E8-E10)
```sql
-- id: sql_orphan_orders
SELECT o.order_id, o.customer_id FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)
ORDER BY o.order_id;
```
```sql
-- id: sql_orphan_items
SELECT i.item_id, i.order_id FROM order_items i
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = i.order_id)
ORDER BY i.item_id;
```
```sql
-- id: sql_duplicate_emails
SELECT LOWER(TRIM(email)) AS norm_email, COUNT(*) AS n, MIN(customer_id) AS first_id
FROM customers
WHERE email IS NOT NULL
GROUP BY LOWER(TRIM(email))
HAVING COUNT(*) > 1
ORDER BY norm_email;
```
Which duplicate to keep is a business decision; this lists the candidates beyond the first (by `customer_id`) so a human decides (window functions: SQLite 3.25+, most engines):
```sql
-- id: sql_dedupe_row_number
SELECT customer_id, norm_email, rn FROM (
  SELECT customer_id, LOWER(TRIM(email)) AS norm_email,
         ROW_NUMBER() OVER (PARTITION BY LOWER(TRIM(email)) ORDER BY customer_id) AS rn
  FROM customers WHERE email IS NOT NULL AND TRIM(email) <> ''
) t WHERE rn > 1
ORDER BY customer_id;
```
Format and range checks (shape only: a regex/validator in the application is the real rule, this finds obvious junk):
```sql
-- id: sql_format_checks
SELECT 'bad_email_shape' AS check_name, customer_id AS id, email AS value FROM customers
WHERE email IS NOT NULL AND TRIM(email) <> '' AND TRIM(email) NOT LIKE '_%@_%.__%'
UNION ALL
SELECT 'non_positive_total', order_id, total_amount FROM orders WHERE total_amount <= 0
ORDER BY 1, 2;
```
```sql
-- id: sql_required_nulls
SELECT customer_id FROM customers
WHERE email IS NULL OR TRIM(email) = ''
ORDER BY customer_id;
```
```sql
-- id: sql_invalid_status
SELECT order_id, status FROM orders
WHERE status IS NULL OR status NOT IN ('NEW', 'PAID', 'SHIPPED', 'CANCELLED')
ORDER BY order_id;
```
```sql
-- id: sql_total_mismatch
SELECT o.order_id, o.total_amount, COALESCE(SUM(i.qty * i.unit_price), 0) AS items_total
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING o.total_amount IS NULL  -- a missing total is a defect in itself
    OR ROUND(o.total_amount, 2) <> ROUND(COALESCE(SUM(i.qty * i.unit_price), 0), 2)
ORDER BY o.order_id;
```
```sql
-- id: sql_paid_without_payment
SELECT o.order_id FROM orders o
WHERE o.status = 'PAID'
  AND NOT EXISTS (SELECT 1 FROM payments p WHERE p.order_id = o.order_id AND p.status = 'COMPLETED')
ORDER BY o.order_id;
```
```sql
-- id: sql_overpaid
SELECT o.order_id, o.total_amount,
       (SELECT SUM(p.amount) FROM payments p WHERE p.order_id = o.order_id AND p.status = 'COMPLETED') AS paid
FROM orders o
WHERE (SELECT SUM(p.amount) FROM payments p WHERE p.order_id = o.order_id AND p.status = 'COMPLETED') > o.total_amount
ORDER BY o.order_id;
```
```sql
-- id: sql_duplicate_payments
SELECT order_id, amount, paid_at, COUNT(*) AS n
FROM payments
GROUP BY order_id, amount, paid_at
HAVING COUNT(*) > 1
ORDER BY order_id;
```
```sql
-- id: sql_payment_before_order
SELECT p.payment_id, p.order_id FROM payments p
JOIN orders o ON o.order_id = p.order_id
WHERE p.paid_at < o.created_at
ORDER BY p.payment_id;
```
```sql
-- id: sql_latest_order_per_customer
SELECT o.customer_id, o.order_id, o.created_at FROM orders o
WHERE o.created_at = (SELECT MAX(o2.created_at) FROM orders o2 WHERE o2.customer_id = o.customer_id)
ORDER BY o.customer_id, o.order_id;
```
Semantics that cause wrong test results: `COUNT(*)` counts rows, `COUNT(col)` skips NULLs, `COUNT(DISTINCT col)` ignores NULLs; `NOT IN (subquery)` returns nothing if the subquery contains a NULL (prefer `NOT EXISTS`); joining a parent to several children and then `SUM`ming parent amounts inflates the total (fan-out): aggregate children first; `DISTINCT` can hide duplicates you should report; `GROUP BY` + `HAVING` filters groups after aggregation, `WHERE` filters rows before; business keys (email, external ref) need duplicates checks even when the surrogate key is unique; text compare is collation/case dependent.

## 3. Before/after validation of a data-changing process (E13)
Pattern: snapshot the affected set before the operation (`orders_before`), run the operation in the test environment, then prove (a) the expected rows changed in the expected way, (b) nothing else changed, (c) no rows were lost or created unexpectedly, (d) totals/invariants still hold. Example: batch "cancel stale NEW orders" is expected to change only rows that were NEW and became CANCELLED.
```sql
-- id: sql_before_after_unexpected
SELECT b.order_id, b.status AS before_status, o.status AS after_status, 'changed unexpectedly' AS finding
FROM orders_before b
JOIN orders o ON o.order_id = b.order_id
WHERE (b.status <> o.status
       OR (b.status IS NULL AND o.status IS NOT NULL) OR (b.status IS NOT NULL AND o.status IS NULL)
       OR (b.total_amount IS NULL AND o.total_amount IS NOT NULL) OR (b.total_amount IS NOT NULL AND o.total_amount IS NULL)
       OR ROUND(b.total_amount, 2) <> ROUND(o.total_amount, 2))
  AND CASE WHEN b.status = 'NEW' AND o.status = 'CANCELLED'
            AND b.total_amount IS NOT NULL AND o.total_amount IS NOT NULL
            AND ROUND(b.total_amount, 2) = ROUND(o.total_amount, 2) THEN 0 ELSE 1 END = 1
UNION ALL
SELECT b.order_id, b.status, NULL, 'deleted' FROM orders_before b
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = b.order_id)
ORDER BY 1;
```
Note the explicit NULL handling and the `CASE` wrapper: a plain `NOT (a AND b)` evaluates to NULL (row silently dropped) when a status is NULL; the first version of this query missed a NEW -> NULL change for exactly that reason, found by the test. Also compare counts by status before/after and check audit-log rows were written for each change. Re-running the operation twice must be safe (idempotent) or must be blocked: test it.

## 4. Transactions and concurrency (E11, E12): concepts and test ideas
- **ACID**: atomicity (all-or-nothing), consistency (constraints/invariants hold), isolation (concurrent transactions do not see each other's partial work as the isolation level promises), durability (committed data survives restart).
- **Atomicity tests**: force a failure mid-operation (constraint violation on the second statement, killed process, timeout) and verify no partial rows remain (verified with a rollback test in `test_sql_examples.py`); check multi-table operations (order + items + payment + stock) end in a consistent state or none.
- **Isolation anomalies to probe** (what is possible depends on the engine and configured level, which is `UNKNOWN` until confirmed): dirty read, non-repeatable read, phantom read, lost update (two read-modify-write cycles), write skew. Design with two sessions and a fixed interleaving: `S1 BEGIN; S1 read; S2 BEGIN; S2 update+commit; S1 update/read again; S1 COMMIT` and assert on final state.
- **Concurrency scenarios**: two users editing one record (optimistic version/ETag check vs last-write-wins), double submission of the same payment, simultaneous stock decrement to below zero, unique-key race on insert, deadlock (two transactions locking in opposite order: the application must retry or fail cleanly), long transactions blocking others, lock timeouts, job running during peak writes.
- **Evidence**: final-state queries plus logs; a single run proves little for race conditions, so state the number of repetitions and that absence of failure is not proof.

## 4b. Other database objects
Constraints (PK/FK/UNIQUE/CHECK/NOT NULL): try to violate each with a direct insert/update in a disposable copy and confirm it is rejected (a rule enforced only in application code is a risk to report); views: compare view output with the base-table query for the same filter, including NULL and duplicate handling; triggers and stored procedures: test each branch with inputs and verify side effects (audit rows, derived columns), idempotency of re-runs, error/rollback behaviour and permissions; indexes/uniqueness: a double-booking or duplicate-key race is only prevented by a UNIQUE constraint or locking, not by an application-side check alone.

## 5. Using results
Report each validation as: check | query ID | expected | actual (counts and example keys) | verdict | follow-up. A non-empty result of a "find violations" query is a finding, not a proof of root cause: label the cause `HYPOTHESIS` until traced. Quote only synthetic or masked identifiers in deliverables.
