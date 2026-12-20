"""Populate a new student's private workspace with fictional examples."""

from datetime import timedelta

from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from applications.models import Application
from recall.models import Card
from spending.models import Expense

CARDS = (
    (
        "Django",
        "What does form.save(commit=False) return?",
        "A model instance. You can set its owner before saving it to the database.",
    ),
    (
        "REST",
        "What is the difference between PUT and PATCH?",
        "PUT supplies the replacement representation. PATCH changes selected fields.",
    ),
    (
        "Python",
        "Why use Decimal for expenses?",
        "Decimal can represent exact base-ten amounts such as 0.10 when created from strings.",
    ),
    (
        "Java",
        "How does a priority queue help allocate rooms?",
        "Its minimum end time tells us which occupied room will become free first.",
    ),
    (
        "C++",
        "When can a deque replace a priority queue for shortest paths?",
        "For 0–1 BFS, put zero-cost moves at the front and unit-cost moves at the back.",
    ),
    (
        "DSA",
        "What does a cycle mean in course prerequisites?",
        "At least one course would require itself through a chain. A complete ordering is impossible.",
    ),
    (
        "OS",
        "How do you calculate turnaround and waiting time for one CPU burst?",
        "Turnaround equals completion minus arrival. Waiting equals turnaround minus burst.",
    ),
    (
        "Networks",
        "How many usable hosts fit in a conventional IPv4 /26 subnet?",
        "There are 64 addresses. Reserving the network and broadcast addresses leaves 62 hosts.",
    ),
)


class Command(BaseCommand):
    help = "Load examples into an existing account with no applications, expenses or cards."

    def add_arguments(self, parser):
        parser.add_argument("username")

    @transaction.atomic
    def handle(self, *args, **options):
        try:
            user = (
                get_user_model()
                .objects.select_for_update()
                .get(username=options["username"])
            )
        except get_user_model().DoesNotExist as exc:
            raise CommandError("Create this user in the web app first.") from exc
        if any(
            model.objects.filter(owner=user).exists()
            for model in (Application, Expense, Card)
        ):
            raise CommandError(
                "This account already has data. Use a new account for the demo."
            )
        today = timezone.localdate()
        for company, role, stage, offset in (
            ("Example Labs", "Python intern", "interview", 0),
            ("Demo Books", "Backend developer", "applied", 2),
            ("Sample Transit", "API developer", "saved", 4),
        ):
            Application.objects.create(
                owner=user,
                company=company,
                role=role,
                stage=stage,
                follow_up=today + timedelta(days=offset),
                notes="Fictional example for practice.",
            )
        for item, amount, category in (
            ("Train ticket", "35.00", "travel"),
            ("Lunch", "68.50", "food"),
            ("Exercise book", "42.75", "books"),
            ("Tea", "12.00", "food"),
        ):
            Expense.objects.create(
                owner=user, day=today, item=item, amount=amount, category=category
            )
        Card.objects.bulk_create(
            [
                Card(owner=user, topic=topic, question=q, answer=a, due=today)
                for topic, q, a in CARDS
            ]
        )
        self.stdout.write(
            self.style.SUCCESS(
                f"Created 3 applications, 4 expenses and {len(CARDS)} revision cards."
            )
        )
