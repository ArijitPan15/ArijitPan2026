from decimal import Decimal

from django.conf import settings
from django.core.validators import MinValueValidator
from django.db import models
from django.utils import timezone


class Expense(models.Model):
    class Category(models.TextChoices):
        FOOD = "food", "Food"
        TRAVEL = "travel", "Travel"
        BOOKS = "books", "Books"
        FEES = "fees", "Fees"
        OTHER = "other", "Other"

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    day = models.DateField(default=timezone.localdate)
    item = models.CharField(max_length=90)
    category = models.CharField(max_length=10, choices=Category)
    amount = models.DecimalField(
        "Amount (₹)",
        max_digits=10,
        decimal_places=2,
        validators=[MinValueValidator(Decimal("0.01"))],
    )

    class Meta:
        ordering = ["-day", "-pk"]
        indexes = [models.Index(fields=["owner", "day"])]
        constraints = [
            models.CheckConstraint(
                condition=models.Q(amount__gt=0), name="positive_expense"
            )
        ]
