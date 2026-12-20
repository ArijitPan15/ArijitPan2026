from django.conf import settings
from django.db import models


class Application(models.Model):
    class Stage(models.TextChoices):
        SAVED = "saved", "Saved"
        APPLIED = "applied", "Applied"
        INTERVIEW = "interview", "Interview"
        OFFER = "offer", "Offer"
        CLOSED = "closed", "Closed"

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    company = models.CharField(max_length=100)
    role = models.CharField(max_length=120)
    stage = models.CharField(max_length=12, choices=Stage, default=Stage.SAVED)
    follow_up = models.DateField(blank=True, null=True)
    notes = models.TextField(max_length=1200, blank=True)
    updated = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = [models.F("follow_up").asc(nulls_last=True), "-updated", "-pk"]
        indexes = [models.Index(fields=["owner", "stage", "follow_up"])]

    def __str__(self):
        return f"{self.role} at {self.company}"
