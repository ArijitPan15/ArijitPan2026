from datetime import timedelta

from django.conf import settings
from django.db import models
from django.utils import timezone


class Card(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    topic = models.CharField(max_length=50)
    question = models.CharField(max_length=240)
    answer = models.TextField(max_length=1800)
    due = models.DateField(default=timezone.localdate)
    level = models.PositiveSmallIntegerField(default=0)
    reviews = models.PositiveIntegerField(default=0)
    intervals = (1, 3, 7, 14, 30, 60)

    class Meta:
        ordering = ["due", "pk"]
        indexes = [models.Index(fields=["owner", "due"])]

    def grade(self, result, today):
        """Advance only a still-due card. A stale tab cannot move it twice."""
        if result not in ("again", "known"):
            raise ValueError("Unknown grade")
        next_level = (
            min(self.level + 1, len(self.intervals) - 1) if result == "known" else 0
        )
        days = self.intervals[next_level]
        return Card.objects.filter(
            pk=self.pk, owner_id=self.owner_id, due__lte=today, reviews=self.reviews
        ).update(
            due=today + timedelta(days=days),
            level=next_level,
            reviews=models.F("reviews") + 1,
        )
