from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class UpdateTests(SupportTestCase):
    def setUp(self):
        self.sign_in()
        self.url = f"/api/tickets/{self.ticket.pk}/"

    def test_reporter_can_edit_open_ticket(self):
        result = self.patch_json(self.url, {"title": "Updated", "description": "New confidential details"})
        self.assertEqual(result.status_code, 200)
        self.ticket.refresh_from_db()
        self.assertEqual(self.ticket.title, "Updated")
        event = self.ticket.audit_events.get(action=AuditEvent.Action.UPDATED)
        self.assertEqual(event.details, {"fields": ["description", "title"]})

    def test_noop_does_not_create_audit_entry(self):
        response = self.patch_json(self.url, {"title": self.ticket.title})
        self.assertEqual(response.status_code, 200)
        self.assertFalse(self.ticket.audit_events.exists())

    def test_rejects_empty_patch(self):
        self.assertEqual(self.patch_json(self.url, {}).status_code, 400)

    def test_rejects_status_in_patch(self):
        self.assertEqual(self.patch_json(self.url, {"status": "closed"}).status_code, 400)

    def test_reporter_cannot_edit_in_progress_ticket(self):
        self.ticket.status = Ticket.Status.IN_PROGRESS
        self.ticket.save()
        self.assertEqual(self.patch_json(self.url, {"title": "Updated"}).status_code, 403)

    def test_staff_can_edit_in_progress_ticket(self):
        self.ticket.status = Ticket.Status.IN_PROGRESS
        self.ticket.save()
        self.sign_in(self.staff)
        self.assertEqual(self.patch_json(self.url, {"priority": "high"}).status_code, 200)

    def test_closed_ticket_cannot_be_edited(self):
        self.ticket.status = Ticket.Status.CLOSED
        self.ticket.save()
        self.sign_in(self.staff)
        self.assertEqual(self.patch_json(self.url, {"title": "Updated"}).status_code, 409)
