## Scope and approach

You want a set of SELECT-only checks that localise what the migration broke. Finance reports two symptoms: totals that don't match, and orders that "look off".

I haven't seen your data, so I can't say what is wrong yet. Every check below is a finding detector, and a non-empty result is evidence, not a root cause.

**Dialect and schema:** SQLite, using exactly the schema you pasted. The queries ran without syntax errors against empty copies of your five tables. I did not run them on your data.

**Assumptions**
- A-01: Money is compared at 2 decimals (`ROUND(x, 2)`). Confirm the real precision.
- A-02: `orders.total_amount` should equal the sum of `qty * unit_price` over the order's items. This is a common rule, but it is not in your message. Q10 tests it. If your business adds tax, shipping or discounts, the mismatches will be noise.
- A-03: `src_orders` is the source of truth for `order_id`, `customer_id`, `total_amount` and `status`. It carries no currency, dates or items, so those fields can only be checked for internal consistency, not against the source.
- A-04: Status mapping is 1:1 (same label in source and target). Q08 will show whether the old system used different labels.
- A-05: A PAID or SHIPPED order should have COMPLETED payments adding up to its total. Not stated in your message. Q14a and Q15 test it.

**Safety:** SELECT-only. Run these on the migrated database or a copy of it, not on a live system you can't afford to slow down. Add `LIMIT` if the tables are large. Don't paste real customer emails into tickets. Quote order IDs only.

## How to run them

Run in order, from coarse to fine. If a level fails, explain it before going deeper. For example, don't chase field mismatches until you know whether rows are missing or duplicated.

Violation queries: 0 rows = pass. Any row is a finding.

### Level 1: Reconciliation against the source (does the migrated data match src_orders?)

```sql
-- Q01 Row counts. Also checks whether the SOURCE has duplicate ids (src_orders has no primary key).
SELECT (SELECT COUNT(*) FROM src_orders) AS src_rows,
       (SELECT COUNT(DISTINCT order_id) FROM src_orders) AS src_distinct_ids,
       (SELECT COUNT(*) FROM orders) AS tgt_rows;
```
```sql
-- Q02 Control totals (and NULL totals, which SUM silently skips)
SELECT (SELECT ROUND(SUM(total_amount), 2) FROM src_orders) AS src_total,
       (SELECT ROUND(SUM(total_amount), 2) FROM orders)     AS tgt_total,
       (SELECT COUNT(*) FROM src_orders WHERE total_amount IS NULL) AS src_null_totals,
       (SELECT COUNT(*) FROM orders WHERE total_amount IS NULL)     AS tgt_null_totals;
```
```sql
-- Q03 Duplicate order ids in the source extract (0 rows = pass)
SELECT order_id, COUNT(*) AS n FROM src_orders GROUP BY order_id HAVING COUNT(*) > 1 ORDER BY order_id;
```
```sql
-- Q04 Orders in source but missing in target (0 rows = pass)
SELECT s.order_id FROM src_orders s
LEFT JOIN orders o ON o.order_id = s.order_id
WHERE o.order_id IS NULL ORDER BY s.order_id;
```
```sql
-- Q05 Orders in target that are not in the source (0 rows = pass)
SELECT o.order_id FROM orders o
LEFT JOIN src_orders s ON s.order_id = o.order_id
WHERE s.order_id IS NULL ORDER BY o.order_id;
```
```sql
-- Q06 Field-level differences in status or total (NULL-safe; 0 rows = pass)
SELECT s.order_id, s.status AS src_status, o.status AS tgt_status,
       s.total_amount AS src_total, o.total_amount AS tgt_total,
       ROUND(COALESCE(o.total_amount, 0) - COALESCE(s.total_amount, 0), 2) AS diff
FROM src_orders s
JOIN orders o ON o.order_id = s.order_id
WHERE s.status <> o.status
   OR (s.status IS NULL AND o.status IS NOT NULL) OR (s.status IS NOT NULL AND o.status IS NULL)
   OR ROUND(s.total_amount, 2) <> ROUND(o.total_amount, 2)
   OR (s.total_amount IS NULL AND o.total_amount IS NOT NULL) OR (s.total_amount IS NOT NULL AND o.total_amount IS NULL)
ORDER BY s.order_id;
```
```sql
-- Q07 Customer reassigned or lost during migration (0 rows = pass)
SELECT s.order_id, s.customer_id AS src_customer, o.customer_id AS tgt_customer
FROM src_orders s JOIN orders o ON o.order_id = s.order_id
WHERE s.customer_id <> o.customer_id
   OR (s.customer_id IS NULL AND o.customer_id IS NOT NULL)
   OR (s.customer_id IS NOT NULL AND o.customer_id IS NULL)
ORDER BY s.order_id;
```
```sql
-- Q08 Status distribution, source vs target (reveals mapping problems at a glance)
SELECT 'src' AS side, status, COUNT(*) AS n, ROUND(SUM(total_amount), 2) AS total FROM src_orders GROUP BY status
UNION ALL
SELECT 'tgt', status, COUNT(*), ROUND(SUM(total_amount), 2) FROM orders GROUP BY status
ORDER BY 2, 1;
```

