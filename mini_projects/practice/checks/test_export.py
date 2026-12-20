import csv
from io import StringIO

from django.contrib.auth import get_user_model
from django.test import TestCase

from practice.models import Progress, grade


class ExportTests(TestCase):
    path = "/practice/progress.csv"

    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user("student")
        cls.other = get_user_model().objects.create_user("neighbor")

    def rows(self):
        self.client.force_login(self.user)
        result = self.client.get(self.path)
        self.assertEqual(result.status_code, 200)
        self.assertEqual(
            result["Content-Disposition"],
            'attachment; filename="practice-progress.csv"',
        )
        self.assertIn("no-store", result["Cache-Control"])
        return list(csv.DictReader(StringIO(result.content.decode())))

    def test_export_requires_login_and_read_only(self):
        self.assertEqual(self.client.get(self.path).status_code, 302)
        self.client.force_login(self.user)
        self.assertEqual(self.client.post(self.path).status_code, 405)

    def test_includes_attempted_and_saved_items_but_no_other_accounts(self):
        grade(self.user, "slicing-01", "13", 0)
        grade(self.user, "slicing-01", "12", 1)
        Progress.objects.create(owner=self.user, key="slicing-02", saved=True)
        grade(self.other, "slicing-03", "0", 0)
        solved, saved = self.rows()
        self.assertEqual(
            (
                solved["Question"],
                solved["State"],
                solved["Attempts"],
                solved["Correct"],
            ),
            ("slicing-01", "solved", "2", "1"),
        )
        self.assertTrue(solved["Last answer (UTC)"].endswith("+00:00"))
        self.assertEqual(
            (
                saved["Question"],
                saved["Saved"],
                saved["Attempts"],
                saved["Last answer (UTC)"],
            ),
            ("slicing-02", "yes", "0", ""),
        )

    def test_untouched_and_removed_items_are_omitted(self):
        Progress.objects.create(owner=self.user, key="slicing-01", saved=False)
        Progress.objects.create(owner=self.user, key="retired-01", saved=True)
        self.assertEqual(self.rows(), [])
