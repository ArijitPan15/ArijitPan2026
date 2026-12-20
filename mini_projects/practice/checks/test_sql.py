import sqlite3
from contextlib import closing
from unittest import TestCase

from practice.engine import VARIANTS
from practice.topics import sql


class SQLAnswers(TestCase):
    def test_run_reference_queries(self):
        with closing(sqlite3.connect(":memory:")) as db:
            db.execute(
                "CREATE TABLE scores (id INTEGER PRIMARY KEY, team TEXT, points INTEGER)"
            )
            for n in range(1, VARIANTS + 1):
                db.execute("DELETE FROM scores")
                db.executemany("INSERT INTO scores VALUES (?,?,?)", sql.rows(n))
                for skill in sql.SKILLS:
                    item = skill.item(n)
                    statement = item.example.split("\n\n")[-1]
                    with self.subTest(question=skill.key, n=n):
                        self.assertEqual(
                            db.execute(statement).fetchall(), [(item.answer,)]
                        )

    def test_null_and_distinct_examples(self):
        self.assertIn("NULL", sql.rank.item(3).example)
        self.assertEqual(sql.rank.item(8).answer, 8)
