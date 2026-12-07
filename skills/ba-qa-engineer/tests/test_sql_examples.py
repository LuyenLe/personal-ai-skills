#!/usr/bin/env python3
"""Executes every SQL block in references/database-testing.md against a synthetic SQLite fixture with
defects injected on purpose and asserts that each query finds exactly those defects (capabilities E1-E13).
Run: python3 tests/test_sql_examples.py
"""
import os, re, sqlite3, tempfile, unittest

HERE = os.path.dirname(os.path.abspath(__file__))
MD = os.path.join(HERE, "..", "references", "database-testing.md")


def blocks():
    txt = open(MD, encoding="utf-8").read()
    return {m.group(1): m.group(2) for m in re.finditer(r"```sql\n-- id: (\w+)\n(.*?)```", txt, re.S)}


def build():
    q = blocks()
    db = sqlite3.connect(":memory:")
    db.executescript(q["schema"])
    db.executemany("INSERT INTO customers VALUES(?,?,?,?)", [
        (1, "a@x.test", "active", "2025-12-01"), (2, "B@x.test", "active", "2025-12-01"),
        (3, " b@x.test ", "active", "2025-12-02"), (4, None, "active", "2025-12-03"),
        (5, "", "active", "2025-12-03"), (6, "f@x.test", "active", "2025-12-04"), (7, "not-an-email", "active", "2025-12-05")])
    db.executemany("INSERT INTO orders VALUES(?,?,?,?,?,?)", [
        (101, 1, "PAID", 30, "USD", "2026-01-01"), (102, 1, "NEW", 10, "USD", "2026-01-05"),
        (103, 2, "SHIPPED", 50, "USD", "2026-01-02"), (104, 99, "PAID", 20, "USD", "2026-01-03"),
        (105, 3, "PAID", 40, "USD", "2026-01-03"), (106, 6, "WEIRD", 15, "USD", "2026-01-04"),
        (107, 2, None, 5, "USD", "2026-01-03"), (108, 6, "CANCELLED", 12, "USD", "2026-01-06")])
    db.executemany("INSERT INTO order_items VALUES(?,?,?,?,?)", [
        (1, 101, 1, 2, 10), (2, 101, 2, 1, 10), (3, 102, 1, 1, 10), (4, 103, 1, 5, 10), (5, 104, 3, 1, 20),
        (6, 105, 4, 1, 35), (7, 106, 5, 3, 5), (8, 107, 6, 1, 5), (9, 999, 1, 1, 1)])
    db.executemany("INSERT INTO payments VALUES(?,?,?,?,?)", [
        (1, 101, 30, "COMPLETED", "2026-01-01T10:00"), (2, 103, 50, "COMPLETED", "2026-01-02T10:00"),
        (3, 104, 20, "COMPLETED", "2026-01-03T10:00"), (4, 104, 20, "COMPLETED", "2026-01-03T10:00"),
        (5, 102, 10, "COMPLETED", "2026-01-04T10:00")])
    db.executemany("INSERT INTO src_orders VALUES(?,?,?,?)", [
        (101, 1, 30, "PAID"), (102, 1, 10, "NEW"), (103, 2, 50, "SHIPPED"), (104, 99, 25, "PAID"),
        (105, 3, 40, "PAID"), (106, 6, 15, "NEW"), (107, 2, 5, "NEW"), (109, 7, 9, "PAID")])
    db.executemany("INSERT INTO orders_before VALUES(?,?,?)", [
        (103, "SHIPPED", 50), (104, "PAID", 25), (107, "NEW", 5), (108, "NEW", 12), (130, "NEW", 7)])
    return db, q


