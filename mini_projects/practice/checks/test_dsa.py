from functools import lru_cache
from itertools import combinations
from unittest import TestCase

from practice.engine import VARIANTS
from practice.topics import dsa


@lru_cache(maxsize=8000)
def cheapest(files):
    if len(files) == 1:
        return 0
    candidates = []
    for i, j in combinations(range(len(files)), 2):
        total = files[i] + files[j]
        rest = [x for k, x in enumerate(files) if k not in (i, j)]
        candidates.append(total + cheapest(tuple(sorted([*rest, total]))))
    return min(candidates)


class DsaTests(TestCase):
    def test_all_pairs_and_insertions(self):
        for n in range(1, VARIANTS + 1):
            arr = dsa.data(n)
            self.assertEqual(
                dsa.lower_bound.item(n).answer, sorted(arr + [n + 3]).index(n + 3)
            )
            # Adjacent bubble sort swaps once per inversion.
            swaps = 0
            for end in range(len(arr) - 1, 0, -1):
                for j in range(end):
                    if arr[j] > arr[j + 1]:
                        arr[j], arr[j + 1] = arr[j + 1], arr[j]
                        swaps += 1
            self.assertEqual(dsa.inversions.item(n).answer, swaps)

    def test_exhaustive_subsets_and_merges(self):
        for n in range(1, VARIANTS + 1):
            arr = dsa.data(n)
            allowed = [
                sum(x for i, x in enumerate(arr) if mask & (1 << i))
                for mask in range(1 << len(arr))
                if not mask & (mask << 1)
            ]
            self.assertEqual(dsa.independent.item(n).answer, max(allowed))
            self.assertEqual(dsa.merge.item(n).answer, cheapest(tuple(sorted(arr))))
            k = 2 + n % 3
            self.assertEqual(
                dsa.windows.item(n).answer,
                max(sum(arr[j : j + k]) for j in range(len(arr) - k + 1)),
            )