### Level 2: Internal consistency of the migrated data

```sql
-- Q09 Invalid order status (valid set from your message; 0 rows = pass)
SELECT order_id, status FROM orders
WHERE status IS NULL OR status NOT IN ('NEW', 'PAID', 'SHIPPED', 'CANCELLED')
ORDER BY order_id;
```
```sql
-- Q10 Order total <> sum of its items (depends on A-02; orders with no items show items_total = 0)
SELECT o.order_id, o.total_amount, COALESCE(SUM(i.qty * i.unit_price), 0) AS items_total, COUNT(i.item_id) AS n_items
FROM orders o
LEFT JOIN order_items i ON i.order_id = o.order_id
GROUP BY o.order_id, o.total_amount
HAVING ROUND(o.total_amount, 2) <> ROUND(COALESCE(SUM(i.qty * i.unit_price), 0), 2)
ORDER BY o.order_id;
```
```sql
-- Q11 Implausible item rows (NULL, zero or negative qty or price)
-- Whether negative prices are legitimate (credits/returns) is UNKNOWN.
SELECT item_id, order_id, qty, unit_price FROM order_items
WHERE qty IS NULL OR qty <= 0 OR unit_price IS NULL OR unit_price < 0
ORDER BY item_id;
```
```sql
-- Q12a Orders pointing to a customer that does not exist
SELECT o.order_id, o.customer_id FROM orders o
WHERE NOT EXISTS (SELECT 1 FROM customers c WHERE c.customer_id = o.customer_id)
ORDER BY o.order_id;
-- Q12b Items pointing to an order that does not exist
SELECT i.item_id, i.order_id FROM order_items i
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = i.order_id)
ORDER BY i.item_id;
-- Q12c Payments pointing to an order that does not exist
SELECT p.payment_id, p.order_id FROM payments p
WHERE NOT EXISTS (SELECT 1 FROM orders o WHERE o.order_id = p.order_id)
ORDER BY p.payment_id;
```
```sql
-- Q13 Duplicate payments (same order, amount and timestamp)
SELECT order_id, amount, paid_at, COUNT(*) AS n
FROM payments GROUP BY order_id, amount, paid_at HAVING COUNT(*) > 1 ORDER BY order_id;
```
```sql
-- Q14a PAID orders without a COMPLETED payment
SELECT o.order_id FROM orders o
WHERE o.status = 'PAID'
  AND NOT EXISTS (SELECT 1 FROM payments p WHERE p.order_id = o.order_id AND p.status = 'COMPLETED')
ORDER BY o.order_id;
-- Q14b NEW or CANCELLED orders that DO have completed payments (review only: refunds and cancellations may legitimately do this, rule UNKNOWN)
SELECT o.order_id, o.status, COUNT(*) AS completed_payments, SUM(p.amount) AS paid
FROM orders o JOIN payments p ON p.order_id = o.order_id AND p.status = 'COMPLETED'
WHERE o.status IN ('NEW', 'CANCELLED')
GROUP BY o.order_id, o.status ORDER BY o.order_id;
```
```sql
-- Q15 Paid amount vs order total for PAID/SHIPPED orders (over- AND under-payment).
-- Payments are aggregated in a subquery first so the join cannot multiply rows.
-- Whether partial payments are allowed is UNKNOWN, so treat underpaid rows as questions, not defects.
SELECT o.order_id, o.status, o.total_amount, COALESCE(p.paid, 0) AS paid,
       ROUND(COALESCE(p.paid, 0) - o.total_amount, 2) AS diff
FROM orders o
LEFT JOIN (SELECT order_id, SUM(amount) AS paid FROM payments WHERE status = 'COMPLETED' GROUP BY order_id) p
       ON p.order_id = o.order_id
WHERE o.status IN ('PAID', 'SHIPPED')
  AND ROUND(COALESCE(p.paid, 0), 2) <> ROUND(o.total_amount, 2)
ORDER BY o.order_id;
```
```sql
-- Q16 Currency distribution (valid currencies are UNKNOWN; look for NULL, mixed or odd values)
SELECT currency, COUNT(*) AS n, ROUND(SUM(total_amount), 2) AS total
FROM orders GROUP BY currency ORDER BY n DESC;
```
```sql
-- Q17 Payment dated before its order
SELECT p.payment_id, p.order_id, p.paid_at, o.created_at
FROM payments p JOIN orders o ON o.order_id = p.order_id
WHERE p.paid_at < o.created_at ORDER BY p.payment_id;
```
```sql
-- Q18 Missing or malformed dates. Dates are TEXT, so the compare in Q17 is only valid if every value is ISO-formatted (YYYY-MM-DD...).
SELECT 'orders' AS tbl, order_id AS id, created_at AS value FROM orders
WHERE created_at IS NULL OR created_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*'
UNION ALL
SELECT 'payments', payment_id, paid_at FROM payments
WHERE status = 'COMPLETED' AND (paid_at IS NULL OR paid_at NOT GLOB '[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*')
ORDER BY 1, 2;
```
```sql
-- Q19a Duplicate customers by normalised email (a migration commonly creates these)
SELECT LOWER(TRIM(email)) AS norm_email, COUNT(*) AS n, MIN(customer_id) AS first_id
FROM customers WHERE email IS NOT NULL
GROUP BY LOWER(TRIM(email)) HAVING COUNT(*) > 1 ORDER BY norm_email;
-- Q19b Customers with missing email
SELECT customer_id FROM customers WHERE email IS NULL OR TRIM(email) = '' ORDER BY customer_id;
```

