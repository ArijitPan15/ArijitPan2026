from django.contrib.auth import get_user_model
from django.test import Client, TestCase

from .catalog import evaluate
from .models import Entry


class NotebookTests(TestCase):
    index = "/lab/notebook/"
    save = index + "save/edits/"

    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("student")
        cls.other = get_user_model().objects.create_user("another")
        cls.entry = Entry.record(cls.other, evaluate("tlb"), "Another account")
        cls.data = {
            "title": "Strings",
            "source": "cat",
            "target": "cats",
            "notes": "One insertion",
        }

    def setUp(self):
        self.client.force_login(self.me)

    def test_recalculate_from_inputs_and_protect_owner(self):
        res = self.client.post(
            self.save, {**self.data, "owner": self.other.pk, "summary": "fake"}
        )
        row = Entry.objects.get(owner=self.me)
        self.assertRedirects(res, f"{self.index}{row.pk}/")
        self.assertEqual(row.summary, "Minimum edits · 1")
        self.assertEqual(row.inputs, {"source": "cat", "target": "cats"})
        replay = self.client.get(res.url)
        self.assertContains(replay, "One insertion")
        self.assertIn("no-store", replay["Cache-Control"])
        self.assertNotContains(self.client.get(self.index), "Another account")

    def test_reject_duplicate_title_and_bad_inputs(self):
        self.client.post(self.save, self.data)
        self.assertContains(
            self.client.post(self.save, self.data), "Choose another title"
        )
        response = self.client.post(
            self.index + "save/skyline/", {"heights": "a", "title": "bad"}
        )
        self.assertContains(response, "Use whole numbers")
        self.assertEqual(Entry.objects.for_user(self.me).count(), 1)

    def test_owner_access_and_removal(self):
        url = f"{self.index}{self.entry.pk}/"
        self.assertEqual(self.client.get(url).status_code, 404)
        self.assertEqual(self.client.post(url + "delete/").status_code, 404)
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(url + "delete/").status_code, 405)
        self.assertRedirects(self.client.post(url + "delete/"), self.index)
        self.assertFalse(Entry.objects.exists())

    def test_needs_login_and_csrf(self):
        client = Client(enforce_csrf_checks=True)
        self.assertEqual(client.get(self.index).status_code, 302)
        client.force_login(self.me)
        self.assertEqual(client.post(self.save, self.data).status_code, 403)
        self.assertEqual(client.get(self.save).status_code, 405)

    def test_script_text_escaped(self):
        self.client.post(self.save, {**self.data, "notes": "<script>bad()</script>"})
        self.assertContains(self.client.get(self.index), "&lt;script&gt;bad()")

    def test_filters_search_notes_and_preserve_pagination(self):
        for i in range(11):
            Entry.record(self.me, evaluate("edits"), f"Trial {i}", "word length")
        Entry.record(self.me, evaluate("cpu"), "Word length")
        response = self.client.get(self.index, {"tool": "edits", "q": "WORD"})
        self.assertContains(response, "11 saved runs")
        self.assertContains(response, "tool=edits&amp;q=WORD&amp;page=2")
        self.assertEqual(len(response.context["page"]), 10)
        self.assertContains(
            self.client.get(self.index, {"tool": "tlb", "q": "Another"}),
            "No matching runs",
        )
        self.assertContains(
            self.client.get(self.index, {"tool": "bogus"}), "Select a valid choice"
        )
