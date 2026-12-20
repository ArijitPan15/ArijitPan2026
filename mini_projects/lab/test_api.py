from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase

from .catalog import TOOLS, evaluate
from .models import Entry


class EntryApiTests(APITestCase):
    index = "/api/notebook/"
    payload = {"title": "Test", "tool": "skyline", "inputs": {"heights": "2 1 5 6 2 3"}}

    @classmethod
    def setUpTestData(cls):
        cls.student = get_user_model().objects.create_user("first")
        cls.other = get_user_model().objects.create_user("second")
        cls.hidden = Entry.record(cls.other, evaluate("edits"), "hidden")

    def setUp(self):
        self.client.force_login(self.student)

    def post(self, **changes):
        return self.client.post(self.index, {**self.payload, **changes}, format="json")

    def test_capture_read_replay_and_remove(self):
        response = self.post(owner=self.other.pk, summary="fake")
        self.assertEqual(response.status_code, 201)
        self.assertNotIn("owner", response.data)
        self.assertIn("10 square units", response.data["summary"])
        path = f"{self.index}{response.data['id']}/"
        self.assertEqual(self.client.get(path).data, response.data)
        self.assertEqual(
            self.client.patch(path, {"title": "overwrite"}).status_code, 405
        )
        result = self.client.get(path + "replay/")
        self.assertEqual(result.data["metrics"]["Area"], 10)
        self.assertFalse(result.data["summary_changed"])
        self.assertEqual(self.client.delete(path).status_code, 204)
        self.assertEqual(self.client.get(path).status_code, 404)

    def test_filter_and_replay_every_preset(self):
        for key in TOOLS:
            preset = evaluate(key)
            res = self.post(tool=key, inputs=preset.inputs, notes="Initial")
            self.assertEqual(res.status_code, 201, (key, res.data))
            self.assertEqual(res.data["summary"], preset.summary)
        page = self.client.get(self.index)
        self.assertEqual(page.data["count"], 12)
        self.assertEqual(len(page.data["results"]), 10)
        self.assertEqual(
            self.client.get(self.index, {"tool": "tlb", "q": "init"}).data["count"], 1
        )
        self.assertEqual(
            self.client.get(self.index, {"tool": "unknown"}).status_code, 400
        )

    def test_bad_input_and_duplicate_name(self):
        for inputs in (
            {"heights": "-1"},
            {"heights": [1, 2, 3]},
            {"heights": "3", "extra": 1},
            [],
            None,
            {},
        ):
            self.assertEqual(self.post(inputs=inputs).status_code, 400)
        self.assertEqual(self.post(tool="unknown").status_code, 400)
        self.assertEqual(self.post().status_code, 201)
        self.assertEqual(self.post().status_code, 400)
        self.assertEqual(Entry.objects.for_user(self.student).count(), 1)

    def test_preserve_spaces_and_checkboxes(self):
        self.assertEqual(
            self.post(tool="edits", inputs={"source": " a ", "target": "a"}).data[
                "summary"
            ],
            "Minimum edits · 2",
        )
        for value, status in ((False, 201), (True, 400), ("bad", 400)):
            result = self.post(
                tool="fragments",
                title=str(value),
                inputs={
                    "total": 1300,
                    "mtu": 500,
                    "header": 20,
                    "dont_fragment": value,
                },
            )
            self.assertEqual(result.status_code, status)

    def test_other_account_and_csrf(self):
        path = f"{self.index}{self.hidden.pk}/"
        self.assertEqual(self.client.get(path).status_code, 404)
        self.assertEqual(self.client.get(path + "replay/").status_code, 404)
        self.assertEqual(self.client.delete(path).status_code, 404)
        api = APIClient(enforce_csrf_checks=True)
        self.assertEqual(api.get(self.index).status_code, 403)
        api.force_login(self.student)
        self.assertEqual(
            api.post(self.index, self.payload, format="json").status_code, 403
        )
        api.get("/lab/edits/")
        result = api.post(
            self.index,
            self.payload,
            format="json",
            HTTP_X_CSRFTOKEN=api.cookies["csrftoken"].value,
        )
        self.assertEqual(result.status_code, 201)
        self.assertIn("no-store", result["Cache-Control"])

    def test_browsable_api(self):
        self.assertContains(
            self.client.get(self.index, HTTP_ACCEPT="text/html"), "Notebook"
        )
