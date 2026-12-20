from datetime import timedelta

from django.contrib.auth import get_user_model
from django.test import TestCase
from django.utils import timezone

from .models import Reservation


class RoomsTest(TestCase):
    def setUp(self):
        self.me = get_user_model().objects.create_user("sam")
        self.other = get_user_model().objects.create_user("secret_identity")
        self.client.force_login(self.me)
        self.day = timezone.localdate() + timedelta(days=1)
        self.data = {"day": self.day, "hour": 13, "room": "south"}
        self.url = f"/rooms/?day={self.day}"

    def test_booking(self):
        res = self.client.post("/rooms/", self.data, follow=True)
        self.assertContains(res, "Yours")
        self.assertContains(res, "Busy")
        self.assertEqual(Reservation.objects.get().owner, self.me)

    def test_no_overlap_for_same_user(self):
        self.client.post("/rooms/", self.data)
        self.client.post("/rooms/", {**self.data, "room": "lab"})
        self.assertEqual(Reservation.objects.count(), 1)

    def test_shared_availability_hides_identity(self):
        Reservation.objects.create(owner=self.other, **self.data)
        response = self.client.get(self.url)
        self.assertContains(response, "Taken")
        self.assertNotContains(response, self.other.username)
        res = self.client.post("/rooms/", self.data, follow=True)
        self.assertContains(res, "already booked")
        self.assertEqual(Reservation.objects.count(), 1)

    def test_validation(self):
        for change in (
            {"hour": 8},
            {"hour": 18},
            {"room": "fake"},
            {"day": self.day - timedelta(days=2)},
            {"day": self.day + timedelta(days=13)},
        ):
            self.client.post("/rooms/", {**self.data, **change})
        self.assertEqual(Reservation.objects.count(), 0)

    def test_only_owner_can_cancel(self):
        slot = Reservation.objects.create(owner=self.me, **self.data)
        url = f"/rooms/{slot.pk}/cancel/"
        self.assertEqual(self.client.get(url).status_code, 405)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url).status_code, 404)
        self.client.force_login(self.me)
        self.assertRedirects(self.client.post(url), "/rooms/")
        self.assertFalse(Reservation.objects.exists())

    def test_historical_record_stays(self):
        slot = Reservation.objects.create(
            owner=self.me,
            day=timezone.localdate() - timedelta(days=1),
            room="lab",
            hour=14,
        )
        self.client.post(f"/rooms/{slot.pk}/cancel/")
        self.assertTrue(Reservation.objects.exists())
