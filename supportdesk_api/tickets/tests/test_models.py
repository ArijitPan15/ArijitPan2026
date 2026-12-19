from django.db import IntegrityError, transaction
from tickets.models import Ticket
from .base import SupportTestCase

class ModelConstraintTests(SupportTestCase):
    def test_database_rejects_invalid_status(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Ticket.objects.filter(pk=self.ticket.pk).update(status="made_up")

    def test_database_rejects_invalid_priority(self):
        with self.assertRaises(IntegrityError), transaction.atomic():
            Ticket.objects.filter(pk=self.ticket.pk).update(priority="made_up")
