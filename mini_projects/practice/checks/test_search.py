from django.contrib.auth import get_user_model
from django.test import TestCase

from practice.models import grade


class QuestionBankTests(TestCase):
    url = "/practice/browse/"

    def setUp(self):
        self.user = get_user_model().objects.create_user("demo")
        self.client.force_login(self.user)

    def test_pagination(self):
        res = self.client.get(self.url, {"track": "python", "mode": "new", "page": 2})
        self.assertContains(res, "Page 2 of 9")
        self.assertContains(res, "track=python&amp;mode=new&amp;page=3")
        self.assertEqual(len(res.context["page"]), 15)

    def test_search_key_and_name(self):
        self.assertContains(
            self.client.get(self.url, {"q": "SLICING-01"}), "1 match</span>"
        )
        self.assertContains(
            self.client.get(self.url, {"q": "Binary search"}), "25 matches"
        )

    def test_retry_filter_is_private(self):
        grade(self.user, "slicing-01", "4", 0)
        other = get_user_model().objects.create_user("another")
        grade(other, "slicing-02", "8", 0)
        res = self.client.get(self.url, {"mode": "retry"})
        self.assertContains(res, 'href="/practice/solve/slicing-01/"')
        self.assertNotContains(res, 'href="/practice/solve/slicing-02/"')

    def test_invalid_and_empty(self):
        self.assertContains(
            self.client.get(self.url, {"mode": "bad"}), "Select a valid choice"
        )
        self.assertContains(
            self.client.get(self.url, {"mode": "solved"}), "No matching questions"
        )
