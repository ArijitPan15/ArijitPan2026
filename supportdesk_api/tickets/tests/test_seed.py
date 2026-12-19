from io import StringIO
from django.core.management import call_command, CommandError
from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class SeedTests(SupportTestCase):
    def test_seed_is_idempotent(self):
        for _ in range(2):
            call_command("seed_demo", username=self.reporter.username, stdout=StringIO())
        seeded = Ticket.objects.filter(reporter=self.reporter, title__startswith="Example:")
        self.assertEqual(seeded.count(), 3)
        self.assertEqual(AuditEvent.objects.filter(ticket__in=seeded, action=AuditEvent.Action.CREATED).count(), 3)

    def test_seed_requires_existing_user(self):
        with self.assertRaises(CommandError):
            call_command("seed_demo", username="missing", stdout=StringIO())
