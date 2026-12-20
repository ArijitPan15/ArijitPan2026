from django.test import SimpleTestCase


class WorkshopTests(SimpleTestCase):
    def test_preset_results(self):
        for slug, result in (
            ("vlsm", "4 LANs · 16 unassigned"),
            ("bucket", "2,050 bytes admitted"),
            ("tlb", "2 TLB hits"),
            ("waits", "3 deadlocked processes"),
            ("edits", "Minimum edits · 3"),
            ("skyline", "10 square units"),
        ):
            with self.subTest(slug=slug):
                self.assertContains(self.client.get(f"/lab/{slug}/"), result)

    def test_limits_and_bad_requests(self):
        for slug, data, error in (
            ("vlsm", {"parent": "192.0.2.0/24", "requests": "A 255"}, "Need 512"),
            (
                "bucket",
                {"capacity": 2, "rate": 1, "packets": "1 1\n0 2"},
                "non-decreasing",
            ),
            (
                "tlb",
                {"table": "1", "addresses": "2", "page_size": 3, "capacity": 0},
                "power of two",
            ),
            ("waits", {"edges": "A B\nA C"}, "distinct row"),
            ("skyline", {"heights": "a b"}, "whole numbers"),
        ):
            with self.subTest(slug=slug):
                self.assertContains(self.client.get(f"/lab/{slug}/", data), error)

    def test_empty_strings_work_and_results_are_escaped(self):
        self.assertContains(
            self.client.get("/lab/edits/", {"source": "", "target": " a "}),
            "Minimum edits · 3",
        )
        self.assertNotContains(
            self.client.get("/lab/edits/", {"source": "", "target": "<script>"}),
            "<script>",
        )
        self.assertNotContains(
            self.client.get(
                "/lab/vlsm/", {"parent": "192.0.2.0/24", "requests": "<img> 8"}
            ),
            "<img>",
        )
