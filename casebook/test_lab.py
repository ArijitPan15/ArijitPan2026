"""Regression checks for the casebook runner and known-answer examples."""

import sqlite3
import unittest

from casebook import lab


class RunnerTests(unittest.TestCase):
    def test_order_and_multiplicity_are_independent(self):
        a, b = [(1,), (1,), (2,)], [(2,), (1,), (1,)]
        self.assertTrue(lab.matches(a, b, False))
        self.assertFalse(lab.matches(a, b, True))
        self.assertFalse(lab.matches(a, b[:-1], False))

    def test_read_only(self):
        with self.assertRaises(sqlite3.DatabaseError):
            lab.execute("CREATE TABLE x(id);", "DELETE FROM x")

    def test_bounded_results(self):
        query = "WITH RECURSIVE t(i) AS (SELECT 1 UNION ALL SELECT i+1 FROM t) SELECT i FROM t"
        with self.assertRaisesRegex(ValueError, "1000 rows"):
            lab.execute("", query)

    def test_rejects_multiple_statements(self):
        with self.assertRaises(sqlite3.Error):
            lab.execute("", "SELECT 1; SELECT 2")

    def test_invalid_key(self):
        with self.assertRaises(ValueError):
            lab.locate("1/../3")

    def test_unassigned_ticket(self):
        folder, prompt = lab.locate("1/1")
        self.assertEqual(prompt.sample, [(5,)])
        self.assertEqual(prompt.extended, [(5,), (10,)])
        lab.verify(folder, prompt, "SELECT id FROM tickets WHERE owner IS NULL ORDER BY opened")

    def test_sample_only_solution_fails(self):
        folder, prompt = lab.locate("01/01")
        with self.assertRaisesRegex(ValueError, "extended"):
            lab.verify(folder, prompt, "SELECT 5")

    def test_equal_priorities_keep_tied_ranks(self):
        data = "CREATE TABLE x(n); INSERT INTO x VALUES (7), (7), (9);"
        _, actual = lab.execute(data, "SELECT rank() OVER (ORDER BY n) FROM x ORDER BY n")
        self.assertEqual(actual, [(1,), (1,), (3,)])


if __name__ == "__main__":
    unittest.main()
