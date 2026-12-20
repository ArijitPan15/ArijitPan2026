from unittest import TestCase

from practice.engine import VARIANTS, Question, skill


@skill("double", "Doubling", "Add the number to itself.")
def double(n):
    return Question("What is the result?", f"{n} * 2", 2 * n, f"Add {n} and {n}.")


class EngineTests(TestCase):
    def test_range(self):
        self.assertEqual(double.item(VARIANTS).answer, 2 * VARIANTS)
        for value in (0, -1, True, 2.0, VARIANTS + 1):
            with self.assertRaises(ValueError):
                double.item(value)

    def test_answer_normalization(self):
        item = double.item(2)
        self.assertTrue(item.check(" +004 "))
        self.assertFalse(item.check("-4"))

    def test_reject_expressions_and_oversize_input(self):
        for value in ("", "4.0", "4 + 4", "1e2", "1" * 13, "4\n1", "４", None):
            with self.assertRaises(ValueError):
                double.item(1).check(value)

    def test_missing_fields(self):
        with self.assertRaises(ValueError):
            Question("Prompt", " ", 1, "Reason")
        with self.assertRaises(ValueError):
            Question("Prompt", "Example", True, "Reason")
