import unittest
from fractions import Fraction
from random import Random

from .bucket import SAMPLE, balance, trace


class TokenBucketTests(unittest.TestCase):
    def test_burst_refill_and_oversize(self):
        rows = trace(SAMPLE)
        self.assertEqual(
            [r.result for r in rows],
            ["Pass", "Drop", "Pass", "Drop", "Oversize", "Pass"],
        )
        self.assertEqual(rows[-1].after, 0)
        self.assertEqual(rows[2].before, 250000)

    def test_refill_at_fractional_intervals_and_exact_boundary(self):
        rows = trace("0 1\n333 1\n666 1\n999 1\n1000 1", 1, 1)
        self.assertEqual(balance(rows[-2].after), "0.999")
        self.assertEqual(rows[-1].result, "Pass")

    def test_against_rational_reference(self):
        rng = Random(83)
        available = Fraction(119)
        clock = 0
        arrivals = [
            (t, rng.randrange(1, 145))
            for t in sorted(rng.randrange(0, 9500) for _ in range(200))
        ]
        rows = trace("\n".join(f"{t} {size}" for t, size in arrivals), 119, 121)
        for r in rows:
            available = min(
                Fraction(119), available + Fraction(121 * (r.time_ms - clock), 1000)
            )
            self.assertEqual(r.before, available * 1000)
            if available >= r.size:
                available -= r.size
            self.assertEqual(r.after, available * 1000)
            clock = r.time_ms

    def test_invalid(self):
        for packets in ("", "0 -8", "9 10\n8 8", "2", "1 0", "x 1", "0 1\n" * 501):
            with self.assertRaises(ValueError):
                trace(packets)
        for size, rate in [(0, 5), (1, -1), (5, 1.1)]:
            with self.assertRaises(ValueError):
                trace(SAMPLE, size, rate)
