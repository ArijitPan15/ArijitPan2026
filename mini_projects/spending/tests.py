import csv
from datetime import date, timedelta
from decimal import Decimal

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import Expense


class SpendingTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("sam")
        cls.other = get_user_model().objects.create_user("raj")
        cls.data = {
            "item": "Notebook",
            "day": "2024-02-29",
            "amount": "25.25",
            "category": "books",
        }
        cls.item = Expense.objects.create(owner=cls.me, **cls.data)
        cls.foreign = Expense.objects.create(
            owner=cls.other, **{**cls.data, "item": "Hidden"}
        )
        Expense.objects.create(
            owner=cls.me, **{**cls.data, "item": "Old", "day": date(2024, 1, 31)}
        )

    def setUp(self):
        self.client.force_login(self.me)

    def test_roundtrip(self):
        res = self.client.post(
            "/spending/",
            {**self.data, "amount": "0.10", "owner": self.other.pk},
            follow=True,
        )
        self.assertContains(res, "₹25.35")
        self.assertEqual(res.context["total"], Decimal("25.35"))
        self.assertEqual(res.context["categories"], [("Books", Decimal("25.35"))])

    def test_export_filters_month_and_user(self):
        res = self.client.get("/spending/statement.csv?month=2024-02")
        self.assertEqual(
            list(csv.reader(res.content.decode().splitlines()))[1:],
            [["2024-02-29", "Notebook", "Books", "25.25"]],
        )
        self.assertIn("expenses-2024-02.csv", res.headers["Content-Disposition"])

    def test_export_treats_formulas_as_text(self):
        self.client.post("/spending/", {**self.data, "item": "=1+2"})
        self.assertContains(
            self.client.get("/spending/statement.csv?month=2024-02"), "'=1+2"
        )

    def test_reject_bad_month(self):
        for suffix in ["", "statement.csv"]:
            self.assertEqual(
                self.client.get(f"/spending/{suffix}?month=2024-13").status_code, 400
            )

    def test_invalid_amount_or_date(self):
        for value in ["-3", "0", "0.001", "NaN"]:
            res = self.client.post("/spending/", {**self.data, "amount": value})
            self.assertIn("amount", res.context["form"].errors)
        res = self.client.post(
            "/spending/", {**self.data, "day": timezone.localdate() + timedelta(days=1)}
        )
        self.assertIn("day", res.context["form"].errors)
        self.assertEqual(Expense.objects.count(), 3)

    def test_can_only_delete_own_expenses(self):
        self.assertEqual(
            self.client.post(f"/spending/{self.foreign.pk}/remove/").status_code, 404
        )
        self.assertRedirects(
            self.client.post(f"/spending/{self.item.pk}/remove/"),
            "/spending/?month=2024-02",
        )

    def test_export_needs_login(self):
        self.client.logout()
        self.assertEqual(self.client.get("/spending/statement.csv").status_code, 302)
