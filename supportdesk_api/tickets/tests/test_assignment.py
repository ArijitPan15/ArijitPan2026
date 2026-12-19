from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class AssignmentTests(SupportTestCase):
    def setUp(self):
        self.url = f"/api/tickets/{self.ticket.pk}/assignment/"

    def test_reporter_cannot_assign(self):
        self.sign_in()
        self.assertEqual(self.post_json(self.url, {"assignee_id": self.staff.pk}).status_code, 403)

    def test_staff_assign_and_unassign(self):
        self.sign_in(self.staff)
        result = self.post_json(self.url, {"assignee_id": self.staff.pk})
        self.assertEqual(result.status_code, 200)
        self.assertEqual(result.json()["assignee"]["id"], self.staff.pk)
        result = self.post_json(self.url, {"assignee_id": None})
        self.assertEqual(result.status_code, 200)
        self.assertIsNone(result.json()["assignee"])
        self.assertEqual(self.ticket.audit_events.filter(action=AuditEvent.Action.ASSIGNED).count(), 2)

    def test_cannot_assign_reporter(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"assignee_id": self.reporter.pk}).status_code, 400)

    def test_boolean_is_not_valid_id(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"assignee_id": True}).status_code, 400)

    def test_closed_ticket_cannot_be_assigned(self):
        self.ticket.status = Ticket.Status.CLOSED
        self.ticket.save()
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"assignee_id": self.staff.pk}).status_code, 409)

    def test_missing_assignee_is_rejected(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {}).status_code, 400)
