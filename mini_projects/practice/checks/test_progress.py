from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.db import IntegrityError, transaction
from django.test import TestCase

from practice.models import Progress, grade


class ProgressTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("sam")
        cls.other = get_user_model().objects.create_user("kai")
        cls.key = "slicing-01"

    def test_retry_correct_and_repeat(self):
        self.assertTrue(grade(self.me, self.key, "0", 0))
        result = Progress.objects.get()
        self.assertEqual(result.status, "retry")
        self.assertTrue(grade(self.me, self.key, "12", 1))
        result.refresh_from_db()
        self.assertEqual(
            (result.correct, result.attempts, result.status), (1, 2, "solved")
        )
        self.assertFalse(grade(self.me, self.key, "0", 1))
        result.refresh_from_db()
        self.assertEqual(result.last_answer, 12)
        self.assertEqual(result.attempts, 2)

    def test_isolation(self):
        grade(self.me, self.key, "12", 0)
        grade(self.other, self.key, "10", 0)
        self.assertEqual(Progress.objects.get(owner=self.me).status, "solved")
        self.assertEqual(Progress.objects.get(owner=self.other).status, "retry")

    def test_no_rows_for_invalid_input(self):
        for owner, answer, version in [
            (AnonymousUser(), "12", 0),
            (self.me, "bad", 0),
            (self.me, "12", -1),
        ]:
            with self.assertRaises(ValueError):
                grade(owner, self.key, answer, version)
        with self.assertRaises(KeyError):
            grade(self.me, "fiction-99", "12", 0)
        self.assertFalse(grade(self.me, self.key, "12", 1))
        self.assertFalse(Progress.objects.exists())

    def test_constraints(self):
        Progress.objects.create(owner=self.me, key=self.key)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Progress.objects.create(owner=self.me, key=self.key)
        with self.assertRaises(IntegrityError), transaction.atomic():
            Progress.objects.filter(owner=self.me).update(correct=1)
