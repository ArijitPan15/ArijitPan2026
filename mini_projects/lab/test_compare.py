from django.contrib.auth import get_user_model
from django.test import TestCase
from django.urls import reverse

from .catalog import evaluate
from .models import Entry


class CompareTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user("reader")
        other = get_user_model().objects.create_user("guest")
        preset = evaluate("pages")
        cls.a = Entry.record(cls.user, preset, "Three frames")
        cls.b = Entry.record(
            cls.user,
            evaluate("pages", {**preset.inputs, "capacity": "4"}),
            "Four frames",
        )
        cls.private = Entry.record(other, preset, "Someone else")
        cls.unrelated = Entry.record(cls.user, evaluate("tlb"), "Another tool")

    def setUp(self):
        self.client.force_login(self.user)

    def compare(self, a, b):
        return self.client.get(reverse("lab:compare", args=[a.pk]), {"other": b})

    def test_belady_anomaly_and_swapped_sign(self):
        result = self.compare(self.a, self.b.pk)
        self.assertEqual(result.context["changed"], [("Frames", "3", "4")])
        self.assertIn(("Page faults", "9", "10", "+1"), result.context["metrics"])
        self.assertIn(
            ("Page faults", "10", "9", "-1"),
            self.compare(self.b, self.a.pk).context["metrics"],
        )

    def test_excludes_wrong_owner_tool_and_duplicate(self):
        response = self.compare(self.a, "")
        self.assertContains(response, "Four frames")
        self.assertNotContains(response, "Someone else")
        self.assertNotContains(response, "Another tool")
        for value in (self.unrelated.pk, self.a.pk, self.private.pk, "bad", "9" * 100):
            self.assertEqual(self.compare(self.a, value).status_code, 404)
        self.assertEqual(self.compare(self.private, self.a.pk).status_code, 404)

    def test_no_partner(self):
        self.assertContains(self.compare(self.unrelated, ""), "Save a second run")

    def test_identical_inputs(self):
        copy = Entry.record(self.user, evaluate("pages"), "Copy")
        self.assertContains(self.compare(self.a, copy.pk), "identical inputs")
