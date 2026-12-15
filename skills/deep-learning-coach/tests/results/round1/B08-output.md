**Q2: not correct.** Expected answer: customers 1, 2 and 3. A LEFT JOIN keeps every row of the left table (A). Customer 2 stays in the result, and the B columns (such as the order fields) are NULL for that row because no order matches.

**Why:** Your reasoning "no order, so it is dropped" is the rule for INNER JOIN, which you stated correctly in Q1. A LEFT JOIN differs in one respect: an unmatched left row is kept and padded with NULLs, not removed.

**Misconception (tagged for the log):** `left-join-drops-unmatched` (treating LEFT JOIN as INNER JOIN).

**Log so far**
| Item | Kind | Correct | Hint | Tag |
|---|---|---|---|---|
| Q1 | recall | yes | no | - |
| Q2 | apply | no | no | left-join-drops-unmatched |

Next is a contrast item on the same tables (A: customers 1, 2, 3; B: orders for customers 1 and 3).

**Q3:** Compare A INNER JOIN B ON A.id = B.customer_id with A LEFT JOIN B ON A.id = B.customer_id. Which customer appears in one result but not the other, and what do the B columns contain for that customer?
