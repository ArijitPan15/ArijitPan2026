from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.core.exceptions import ValidationError
from django.test import TestCase

from .catalog import TOOLS, evaluate
from .models import Entry


class NotebookStorageTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("record")
        cls.other = get_user_model().objects.create_user("reader")

    def test_capture_and_replay_every_preset(self):
        for tool in TOOLS:
            run = evaluate(tool)
            entry = Entry.record(self.me, run, "Default")
            entry.refresh_from_db()
            self.assertEqual(entry.summary, run.summary)
            self.assertEqual(entry.replay().tables, run.tables)
            self.assertEqual(entry.tool_label, run.form.name)

    def test_unique_per_tool_and_account(self):
        run = evaluate("tlb")
        first = Entry.record(self.me, run, "  Case A ", " original ")
        with self.assertRaises(ValidationError):
            Entry.record(self.me, run, "Case A", "overwrite")
        Entry.record(self.other, run, "Case A")
        Entry.record(self.me, evaluate("cpu"), "Case A")
        self.assertEqual(Entry.objects.for_user(self.me).count(), 2)
        first.refresh_from_db()
        self.assertEqual(first.notes, "original")

    def test_owners_and_cleanup(self):
        run = evaluate("edits")
        Entry.record(self.me, run, "mine")
        Entry.record(self.other, run, "other")
        self.assertFalse(Entry.objects.for_user(AnonymousUser()).exists())
        self.assertFalse(
            Entry.objects.for_user(self.other).filter(title="mine").exists()
        )
        self.other.delete()
        self.assertEqual(Entry.objects.get().title, "mine")

    def test_bad_entries_rejected(self):
        for data in (
            (self.me, evaluate("cpu", {}), "broken"),
            (AnonymousUser(), evaluate("pages"), "no"),
            (self.me, evaluate("pages"), "  "),
            (self.me, evaluate("cpu"), "a" * 81),
        ):
            with self.assertRaises(ValidationError):
                Entry.record(*data)
        self.assertFalse(Entry.objects.exists())
