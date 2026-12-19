from django.contrib.auth import get_user_model
from tickets.models import Ticket
from .base import SupportTestCase

class MetadataTests(SupportTestCase):
    def test_authenticated_options(self):
        self.sign_in()
        response = self.client.get("/api/metadata/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual({item["value"] for item in response.json()["statuses"]}, set(Ticket.Status.values))

    def test_reporter_actions(self):
        self.sign_in()
        response = self.client.get(f"/api/tickets/{self.ticket.pk}/actions/")
        self.assertEqual(response.json(), {"can_edit": True, "can_assign": False, "can_comment": True, "transitions": ["closed"]})

    def test_staff_actions_for_in_progress_ticket(self):
        self.sign_in(self.staff)
        self.ticket.status = Ticket.Status.IN_PROGRESS
        self.ticket.save()
        actions = self.client.get(f"/api/tickets/{self.ticket.pk}/actions/").json()
        self.assertTrue(actions["can_assign"])
        self.assertEqual(actions["transitions"], ["open", "resolved"])

    def test_cannot_discover_other_reporter_actions(self):
        self.sign_in(self.other)
        self.assertEqual(self.client.get(f"/api/tickets/{self.ticket.pk}/actions/").status_code, 404)

    def test_closed_ticket_disables_mutations(self):
        self.sign_in(self.staff)
        self.ticket.status = Ticket.Status.CLOSED
        self.ticket.save()
        self.assertEqual(self.client.get(f"/api/tickets/{self.ticket.pk}/actions/").json(),
                         {"can_edit": False, "can_assign": False, "can_comment": False, "transitions": []})

    def test_staff_directory_rejects_reporter(self):
        self.sign_in()
        self.assertEqual(self.client.get("/api/staff/").status_code, 403)

    def test_staff_directory_excludes_reporters_and_inactive_staff(self):
        get_user_model().objects.create_user(username="inactive", is_staff=True, is_active=False)
        self.sign_in(self.staff)
        response = self.client.get("/api/staff/")
        self.assertEqual(response.json()["results"], [{"id": self.staff.pk, "username": self.staff.username}])

    def test_staff_directory_search(self):
        self.sign_in(self.staff)
        self.assertEqual(self.client.get("/api/staff/", {"search": "not found"}).json()["count"], 0)
