from django.conf import settings
from django.db import models

HOURS = [(h, f"{h:02d}:00 – {h + 1:02d}:00") for h in range(9, 18)]


class Reservation(models.Model):
    class Room(models.TextChoices):
        LAB = "lab", "Computer lab"
        NORTH = "north", "North room"
        SOUTH = "south", "South room"

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    room = models.CharField(max_length=8, choices=Room)
    day = models.DateField()
    hour = models.PositiveSmallIntegerField(choices=HOURS)

    class Meta:
        ordering = ["day", "hour", "room"]
        constraints = [
            models.UniqueConstraint(
                fields=["day", "hour", "room"], name="unique_room_slot"
            ),
            models.UniqueConstraint(
                fields=["owner", "day", "hour"], name="one_room_per_hour"
            ),
            models.CheckConstraint(
                condition=models.Q(hour__range=(9, 17)), name="opening_hours"
            ),
        ]
