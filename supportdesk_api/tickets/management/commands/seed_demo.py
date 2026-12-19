from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from tickets.models import Ticket
from tickets.services.tickets import create_ticket

class Command(BaseCommand):
    help = "Seed a few fictional tickets for an existing active reporter."

    def add_arguments(self, parser):
        parser.add_argument("--username", required=True)

    @transaction.atomic
    def handle(self, *args, **options):
        try:
            reporter = get_user_model().objects.get(username=options["username"], is_active=True)
        except get_user_model().DoesNotExist:
            raise CommandError("Create the active user before seeding tickets.") from None

        examples = [
            ("Example: dashboard not loading", "Fictional example for training.", "high"),
            ("Example: request new monitor", "Fictional example for training.", "normal"),
            ("Example: update profile details", "Fictional example for training.", "low"),
        ]
        created = 0
        for title, description, priority in examples:
            if not Ticket.objects.filter(reporter=reporter, title=title).exists():
                create_ticket(reporter, {"title": title, "description": description, "priority": priority})
                created += 1
        self.stdout.write(self.style.SUCCESS(f"Created {created} example tickets."))