## How to read the results

Report each check as: check | expected | actual (count and example order IDs) | verdict | follow-up.

| If you see... | It means (status) | Next step |
|---|---|---|
| Q01 `src_rows` > `src_distinct_ids` | The source extract itself has duplicate ids. Source-side sums are inflated, so a "total mismatch" may come from the extract, not the migration. (CONFIRMED if shown.) | Look at Q03. Fix or de-duplicate the source before drawing conclusions. |
| Q01 counts differ | Rows lost or duplicated. | Q04 and Q05 list which ones. |
| Q01 counts equal but Q04/Q05 not empty | Offsetting missing and extra rows. Equal counts prove nothing. | Investigate those ids. |
| Q02 totals differ but Q04, Q05 and Q06 are all empty | Not a data difference in these four fields. Check for NULL totals (the NULL counts in Q02), a duplicate in the source (Q03), or rounding/precision (A-01). | Compare unrounded sums. |
| Q02 totals differ and Q04 lists ids | Missing orders explain at least part of the gap. | Sum `src_orders.total_amount` for the ids in Q04 and compare it to the gap. |
| Q06 rows | Orders changed in transit. Look at the pattern: all on one status, a constant diff, a ratio (x100, x0.01 suggests a unit/scale error), a rounding-sized diff (cents) or a currency effect. | Group the Q06 rows by pattern. The pattern gives you the hypothesis. |
| Q08 differences | Status mapping or filtering problem (e.g. a legacy status mapped to the wrong target value, or a status column that defaulted). | Compare to the mapping spec, which I don't have (UNKNOWN). |
| Q09 rows | Statuses outside the valid set (including NULL). | Cross-check the same ids in Q06 and Q08. |
| Q10 rows | Header total and line items disagree. If Q06 is clean for those ids, the total was migrated faithfully and the items are wrong or missing. If Q06 is not clean, the total changed in migration. | Compare the Q10 ids to Q06 and to Q12b. |
| Q10 rows with `n_items` = 0 | Items missing entirely (a likely candidate for "orders look off"). | Check whether item loading ran. |
| Q12a/b/c rows | Referential breakage (the schema declares no foreign keys). | Check load order and whether parent rows were filtered out. |
| Q13 rows | Double-loaded payments. Together with Q15 overpaid rows, this is a likely cause of finance mismatches. | Hypothesis only: confirm against the source payments system. |
| Q14a / Q15 rows | Status and payment are inconsistent. The rule that PAID needs full COMPLETED payment is an assumption (A-05). | Ask finance to confirm the rule. |
| Q16 odd values | Currency not migrated or mixed. Summing across currencies makes totals meaningless. | Check whether finance's comparison assumed a single currency. |
| Q17/Q18 rows | Date corruption or format change (time zone, format, truncation). | Look at the raw values. |

**Verdict labels:** a non-empty violation query is `CONFIRMED` as a data finding in your results. Any cause you infer from it ("the loader double-inserted payments") is `HYPOTHESIS` until you trace it to the load job or the source. Don't state root causes in the incident ticket as facts.

**Severity and priority:** I can propose severity per finding once I see counts and money at stake (for example, missing or duplicated payments are higher impact than a cosmetic status label). Fix order is the owner's decision.

## What I can't tell you from here (UNKNOWN)

| # | UNKNOWN | Impact |
|---|---|---|
| Q-01 | The migration mapping rules (status mapping, currency handling, rounding). | I can't say which differences are "expected transformations". Every Q06/Q08 difference is a finding until the mapping says otherwise. |
| Q-02 | What exactly finance compares ("order totals" = sum over `orders`? vs which source? which date range? which currency?). | The "mismatch" may be in their report logic. Ask for their number and query. Q02 reproduces the tables-level view. |
| Q-03 | Business rules A-02 and A-05 (total = items; PAID = fully paid), and whether cancelled orders may keep payments or negative items exist. | Q10, Q14b, Q15 and Q11 can be noisy until confirmed. |
| Q-04 | Valid currencies and expected precision. | Q16 can only show distributions. |
| Q-05 | Whether the source system's payments/items are available for the same reconciliation. | Without them, payments and items can only be checked for internal consistency (Q10-Q15), not against the source. |

Questions that unblock most, in order: Q-02 (what finance actually compared), Q-01 (the mapping spec), Q-03 (the two rules).

## Suggested follow-ups

1. Send me the output of Q01, Q02, Q03 and Q08 (counts only, no personal data). I'll tell you where to dig next.
2. If Q06 or Q10 return rows, send up to 10 sample rows with the order_id masked or left as is. I'll help group the failure pattern.
3. Before re-running the migration, snapshot the affected orders so a before/after check can prove that nothing else changed.
