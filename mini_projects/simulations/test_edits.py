import itertools
import unittest
from functools import lru_cache

from .edits import solve


@lru_cache(None)
def distance(a, b):
    if not a or not b:
        return len(a) + len(b)
    if a[0] == b[0]:
        return distance(a[1:], b[1:])
    return 1 + min(distance(a[1:], b[1:]), distance(a, b[1:]), distance(a[1:], b))


class EditTests(unittest.TestCase):
    def test_known_example(self):
        answer = solve("kitten", "sitting")
        self.assertEqual(answer.cost, 3)
        self.assertEqual(
            [s.result for s in answer.changes], ["sitten", "sittin", "sitting"]
        )

    def test_short_binary_strings_against_recursive_reference(self):
        strings = [
            "".join(p) for n in range(5) for p in itertools.product("ab", repeat=n)
        ]
        for a, b in itertools.product(strings, repeat=2):
            solution = solve(a, b)
            self.assertEqual(solution.cost, distance(a, b))
            self.assertEqual(solution.cost, len(solution.changes))
            self.assertEqual(solution.path[0], (0, 0))
            self.assertEqual(solution.path[-1], (len(a), len(b)))
            current = a
            for op, k, old, new, result in solution.changes:
                self.assertEqual(current[k : k + len(old)], old)
                current = current[:k] + new + current[k + len(old) :]
                self.assertEqual(current, result)
            self.assertEqual(current, b)

    def test_spaces_and_unicode(self):
        self.assertEqual(solve("a b", "ab").changes[0].old, " ")
        self.assertEqual(solve("কল", "বল").cost, 1)
        self.assertEqual(solve("🔵", "🔵").cost, 0)

    def test_limits(self):
        for word in ("\n", "a" * 65, "\0"):
            with self.assertRaises(ValueError):
                solve(word, "a")
