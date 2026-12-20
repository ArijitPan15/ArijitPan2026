import itertools
import unittest

from .waits import SAMPLE, analyse


class WaitTests(unittest.TestCase):
    def test_distinguish_dependants_and_independent_waits(self):
        report = analyse(SAMPLE)
        self.assertEqual(report.cycles, (("P1", "P2", "P3"),))
        self.assertEqual(
            [r[2] for r in report.rows],
            ["Deadlock"] * 3 + ["Blocked by cycle", "Waiting", "Runnable"],
        )

    def test_disjoint_cycles_and_input_order(self):
        rows = ["A E", "E D", "D E", "C C", "B A", "Z -"]
        result = analyse("\n".join(rows))
        self.assertEqual(result, analyse("\n".join(reversed(rows))))
        self.assertEqual(result.cycles, (("C",), ("D", "E")))
        self.assertEqual(result.rows[1][-1], "Cycle at D")

    def test_exhaustive_three_process_graphs(self):
        for owners in itertools.product("ABC-", repeat=3):
            links = dict(zip("ABC", owners))
            report = analyse("\n".join(f"{key} {val}" for key, val in links.items()))
            for key, owner, state, _ in report.rows:
                node = key
                path = []
                while node != "-" and node not in path:
                    path.append(node)
                    node = links[node]
                if node == "-":
                    expected = "Runnable" if owner == "—" else "Waiting"
                else:
                    expected = "Deadlock" if node == key else "Blocked by cycle"
                self.assertEqual(state, expected, links)

    def test_bad_input(self):
        for edges in (
            "",
            "- A",
            "A",
            "A <b>",
            "A B\nA B",
            "\n".join(f"P{i} P{i + 1}" for i in range(128)),
        ):
            with self.assertRaises(ValueError):
                analyse(edges)
