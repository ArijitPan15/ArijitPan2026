from contextlib import redirect_stderr, redirect_stdout
from io import StringIO
from unittest import TestCase
from unittest.mock import patch

from practice.__main__ import main
from practice.catalog import resolve


class OfflinePractice(TestCase):
    def play(self, args, inputs):
        with (
            redirect_stdout(StringIO()) as out,
            patch("builtins.input", side_effect=inputs),
        ):
            main(args)
            return out.getvalue()

    def test_hint_and_invalid_input_do_not_count(self):
        q = resolve("slicing-01")
        output = self.play(["--item", q.key], ["h", "one", str(q.question.answer)])
        self.assertIn(q.skill.hint, output)
        self.assertIn("Score 1/1", output)
        self.assertIn(q.question.explanation, output)

    def test_seeded_repeat_and_skip(self):
        args = ["--track", "java", "--count", "3", "--seed", "7"]
        output = self.play(args, ["s", "s", "s"])
        self.assertEqual(output, self.play(args, ["s", "s", "s"]))
        self.assertIn("Skipped 3", output)

    def test_finish_and_list(self):
        self.assertIn("1000 exercises", self.play(["--list"], []))
        self.assertIn("Score 0/0", self.play([], ["q"]))
        self.assertIn("Score 0/0", self.play([], [EOFError()]))

    def test_invalid_options(self):
        for args in (
            ["--count", "0"],
            ["--item", "bad"],
            ["--track", "sql", "--count", "126"],
        ):
            with self.assertRaises(SystemExit), redirect_stderr(StringIO()):
                main(args)
