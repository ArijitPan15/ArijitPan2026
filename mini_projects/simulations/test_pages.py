from random import Random
from unittest import TestCase

from .pages import POLICIES, SAMPLE, simulate


def faults(pages, n, policy):
    return sum(not s.hit for s in simulate(pages, n, policy))


class ReplacementTests(TestCase):
    def test_belady_anomaly(self):
        sequence = list(map(int, SAMPLE.split()))
        self.assertEqual(faults(sequence, 3, "fifo"), 9)
        self.assertEqual(faults(sequence, 4, "fifo"), 10)

    def test_recent_hit_changes_lru(self):
        self.assertEqual(simulate([0, 1, 0, 2], 2, "lru")[-1].evicted, 1)
        self.assertEqual(simulate([0, 1, 0, 2], 2, "fifo")[-1].evicted, 0)

    def test_second_chance(self):
        trace = simulate([0, 1, 2, 3, 1, 4], 3, "clock")
        self.assertEqual(trace[-1].evicted, 2)
        self.assertEqual(trace[-1].frames, (3, 1, 4))

    def test_one_frame(self):
        for policy in POLICIES:
            self.assertEqual(faults([1, 1, 2, 1], 1, policy), 3)

    def test_optimal_lower_bound_and_unique_frames(self):
        rng = Random(12)
        for _ in range(60):
            pages = [rng.randrange(8) for _ in range(24)]
            size = rng.randint(1, 5)
            best = faults(pages, size, "opt")
            for policy in POLICIES:
                trace = simulate(pages, size, policy)
                self.assertLessEqual(best, sum(not row.hit for row in trace))
                self.assertTrue(
                    all(len(set(s.frames)) == len(s.frames) <= size for s in trace)
                )

    def test_invalid(self):
        for pages, n, mode in [
            ([], 1, "fifo"),
            ([1], 0, "fifo"),
            ([-1], 1, "clock"),
            ([2], 1, "bad"),
        ]:
            with self.assertRaises(ValueError):
                simulate(pages, n, mode)
