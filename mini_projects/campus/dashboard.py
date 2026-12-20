"""Collect a personal snapshot without fetching full records."""

from decimal import Decimal

from django.db.models import Q
from django.utils import timezone

from applications.models import Application
from practice.study import Workbook
from recall.models import Card
from rooms.models import Reservation
from spending.models import Expense


def snapshot(user, now=None):
    if not user.is_authenticated:
        return {}
    local = timezone.localtime(now)
    day = local.date()
    jobs = Application.objects.filter(owner=user, follow_up__lte=day).exclude(
        stage=Application.Stage.CLOSED
    )
    purchases = Expense.objects.filter(
        owner=user, day__year=day.year, day__month=day.month
    ).order_by()
    cards = Card.objects.filter(owner=user, due__lte=day)
    upcoming = Reservation.objects.filter(owner=user).filter(
        Q(day__gt=day) | Q(day=day, hour__gt=local.hour)
    )
    practice = Workbook(user)
    return {
        "practice": practice.summary(),
        "next_exercise": practice.recommend(),
        "day": day,
        "follow_ups": jobs.count(),
        "spending": sum(
            purchases.values_list("amount", flat=True).iterator(), Decimal(0)
        ),
        "cards": cards.count(),
        "booking": upcoming.first(),
    }
