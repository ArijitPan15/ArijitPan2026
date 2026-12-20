from unittest import TestCase

from .comparison import drives, memory, processors
from .cpu import SAMPLE, parse
from .disk import SAMPLE as DISK
from .pages import SAMPLE as PAGES


class ComparisonTests(TestCase):
    def test_arrivals_and_means(self):
        rows = {r.policy: r for r in processors(parse(SAMPLE), 2)}
        self.assertAlmostEqual(rows["RR"].waiting, 10 / 3)
        self.assertEqual(rows["SRTF"].response, 0)
        self.assertEqual(rows["FCFS"].turnaround, 19 / 3)

    def test_quantum_only_changes_rr(self):
        small = processors(parse(SAMPLE), 1)
        large = processors(parse(SAMPLE), 20)
        self.assertEqual([a.policy for a, b in zip(small, large) if a != b], ["RR"])

    def test_faults_and_hits(self):
        sequence = list(map(int, PAGES.split()))
        rows = memory(sequence, 3)
        self.assertEqual(len(rows), 4)
        self.assertEqual(rows[0], ("FIFO", 9, 3, 25))
        self.assertEqual(rows[-1].faults, 7)
        self.assertTrue(all(r.faults + r.hits == len(sequence) for r in rows))

    def test_distance_and_max_move(self):
        rows = drives(list(map(int, DISK.split())), 53, 200, "up")
        self.assertEqual(len(rows), 6)
        self.assertEqual(rows[-1], ("CSCAN", 382, 199))
        self.assertTrue(all(r.largest_move <= r.distance for r in rows))
