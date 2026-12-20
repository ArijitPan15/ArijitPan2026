from random import Random
from unittest import TestCase

from .cpu import POLICIES, SAMPLE, Job, parse, schedule


class SchedulerTests(TestCase):
    def test_fcfs(self):
        trace, stats = schedule(parse(SAMPLE), "fcfs")
        self.assertEqual(trace, [("A", 0, 5), ("B", 5, 8), ("C", 8, 9)])
        self.assertEqual(stats[-1], ("C", 9, 7, 6, 6))

    def test_nonpreemptive(self):
        trace, _ = schedule(parse(SAMPLE), "sjf")
        self.assertEqual(trace, [("A", 0, 5), ("C", 5, 6), ("B", 6, 9)])

    def test_srtf(self):
        trace, rows = schedule(parse(SAMPLE), "srtf")
        self.assertEqual([t.name for t in trace], list("ABCBA"))
        self.assertEqual(rows[0].waiting, 4)
        self.assertTrue(all(r.response == 0 for r in rows))

    def test_rr_arrival_at_boundary(self):
        trace, stats = schedule(parse(SAMPLE), "rr", 2)
        self.assertEqual([t.name for t in trace], list("ABCABA"))
        self.assertEqual(stats[2], ("C", 5, 3, 2, 2))

    def test_idle_and_out_of_order(self):
        trace, _ = schedule(parse("Y 10 1\nX 4 2"), "fcfs")
        self.assertEqual(
            trace, [("Idle", 0, 4), ("X", 4, 6), ("Idle", 6, 10), ("Y", 10, 11)]
        )

    def test_invalid(self):
        for spec in [
            "",
            "A 0 3\nA 1 1",
            "X 1 0",
            "Idle 0 1",
            "A -2 4",
            "A 0 5001",
            "A 1",
        ]:
            with self.assertRaises(ValueError):
                schedule(parse(spec))
        with self.assertRaises(ValueError):
            schedule(parse(SAMPLE), "rr", 0)

    def test_conservation_and_timing(self):
        rng = Random(15)
        for _ in range(80):
            jobs = [
                Job(str(i), rng.randrange(20), rng.randint(1, 15))
                for i in range(rng.randint(1, 9))
            ]
            for policy in POLICIES:
                trace, stats = schedule(jobs, policy, rng.randint(1, 8))
                self.assertTrue(all(a.end == b.start for a, b in zip(trace, trace[1:])))
                for job, row in zip(jobs, stats):
                    parts = [s for s in trace if s.name == job.name]
                    self.assertEqual(sum(s.end - s.start for s in parts), job.burst)
                    self.assertGreaterEqual(parts[0].start, job.arrival)
                    self.assertEqual(row.finish, parts[-1].end)
                    self.assertGreaterEqual(row.waiting, row.response)
