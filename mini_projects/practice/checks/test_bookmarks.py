from django.contrib.auth import get_user_model
from django.test import TestCase

from practice.models import Progress, grade


class BookmarkTests(TestCase):
    url = "/practice/bookmark/slicing-01/"

    def setUp(self):
        self.me = get_user_model().objects.create_user("local")
        self.client.force_login(self.me)

    def test_repeat_actions(self):
        for _ in range(2):
            self.client.post(self.url, {"saved": "1"})
        self.assertEqual(Progress.objects.get().attempts, 0)
        self.assertContains(
            self.client.get("/practice/browse/?mode=saved"),
            'href="/practice/solve/slicing-01/"',
        )
        self.client.post(self.url, {"saved": "0"})
        self.assertFalse(Progress.objects.get().saved)

    def test_no_changes_to_score_and_no_external_redirect(self):
        grade(self.me, "slicing-01", "12", 0)
        res = self.client.post(
            self.url, {"saved": "1", "result": "1", "next": "https://example.org"}
        )
        self.assertRedirects(res, "/practice/solve/slicing-01/?result=1")
        self.assertEqual(Progress.objects.get().correct, 1)

    def test_private(self):
        self.client.post(self.url, {"saved": "1"})
        self.client.force_login(get_user_model().objects.create_user("stranger"))
        self.assertNotContains(
            self.client.get("/practice/browse/?mode=saved"),
            'href="/practice/solve/slicing-01/"',
        )
        self.client.post(self.url, {"saved": "0"})
        self.assertTrue(Progress.objects.get().saved)

    def test_invalid_requests(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(
            self.client.post(self.url, {"saved": "maybe"}).status_code, 400
        )
        self.assertEqual(
            self.client.post("/practice/bookmark/fake/", {"saved": "1"}).status_code,
            404,
        )
