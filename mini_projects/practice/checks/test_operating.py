from unittest import TestCase

from practice.engine import VARIANTS
from practice.topics import operating as oslab


class OSTests(TestCase):
    def test_cpu_boundaries(self):
        for n in range(1, VARIANTS + 1):
            a, b, q = n + 2, n % 8 + 3, n % 4 + 1
            self.assertEqual(oslab.fcfs.item(n).answer, max(0, n + 1 + (n % 6 + 2) - 5))
            self.assertEqual(
                oslab.sjf.item(n).answer,
                a + sum(x for x in (n % 6 + 3, 9, n % 3 + 4) if x < a),
            )
            self.assertEqual(oslab.rr.item(n).answer, a + min(b, ((a - 1) // q) * q))

    def test_recency_stack_and_disk(self):
        for n in range(1, VARIANTS + 1):
            recent = []
            misses = 0
            for page in oslab.references(n):
                if page in recent:
                    recent.remove(page)
                else:
                    misses += 1
                recent = [page, *recent][: n % 3 + 2]
            self.assertEqual(oslab.lru.item(n).answer, misses)
            self.assertEqual(
                oslab.scan.item(n).answer, 199 - (n + 38) + 199 - (5 + n % 7)
            )
