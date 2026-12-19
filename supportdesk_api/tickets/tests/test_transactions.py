from unittest.mock import patch
from django.db import IntegrityError
from tickets.models import Ticket, Comment
from tickets.services.comments import add_comment
from tickets.services.tickets import create_ticket, update_ticket, transition_ticket
from .base import SupportTestCase

class TransactionTests(SupportTestCase):
    def test_create_rollback(self):
        with patch("tickets.services.tickets.record_event", side_effect=IntegrityError("test")):
            with self.assertRaises(IntegrityError):
                create_ticket(self.reporter, {"title": "Must roll back", "description": "test"})
        self.assertFalse(Ticket.objects.filter(title="Must roll back").exists())

    def test_edit_rollback(self):
        with patch("tickets.services.tickets.record_event", side_effect=IntegrityError("test")):
            with self.assertRaises(IntegrityError):
                update_ticket(self.reporter, self.ticket.pk, {"title": "Must roll back"})
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, "Network outage")

    def test_transition_rollback(self):
        with patch("tickets.services.tickets.record_event", side_effect=IntegrityError("test")):
            with self.assertRaises(IntegrityError):
                transition_ticket(self.staff, self.ticket.pk, {"status": "in_progress"})
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.status, Ticket.Status.OPEN)

    def test_comment_rollback(self):
        with patch("tickets.services.comments.record_event", side_effect=IntegrityError("test")):
            with self.assertRaises(IntegrityError):
                add_comment(self.reporter, self.ticket.pk, {"body": "Must roll back"})
        self.assertFalse(Comment.objects.filter(ticket=self.ticket).exists())
