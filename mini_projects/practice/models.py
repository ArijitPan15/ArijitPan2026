from django.conf import settings
from django.core.validators import RegexValidator
from django.db import models
from django.utils import timezone

from .catalog import resolve


class Progress(models.Model):
    """One aggregate per learner and exercise. No free-form responses."""

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    key = models.CharField(
        max_length=64, validators=[RegexValidator(r"^[a-z0-9-]+-[0-9]{2}$")]
    )
    attempts = models.PositiveIntegerField(default=0)
    correct = models.PositiveIntegerField(default=0)
    last_answer = models.BigIntegerField(null=True, blank=True)
    last_correct = models.BooleanField(default=False)
    answered_at = models.DateTimeField(null=True, blank=True)
    saved = models.BooleanField(default=False)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "key"], name="practice_one_progress_row"
            ),
            models.CheckConstraint(
                condition=models.Q(correct__lte=models.F("attempts")),
                name="practice_valid_score",
            ),
        ]
        indexes = [models.Index(fields=["owner", "-answered_at"])]

    @property
    def status(self):
        if not self.attempts:
            return "new"
        return "solved" if self.last_correct else "retry"


def grade(user, key, answer, version):
    """Compare and update atomically, ignoring a repeated form submission."""
    task = resolve(key)
    correct = task.question.check(answer)
    if not user.is_authenticated or type(version) is not int or version < 0:
        raise ValueError("Sign in and submit the current attempt number.")
    if version == 0:
        Progress.objects.get_or_create(owner=user, key=task.key)
    return bool(
        Progress.objects.filter(owner=user, key=task.key, attempts=version).update(
            last_answer=int(answer),
            last_correct=correct,
            answered_at=timezone.now(),
            attempts=models.F("attempts") + 1,
            correct=models.F("correct") + int(correct),
        )
    )
