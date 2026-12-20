import itertools
import unittest

from .skyline import Rectangle, analyse


class HistogramTests(unittest.TestCase):
    def test_default_and_ties(self):
        best, steps = analyse([2, 1, 5, 6, 2, 3])
        self.assertEqual(best, Rectangle(2, 4, 5))
        self.assertEqual([s.candidate.area for s in steps], [2, 6, 10, 3, 8, 6])
        self.assertEqual(analyse([4, 2, 0, 4])[0], Rectangle(0, 2, 2))
        self.assertEqual(analyse([0, 0]), (Rectangle(0, 0, 0), []))

    def test_every_small_input_against_all_intervals(self):
        for n in range(1, 7):
            for bars in itertools.product(range(4), repeat=n):
                best, events = analyse(bars)
                candidates = [
                    (min(bars[left:right]) * (right - left), -left, right)
                    for left in range(n)
                    for right in range(left + 1, n + 1)
                ]
                expected = max(candidates)
                if expected[0]:
                    self.assertEqual(
                        (best.area, -best.start, best.stop), expected, bars
                    )
                else:
                    self.assertEqual(best.area, 0)
                self.assertLessEqual(len(events), n)
                self.assertTrue(all(e.best.area >= e.candidate.area for e in events))

    def test_large_plateau(self):
        result, events = analyse([1000000] * 500)
        self.assertEqual(result.area, 500000000)
        self.assertEqual(len(events), 1)

    def test_bad_series(self):
        for heights in ([], [-1], [False], [2.2], [1] * 501, [1000001]):
            with self.assertRaises(ValueError):
                analyse(heights)
