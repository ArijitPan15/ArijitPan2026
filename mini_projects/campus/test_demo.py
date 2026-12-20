from io import StringIO
from unittest.mock import patch

from django.contrib.auth import get_user_model
from django.core.management import call_command
from django.core.management.base import CommandError
from django.test import TestCase

from applications.models import Application
from recall.models import Card
from rooms.models import Reservation
from spending.models import Expense


class DemoTests(TestCase):
    def setUp(self):
        self.person = get_user_model().objects.create_user("demo")

    def load(self, name="demo"):
        call_command("load_demo", name, stdout=StringIO())

    def test_dashboard_integration(self):
        self.load()
        self.client.force_login(self.person)
        response = self.client.get("/")
        for value in ("₹158.25 this month", "8 cards due", "1 follow-up due"):
            self.assertContains(response, value)
        self.assertFalse(Reservation.objects.exists())

    def test_missing_account(self):
        with self.assertRaises(CommandError):
            self.load("nobody")
        self.assertEqual(get_user_model().objects.count(), 1)

    def test_run_twice_preserves_originals(self):
        self.load()
        with self.assertRaises(CommandError):
            self.load()
        self.assertEqual(Card.objects.count(), 8)
        self.assertEqual(Expense.objects.count(), 4)
        self.assertEqual(Application.objects.count(), 3)

    def test_existing_record_is_preserved(self):
        Card.objects.create(
            owner=self.person, topic="OS", question="Keep?", answer="Yes"
        )
        with self.assertRaises(CommandError):
            self.load()
        self.assertEqual(Card.objects.get().answer, "Yes")
        self.assertFalse(Application.objects.exists())

    def test_rollback(self):
        with patch.object(Card.objects, "bulk_create", side_effect=RuntimeError):
            with self.assertRaises(RuntimeError):
                self.load()
        self.assertFalse(Application.objects.exists())
        self.assertFalse(Expense.objects.exists())
