from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase

from practice.models import Progress, grade


class PracticeApiTests(APITestCase):
    index = "/api/practice/"
    url = index + "slicing-01/"
    data = {"answer": 12, "version": 0}

    @classmethod
    def setUpTestData(cls):
        cls.first = get_user_model().objects.create_user("one")
        cls.second = get_user_model().objects.create_user("two")

    def setUp(self):
        self.client.force_login(self.first)

    def test_read_before_submission(self):
        result = self.client.get(self.index)
        self.assertEqual(result.data["progress"]["new"], 1000)
        self.assertIsNone(result.data["progress"]["accuracy"])
        self.assertTrue(result.data["next_question"].endswith(self.url))
        self.assertIn("no-store", result["Cache-Control"])
        item = self.client.get(self.url)
        self.assertEqual(item.data["version"], 0)
        self.assertNotIn("answer", item.data)
        self.assertNotIn("explanation", item.data)
        self.assertFalse(Progress.objects.exists())

    def test_subject_progress_counts_only_the_current_user(self):
        grade(self.second, "slicing-01", "12", 0)
        result = self.client.get(self.index, {"track": "python"})
        self.assertEqual(result.data["progress"]["new"], 125)
        self.assertEqual(self.client.get(self.url).data["version"], 0)
        self.assertEqual(
            self.client.get(self.index, {"track": "typo"}).status_code, 400
        )

    def test_retry_and_web_api_interoperability(self):
        self.client.post("/practice/solve/slicing-01/", {"version": 0, "answer": "8"})
        self.assertEqual(
            self.client.post(self.url, self.data, format="json").status_code, 409
        )
        current = self.client.get(self.url).data
        result = self.client.post(
            self.url, {"version": current["version"], "answer": "12"}, format="json"
        )
        self.assertTrue(result.data["correct"])
        self.assertIn("1, 4, 7", result.data["explanation"])
        self.assertEqual(result.data["version"], 2)
        self.assertEqual(self.client.get(self.index).data["progress"]["accuracy"], 50)
        self.assertContains(self.client.get("/practice/"), "1 / 1000")

    def test_invalid_submission_and_missing_question(self):
        for answer in ([], None, True, "12.5", "1234567890123", "4+8"):
            with self.subTest(answer=answer):
                self.assertEqual(
                    self.client.post(
                        self.url, {"answer": answer, "version": 0}, format="json"
                    ).status_code,
                    400,
                )
        self.assertEqual(self.client.get(self.index + "bogus/").status_code, 404)
        self.assertEqual(self.client.post(self.url, {"answer": "12"}).status_code, 400)
        self.assertFalse(Progress.objects.exists())

    def test_browser_form(self):
        response = self.client.get(self.url, HTTP_ACCEPT="text/html")
        self.assertContains(response, 'name="version"')
        self.assertContains(response, 'name="answer"')

    def test_session_and_csrf_required(self):
        client = APIClient(enforce_csrf_checks=True)
        self.assertEqual(client.get(self.index).status_code, 403)
        self.assertEqual(client.post(self.url, self.data).status_code, 403)
        client.force_login(self.first)
        self.assertEqual(client.post(self.url, self.data).status_code, 403)
        client.get("/practice/")
        response = client.post(
            self.url,
            self.data,
            format="json",
            HTTP_X_CSRFTOKEN=client.cookies["csrftoken"].value,
        )
        self.assertEqual(response.status_code, 200)
        self.assertTrue(response.data["correct"])
