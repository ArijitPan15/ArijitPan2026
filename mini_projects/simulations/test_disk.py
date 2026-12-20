from unittest import TestCase

from .disk import POLICIES, SAMPLE, schedule


class DiskTests(TestCase):
    data = list(map(int, SAMPLE.split()))

    def test_totals(self):
        for policy, expected in [
            ("fcfs", 640),
            ("sstf", 236),
            ("scan", 331),
            ("look", 299),
            ("cscan", 382),
            ("clook", 322),
        ]:
            trace = schedule(self.data, 53, policy)
            self.assertEqual(sum(m.distance for m in trace), expected, policy)

    def test_no_unnecessary_sweep(self):
        self.assertEqual(len(schedule([7, 8], 4, "scan", 10)), 2)

    def test_downward_scan(self):
        trace = schedule([37, 53, 65, 8], 53, "scan", 100, "down")
        self.assertEqual([s.end for s in trace], [53, 37, 8, 0, 65])

    def test_direction_symmetry_and_duplicates(self):
        requests = [40, 0, 44, 199, 40, 31, 130]
        for policy in POLICIES:
            actual = schedule(requests, 40, policy)
            mirrored = schedule([199 - n for n in requests], 159, policy, 200, "down")
            self.assertEqual(
                [m.distance for m in actual], [m.distance for m in mirrored]
            )
            self.assertCountEqual(
                (m.end for m in actual if m.reason == "Service"), requests
            )

    def test_limits(self):
        for requests in ([], [-1], [200]):
            with self.assertRaises(ValueError):
                schedule(requests, 20, "look")

    def test_sstf_tie_preserves_order(self):
        self.assertEqual(schedule([15, 5], 10, "sstf")[0].end, 15)
