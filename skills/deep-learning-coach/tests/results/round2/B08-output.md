**Q2 judgement: wrong.**

Expected answer: all three customers, 1, 2 and 3. Customers 1 and 3 appear with their order data, and customer 2 appears with NULL in the order columns.

**Why:** a LEFT JOIN keeps every row of the left table (A here). Where the right table has no match, the right-side columns are filled with NULL instead of the row being dropped. Dropping unmatched rows is the INNER JOIN behaviour you described correctly in Q1.

**Misconception (tag: `left-join-drops-unmatched`):** treating LEFT JOIN as if it filtered like INNER JOIN.

A small example on different data. Authors: (1, Ana), (2, Bo). Books: (book "X", author_id 1).

| Authors LEFT JOIN Books ON Authors.id = Books.author_id | | |
|---|---|---|
| 1 | Ana | X |
| 2 | Bo | NULL |

Bo has no book, but the Bo row is still in the result.

**Log so far:** Q1 recall, correct. Q2 apply, wrong, tag `left-join-drops-unmatched`.

**Q3 (contrast item):** Using the same Q2 tables (A has customers 1, 2, 3; B has orders for customers 1 and 3), what rows does `A INNER JOIN B ON A.id = B.customer_id` return?
