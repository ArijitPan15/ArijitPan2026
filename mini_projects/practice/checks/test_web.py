from django.contrib.auth import get_user_model
from django.test import Client, TestCase

from practice.catalog import resolve
from practice.models import Progress


class WebTests(TestCase):
    url = "/practice/solve/slicing-01/"

    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("iris")
        cls.other = get_user_model().objects.create_user("mona")

    def setUp(self):
        self.client.force_login(self.me)

    def test_home_and_hidden_solution(self):
        self.assertContains(self.client.get("/practice/"), "Choose a subject")
        res = self.client.get(self.url + "?result=1")
        self.assertNotContains(res, resolve("slicing-01").question.explanation)
        self.assertContains(res, "Check answer")

    def test_feedback_redirect_and_retry(self):
        res = self.client.post(self.url, {"answer": "10", "version": 0}, follow=True)
        self.assertContains(res, "Your answer was 10")
        self.assertContains(res, "Their sum is 12.")
        self.assertContains(self.client.get("/practice/"), "Review a mistake")
        res = self.client.post(self.url, {"answer": "12", "version": 1}, follow=True)
        self.assertContains(res, "Correct")
        self.assertContains(self.client.get("/practice/"), "50%")

    def test_stale_tab(self):
        for _ in range(2):
            res = self.client.post(
                self.url, {"answer": "12", "version": 0}, follow=True
            )
        self.assertContains(res, "out of date")
        self.assertEqual(Progress.objects.get().attempts, 1)

    def test_private_answers(self):
        self.client.post(self.url, {"answer": "319", "version": 0})
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get(self.url + "?result=1"), "319")
        self.assertEqual(self.client.get("/practice/").context["stats"].attempts, 0)

    def test_invalid_submission(self):
        res = self.client.post(self.url, {"answer": "1+2", "version": 0})
        self.assertContains(res, "whole number")
        self.assertFalse(Progress.objects.exists())
        self.assertEqual(
            self.client.get("/practice/solve/no-such-id/").status_code, 404
        )

    def test_session_and_csrf(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.get(self.url).status_code, 302)
        client.force_login(self.me)
        self.assertEqual(
            client.post(self.url, {"answer": "12", "version": 0}).status_code, 403
        )
