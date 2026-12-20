"""Private records of validated simulation inputs and the original result."""

from django.conf import settings
from django.core.exceptions import ValidationError
from django.db import IntegrityError, models, transaction

from .catalog import TOOLS, evaluate


class Entries(models.QuerySet):
    def for_user(self, user):
        if not user.is_authenticated:
            return self.none()
        return self.filter(owner=user)


class Entry(models.Model):
    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=80)
    notes = models.CharField(max_length=600, blank=True)
    tool = models.SlugField(max_length=32)
    inputs = models.JSONField()
    summary = models.CharField(max_length=240)
    created = models.DateTimeField(auto_now_add=True)
    objects = Entries.as_manager()

    class Meta:
        ordering = ("-created", "-pk")
        constraints = [
            models.UniqueConstraint(
                fields=["owner", "tool", "title"], name="lab_private_title"
            )
        ]
        indexes = [models.Index(fields=["owner", "-created"])]

    @property
    def tool_label(self):
        return TOOLS[self.tool].name if self.tool in TOOLS else self.tool

    def replay(self):
        if self.tool not in TOOLS:
            raise ValidationError("This simulator is no longer available.")
        return evaluate(self.tool, self.inputs)

    @classmethod
    def record(cls, user, run, title, notes=""):
        if not user.is_authenticated or run.form.errors or not run.summary:
            raise ValidationError("Sign in and run a valid simulation before saving.")
        item = cls(
            owner=user,
            title=title.strip(),
            notes=notes.strip(),
            tool=run.slug,
            inputs=run.inputs,
            summary=run.summary,
        )
        item.full_clean(validate_constraints=False)
        try:
            with transaction.atomic():
                item.save(force_insert=True)
        except IntegrityError:
            if (
                cls.objects.for_user(user)
                .filter(title=item.title, tool=item.tool)
                .exists()
            ):
                raise ValidationError(
                    {"title": "Choose another title for this simulator."}
                ) from None
            raise
        return item
