from django.test import SimpleTestCase


class LabViews(SimpleTestCase):
    def test_no_login_or_db_needed(self):
        for slug, answer in [
            ("subnets", "62 usable addresses"),
            ("routes", "Forward via lab"),
            ("fragments", "2,980 payload bytes"),
        ]:
            self.assertContains(self.client.get(f"/lab/{slug}/"), answer)

    def test_subnet_without_split(self):
        res = self.client.get("/lab/", {"cidr": "192.0.2.1/32"})
        self.assertContains(res, "192.0.2.1/32")
        self.assertNotContains(res, "Child networks")

    def test_invalid_df(self):
        res = self.client.get(
            "/lab/fragments/",
            {"total": 3000, "header": 20, "mtu": 500, "dont_fragment": "on"},
        )
        self.assertContains(res, "DF bit is set")

    def test_injection_is_escaped(self):
        res = self.client.get(
            "/lab/routes/",
            {"destination": "192.0.2.4", "table": "0.0.0.0/0 <script> 1"},
        )
        self.assertContains(res, "&lt;script&gt;")
        self.assertNotContains(res, "<script>")

    def test_bounded_rendering(self):
        res = self.client.get(
            "/lab/fragments/", {"total": 3000, "header": 20, "mtu": 28}
        )
        self.assertContains(res, "Showing the first 200")
        self.assertContains(res, "<tr>", count=201)

    def test_invalid_tools(self):
        self.assertEqual(self.client.get("/lab/unknown/").status_code, 404)
        self.assertEqual(self.client.post("/lab/").status_code, 405)


class OSViews(SimpleTestCase):
    def test_default_results(self):
        for slug, answer in [
            ("cpu", "3.33 ticks"),
            ("pages", "9 faults"),
            ("disk", "331 cylinders"),
        ]:
            self.assertContains(self.client.get(f"/lab/{slug}/"), answer)

    def test_change_capacity(self):
        response = self.client.get(
            "/lab/pages/",
            {"capacity": 4, "policy": "fifo", "sequence": "1,2,3,4,1,2,5,1,2,3,4,5"},
        )
        self.assertContains(response, "10 faults")

    def test_bad_sequence(self):
        response = self.client.get(
            "/lab/pages/", {"capacity": 2, "policy": "fifo", "sequence": "3 x 2"}
        )
        self.assertContains(response, "Separate whole numbers")

    def test_bad_jobs(self):
        res = self.client.get(
            "/lab/cpu/", {"jobs": "A 0 5\nA 1 4", "policy": "rr", "quantum": 2}
        )
        self.assertContains(res, "IDs must be unique")

    def test_invalid_cylinder(self):
        res = self.client.get(
            "/lab/disk/",
            {
                "head": 204,
                "cylinders": 200,
                "requests": "30",
                "direction": "down",
                "policy": "clook",
            },
        )
        self.assertContains(res, "last cylinder")


class ComparisonViews(SimpleTestCase):
    def test_default_comparisons(self):
        for slug, selected, count in [
            ("cpu", "RR", 4),
            ("pages", "FIFO", 4),
            ("disk", "SCAN", 6),
        ]:
            response = self.client.get(f"/lab/{slug}/")
            self.assertContains(response, f"{selected} · selected", count=1)
            self.assertEqual(len(response.context["tables"][0].rows), count)

    def test_custom_input_is_shared_across_all_rows(self):
        response = self.client.get(
            "/lab/pages/", {"sequence": "9,9,9", "capacity": 1, "policy": "lru"}
        )
        self.assertContains(response, "LRU · selected", count=1)
        self.assertContains(response, "66.7%", count=4)
