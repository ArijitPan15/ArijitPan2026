from django.contrib.auth import get_user_model
from django.test import TestCase

from practice.models import Progress, grade
from practice.study import Workbook


class WorkbookTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user("lia")
        other = get_user_model().objects.create_user("not_lia")
        grade(other, "slicing-02", "0", 0)
        grade(cls.user, "slicing-01", "1", 0)
        grade(cls.user, "sharing-01", "0", 0)
        grade(cls.user, "sharing-01", "6", 1)
        Progress.objects.create(owner=cls.user, key="sharing-03", saved=True)

    def test_summary_and_privacy(self):
        with self.assertNumQueries(1):
            book = Workbook(self.user)
            total = book.summary()
            self.assertEqual(len(list(book.cards())), 8)
        self.assertEqual(
            (total.new, total.retry, total.solved, total.saved), (998, 1, 1, 1)
        )
        self.assertEqual((total.attempts, total.correct, total.accuracy), (3, 1, 33))
        self.assertEqual(book.summary("python").new, 123)
        self.assertIsNone(book.summary("sql").accuracy)

    def test_recommendation_changes_after_a_correction(self):
        self.assertEqual(Workbook(self.user).recommend().key, "slicing-01")
        grade(self.user, "slicing-01", "12", 1)
        self.assertEqual(Workbook(self.user).recommend("python").key, "groups-01")

    def test_saved_is_independent_of_attempts(self):
        book = Workbook(self.user)
        self.assertEqual([q.key for q in book.select(mode="saved")], ["sharing-03"])
        self.assertIn("sharing-03", {q.key for q in book.select(mode="new")})

    def test_invalid_selection(self):
        with self.assertRaises(ValueError):
            list(Workbook(self.user).select(mode="unknown"))
