from datetime import datetime, timedelta, timezone
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.contrib.auth.models import AnonymousUser
from django.test import TestCase

from applications.models import Application
from practice.models import grade
from recall.models import Card
from rooms.models import Reservation
from spending.models import Expense

from .dashboard import snapshot


class DashboardTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user("ivy")
        cls.other = get_user_model().objects.create_user("jay")
        # Shortly after local midnight in Kolkata, still February in UTC.
        cls.now = datetime(2024, 2, 29, 19, tzinfo=timezone.utc)
        cls.day = datetime(2024, 3, 1).date()
        for user in (cls.user, cls.other):
            for stage, offset in [
                ("saved", 0),
                ("applied", -1),
                ("closed", 0),
                ("interview", 1),
            ]:
                Application.objects.create(
                    owner=user,
                    company="Example",
                    role="Dev",
                    stage=stage,
                    follow_up=cls.day + timedelta(days=offset),
                )
            Card.objects.create(
                owner=user, question="First", answer="A", topic="CS", due=cls.day
            )
            Card.objects.create(
                owner=user,
                question="Second",
                answer="B",
                topic="CS",
                due=cls.day + timedelta(days=1),
            )
            for offset, amount in [(-1, "999"), (0, "2.55"), (0, "0.20")]:
                Expense.objects.create(
                    owner=user,
                    item="Pen",
                    category="other",
                    amount=amount,
                    day=cls.day + timedelta(days=offset),
                )
        Reservation.objects.create(owner=cls.other, day=cls.day, hour=10, room="north")
        Reservation.objects.create(owner=cls.user, day=cls.day, hour=13, room="lab")

    def test_five_queries_for_private_totals(self):
        with self.assertNumQueries(5):
            summary = snapshot(self.user, self.now)
        self.assertEqual(summary["day"], self.day)
        self.assertEqual(summary["cards"], 1)
        self.assertEqual(summary["follow_ups"], 2)
        self.assertEqual(summary["spending"], Decimal("2.75"))
        self.assertEqual(summary["booking"].room, "lab")

    def test_skip_started_booking(self):
        self.assertIsNone(
            snapshot(self.user, self.now + timedelta(hours=13))["booking"]
        )

    def test_anonymous_no_private_queries(self):
        with self.assertNumQueries(0):
            self.assertEqual(snapshot(AnonymousUser()), {})
        self.assertNotContains(self.client.get("/"), "Your study dashboard")

    def test_new_account(self):
        self.client.force_login(get_user_model().objects.create_user("fresh"))
        res = self.client.get("/")
        for expected in [
            "0 of 1000 solved · 0 to retry",
            "0 follow-ups due",
            "0 cards due",
            "₹0.00 this month",
            "No upcoming bookings",
        ]:
            self.assertContains(res, expected)

    def test_resume_oldest_mistake_for_this_student_only(self):
        grade(self.other, "slicing-02", "-1", 0)
        grade(self.user, "slicing-01", "12", 0)
        grade(self.user, "slicing-03", "-1", 0)
        self.client.force_login(self.user)
        response = self.client.get("/")
        self.assertContains(response, "1 of 1000 solved · 1 to retry")
        self.assertContains(response, 'href="/practice/solve/slicing-03/"')
        self.assertNotContains(response, "slicing-02")
        self.client.logout()
        self.assertNotContains(self.client.get("/"), "slicing-03")
