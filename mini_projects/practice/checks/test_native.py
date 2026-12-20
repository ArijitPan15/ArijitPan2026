import unittest
from itertools import islice

from practice.catalog import exercises
from practice.checks.native import compare_outputs, source


class CompilerChecks(unittest.TestCase):
    def test_report_replayable_key_for_wrong_result(self):
        for track in ("java", "cpp"):
            first, second = islice(exercises(track), 2)
            output = f"{first.question.answer}\n{second.question.answer + 1}\n"
            with self.assertRaisesRegex(RuntimeError, f"practice --item {second.key}"):
                compare_outputs([first, second], output)

    def test_report_missing_output(self):
        item = next(exercises("cpp"))
        with self.assertRaisesRegex(RuntimeError, "expected 1 outputs, received 0"):
            compare_outputs([item], "")

    def test_compiler_and_catalog_order_agree(self):
        for track in ("java", "cpp"):
            items = list(exercises(track))
            snippets = source(items)
            position = 0
            for item in items:
                position = snippets.index(item.question.example, position) + len(
                    item.question.example
                )
            compare_outputs(
                items, "\n".join(str(item.question.answer) for item in items)
            )
