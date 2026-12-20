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
