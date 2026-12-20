from unittest import TestCase

from .routes import SAMPLE, matching


class RouteTests(TestCase):
    def test_specificity_before_metric(self):
        self.assertEqual(
            [row.link for row in matching("192.0.2.73", SAMPLE)],
            ["lab", "backup", "campus", "gateway"],
        )

    def test_host_route_beats_subnet(self):
        table = SAMPLE + "\n192.0.2.73/32 direct 100"
        self.assertEqual(matching("192.0.2.73", table)[0].link, "direct")
        self.assertEqual(matching("192.0.2.74", table)[0].link, "lab")

    def test_stable_tie(self):
        hits = matching("203.0.113.1", "0.0.0.0/0 z 1\n0.0.0.0/0 a 1")
        self.assertEqual([r.link for r in hits], ["z", "a"])

    def test_default_and_miss(self):
        self.assertEqual(matching("203.0.113.1", SAMPLE)[0].link, "gateway")
        self.assertEqual(matching("203.0.113.1", "192.0.2.0/24 campus 4"), [])

    def test_invalid_routes(self):
        for line in [
            "",
            "192.0.2.1/24 net 1",
            "::/0 v6 1",
            "0.0.0.0/0 default -2",
            "bad",
            "0.0.0.0/0 a 0\n" * 101,
        ]:
            with self.assertRaises(ValueError):
                matching("192.0.2.1", line)
