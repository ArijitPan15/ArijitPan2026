from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import Card


class CardTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("rae")
        cls.data = {
            "topic": "DSA",
            "question": "Queue order?",
            "answer": "First in, first out.",
        }
        cls.card = Card.objects.create(owner=cls.me, **cls.data)

    def setUp(self):
        self.client.force_login(self.me)
        self.url = f"/recall/{self.card.pk}/review/"

    def test_new_card_is_due(self):
        res = self.client.post("/recall/", self.data, follow=True)
        self.assertEqual(res.context["due_count"], 2)

    def test_first_correct(self):
        res = self.client.post(self.url, {"grade": "known"}, follow=True)
        self.assertContains(res, "No cards due")
        self.card.refresh_from_db()
        self.assertEqual(self.card.due, timezone.localdate() + timedelta(days=3))

    def test_intervals_cap_and_reset(self):
        today = timezone.localdate()
        for grade, days in [
            ("known", 3),
            ("known", 7),
            ("known", 14),
            ("known", 30),
            ("known", 60),
            ("known", 60),
            ("again", 1),
        ]:
            self.assertEqual(self.card.grade(grade, today), 1)
            self.card.refresh_from_db()
            today += timedelta(days=days)
            self.assertEqual(self.card.due, today)
        self.assertEqual(self.card.level, 0)

    def test_stale_and_early_reviews(self):
        self.client.post(self.url, {"grade": "again"})
        self.assertFalse(self.card.grade("known", timezone.localdate()))
        self.client.post(self.url, {"grade": "known"})
        self.card.refresh_from_db()
        self.assertEqual(self.card.reviews, 1)

    def test_reject_invalid_grades_and_get(self):
        self.assertEqual(self.client.get(self.url).status_code, 405)
        self.assertEqual(self.client.post(self.url, {"grade": "??"}).status_code, 400)

    def test_private(self):
        self.client.force_login(get_user_model().objects.create_user("lee"))
        self.assertNotContains(self.client.get("/recall/"), self.card.question)
        self.assertEqual(
            self.client.post(self.url, {"grade": "known"}).status_code, 404
        )
        self.assertEqual(
            self.client.post(f"/recall/{self.card.pk}/remove/").status_code, 404
        )

    def test_remove(self):
        self.assertRedirects(
            self.client.post(f"/recall/{self.card.pk}/remove/"), "/recall/"
        )
        self.assertFalse(Card.objects.exists())
