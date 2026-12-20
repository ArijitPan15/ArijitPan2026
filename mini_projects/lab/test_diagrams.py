from django.test import SimpleTestCase

from .catalog import evaluate
from .diagrams import matrix, skyline


class DiagramTests(SimpleTestCase):
    def test_path_and_current_costs(self):
        data = matrix(evaluate("edits").form)
        self.assertEqual(data["end"], 7)
        self.assertEqual(data["moves"][-1], "Insert 'g' · cost so far 3")
        self.assertEqual(data["rows"][-1][1][-1], (3, 7))

    def test_boundary_empty_inputs(self):
        reply = self.client.get("/lab/edits/", {"source": "", "target": ""})
        self.assertContains(reply, 'data-step="0"')
        self.assertContains(reply, 'max="0"')
        self.assertNotContains(
            self.client.get("/lab/edits/", {"source": "x" * 65}), "edit-walk"
        )

    def test_geometry_and_bounds(self):
        data = skyline(evaluate("skyline").form)
        self.assertEqual((data["left"], data["span"], data["height"]), (100, 100, 150))
        self.assertContains(
            self.client.get("/lab/skyline/", {"heights": "0,0"}), "area of 0"
        )
        self.assertNotContains(
            self.client.get("/lab/skyline/", {"heights": "3 " * 61}), "<svg"
        )