class SqlExamples(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.db, cls.q = build()

    def run_q(self, name):
        return self.db.execute(self.q[name]).fetchall()

    def test_sql_all_blocks_present(self):
        expected = {"schema", "sql_count_recon", "sql_sum_recon", "sql_missing_in_target", "sql_extra_in_target", "sql_field_mismatch",
                    "sql_orphan_orders", "sql_orphan_items", "sql_duplicate_emails", "sql_required_nulls", "sql_invalid_status",
                    "sql_total_mismatch", "sql_paid_without_payment", "sql_overpaid", "sql_duplicate_payments",
                    "sql_payment_before_order", "sql_latest_order_per_customer", "sql_before_after_unexpected",
                    "sql_except_recon", "sql_dedupe_row_number", "sql_format_checks"}
        self.assertEqual(expected, set(self.q))

    def test_sql_count_equal_but_content_differs(self):  # equal counts hide offsetting differences
        self.assertEqual([(8, 8)], self.run_q("sql_count_recon"))

    def test_sql_sum_recon(self):
        self.assertEqual([(184.0, 182.0)], self.run_q("sql_sum_recon"))

    def test_sql_missing_extra(self):
        self.assertEqual([(109,)], self.run_q("sql_missing_in_target"))
        self.assertEqual([(108,)], self.run_q("sql_extra_in_target"))

    def test_sql_field_mismatch_incl_null_vs_value(self):
        self.assertEqual([104, 106, 107], [r[0] for r in self.run_q("sql_field_mismatch")])

    def test_sql_referential_integrity(self):
        self.assertEqual([(104, 99)], self.run_q("sql_orphan_orders"))
        self.assertEqual([(9, 999)], self.run_q("sql_orphan_items"))

    def test_sql_duplicates_and_nulls(self):
        self.assertEqual([("b@x.test", 2, 2)], self.run_q("sql_duplicate_emails"))
        self.assertEqual([(4,), (5,)], self.run_q("sql_required_nulls"))
        self.assertEqual([(104, 20, "2026-01-03T10:00", 2)][0][:2], self.run_q("sql_duplicate_payments")[0][:2])
        self.assertEqual(1, len(self.run_q("sql_duplicate_payments")))

    def test_sql_invalid_status_incl_null(self):
        self.assertEqual([(106, "WEIRD"), (107, None)], self.run_q("sql_invalid_status"))

    def test_sql_total_mismatch_groupby_having_incl_no_items(self):
        self.assertEqual([(105, 40, 35), (108, 12, 0)], self.run_q("sql_total_mismatch"))

    def test_sql_subqueries_payment_rules(self):
        self.assertEqual([(105,)], self.run_q("sql_paid_without_payment"))
        self.assertEqual([(104, 20, 40)], self.run_q("sql_overpaid"))
        self.assertEqual([(5, 102)], self.run_q("sql_payment_before_order"))

    def test_sql_latest_per_group_subquery(self):
        self.assertEqual([(1, 102, "2026-01-05"), (2, 107, "2026-01-03"), (3, 105, "2026-01-03"), (6, 108, "2026-01-06"), (99, 104, "2026-01-03")],
                         self.run_q("sql_latest_order_per_customer"))

    def test_sql_before_after(self):
        rows = self.run_q("sql_before_after_unexpected")
        self.assertEqual([(104, "changed unexpectedly"), (107, "changed unexpectedly"), (130, "deleted")], [(r[0], r[3]) for r in rows])
        self.assertNotIn(108, [r[0] for r in rows])  # NEW -> CANCELLED is the expected change


    def test_sql_set_based_recon_dedupe_and_format(self):
        r = self.run_q("sql_except_recon")
        self.assertEqual({("in_source_not_target", 104), ("in_source_not_target", 106), ("in_source_not_target", 107), ("in_source_not_target", 109),
                          ("in_target_not_source", 104), ("in_target_not_source", 106), ("in_target_not_source", 107), ("in_target_not_source", 108)}, {(x[0], x[1]) for x in r})
        self.assertEqual([(3, "b@x.test", 2)], self.run_q("sql_dedupe_row_number"))
        self.assertEqual([("bad_email_shape", 7, "not-an-email")], self.run_q("sql_format_checks"))

    def test_sql_null_amount_differences_are_not_silently_dropped(self):  # review finding R-04
        db = sqlite3.connect(":memory:")
        db.executescript(self.q["schema"])
        db.executemany("INSERT INTO src_orders VALUES(?,?,?,?)", [(301, 1, 50, "PAID"), (302, 1, None, "PAID"), (303, 1, None, "PAID"), (304, 1, 10, "PAID")])
        db.executemany("INSERT INTO orders VALUES(?,?,?,?,?,?)", [(301, 1, "PAID", None, "USD", "2026-01-01"), (302, 1, "PAID", 10, "USD", "2026-01-01"),
                                                                    (303, 1, "PAID", None, "USD", "2026-01-01"), (304, 1, "PAID", 10, "USD", "2026-01-01"),
                                                                    (321, 1, "NEW", None, "USD", "2026-01-01"), (322, 1, "NEW", None, "USD", "2026-01-01"), (323, 1, "NEW", -5, "USD", "2026-01-01")])
        db.executemany("INSERT INTO order_items VALUES(?,?,?,?,?)", [(1, 321, 1, 1, 50)])
        self.assertEqual([301, 302], [r[0] for r in db.execute(self.q["sql_field_mismatch"]).fetchall()])  # 303 NULL vs NULL is equal
        self.assertEqual([301, 302, 303, 321, 322], [r[0] for r in db.execute(self.q["sql_total_mismatch"]).fetchall() if r[0] != 304][:5])
        self.assertEqual([("non_positive_total", 323, -5)], [r for r in db.execute(self.q["sql_format_checks"]).fetchall()])
        db.executemany("INSERT INTO orders_before VALUES(?,?,?)", [(301, "PAID", 50), (302, "PAID", None), (304, "PAID", 10)])
        got = {r[0] for r in db.execute(self.q["sql_before_after_unexpected"]).fetchall()}
        self.assertEqual({301, 302}, got)  # 50 -> NULL and NULL -> 10, status unchanged
        self.assertEqual({("in_source_not_target", 301), ("in_source_not_target", 302), ("in_target_not_source", 301), ("in_target_not_source", 302), ("in_target_not_source", 321), ("in_target_not_source", 322), ("in_target_not_source", 323)},
                         {(x[0], x[1]) for x in db.execute(self.q["sql_except_recon"]).fetchall()})

    def test_sql_negative_control_clean_data_returns_nothing(self):
        db = sqlite3.connect(":memory:")
        db.executescript(self.q["schema"])
        db.execute("INSERT INTO customers VALUES(1,'a@x.test','active','2026-01-01')")
        db.execute("INSERT INTO orders VALUES(1,1,'PAID',10,'USD','2026-01-02')")
        db.execute("INSERT INTO order_items VALUES(1,1,1,1,10)")
        db.execute("INSERT INTO payments VALUES(1,1,10,'COMPLETED','2026-01-02T09:00')")
        db.execute("INSERT INTO src_orders VALUES(1,1,10,'PAID')")
        for n in ("sql_missing_in_target", "sql_extra_in_target", "sql_field_mismatch", "sql_orphan_orders", "sql_orphan_items", "sql_duplicate_emails",
                  "sql_required_nulls", "sql_invalid_status", "sql_total_mismatch", "sql_paid_without_payment", "sql_overpaid",
                  "sql_duplicate_payments", "sql_payment_before_order", "sql_before_after_unexpected", "sql_except_recon", "sql_dedupe_row_number", "sql_format_checks"):
            self.assertEqual([], db.execute(self.q[n]).fetchall(), n)

    def test_sql_not_in_null_pitfall_documented_claim(self):  # the doc claims NOT IN with a NULL returns nothing
        db = sqlite3.connect(":memory:")
        db.executescript("CREATE TABLE a(x INT); CREATE TABLE b(y INT); INSERT INTO a VALUES(1),(2); INSERT INTO b VALUES(1),(NULL);")
        self.assertEqual([], db.execute("SELECT x FROM a WHERE x NOT IN (SELECT y FROM b)").fetchall())
        self.assertEqual([(2,)], db.execute("SELECT x FROM a WHERE NOT EXISTS (SELECT 1 FROM b WHERE b.y = a.x)").fetchall())

    def test_sql_transaction_atomicity_rollback(self):
        db = sqlite3.connect(":memory:", isolation_level=None)
        db.execute("CREATE TABLE t(a INTEGER PRIMARY KEY, b TEXT NOT NULL)")
        db.execute("BEGIN")
        db.execute("INSERT INTO t VALUES(1,'x')")
        with self.assertRaises(sqlite3.IntegrityError):
            db.execute("INSERT INTO t VALUES(2,NULL)")
        db.execute("ROLLBACK")
        self.assertEqual(0, db.execute("SELECT COUNT(*) FROM t").fetchone()[0])

    def test_sql_concurrency_lost_update_vs_atomic_update(self):
        d = tempfile.mkdtemp()
        path = os.path.join(d, "c.db")
        a = sqlite3.connect(path, isolation_level=None)
        b = sqlite3.connect(path, isolation_level=None)
        a.execute("CREATE TABLE acct(id INT PRIMARY KEY, bal INT)")
        a.execute("INSERT INTO acct VALUES(1,100)")
        # read-modify-write in application code: S1 reads, S2 commits a change, S1 writes a stale value
        stale = a.execute("SELECT bal FROM acct WHERE id=1").fetchone()[0]
        b.execute("UPDATE acct SET bal = bal - 30 WHERE id=1")
        a.execute("UPDATE acct SET bal = ? WHERE id=1", (stale - 20,))
        self.assertEqual(80, a.execute("SELECT bal FROM acct").fetchone()[0])  # expected 50: the -30 was lost
        a.execute("UPDATE acct SET bal = 100 WHERE id=1")
        b.execute("UPDATE acct SET bal = bal - 30 WHERE id=1")
        a.execute("UPDATE acct SET bal = bal - 20 WHERE id=1")
        self.assertEqual(50, a.execute("SELECT bal FROM acct").fetchone()[0])  # atomic update keeps both


if __name__ == "__main__":
    unittest.main(verbosity=2)
