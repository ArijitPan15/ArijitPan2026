from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class WorkflowTests(SupportTestCase):
    def setUp(self):
        self.url = f"/api/tickets/{self.ticket.pk}/transition/"

    def test_staff_lifecycle(self):
        self.sign_in(self.staff)
        for target in ["in_progress", "resolved", "closed"]:
            with self.subTest(target=target):
                response = self.post_json(self.url, {"status": target})
                self.assertEqual(response.status_code, 200)
                self.assertEqual(response.json()["status"], target)
        self.assertEqual(self.ticket.audit_events.filter(action=AuditEvent.Action.TRANSITIONED).count(), 3)

    def test_reporter_may_close_open_ticket(self):
        self.sign_in()
        response = self.post_json(self.url, {"status": "closed"})
        self.assertEqual(response.status_code, 200)

    def test_reporter_may_not_resolve_ticket(self):
        self.sign_in()
        self.assertEqual(self.post_json(self.url, {"status": "resolved"}).status_code, 409)

    def test_staff_may_not_skip_in_progress(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"status": "resolved"}).status_code, 409)

    def test_closed_ticket_cannot_reopen(self):
        self.ticket.status = Ticket.Status.CLOSED
        self.ticket.save()
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"status": "open"}).status_code, 409)

    def test_invalid_status_is_bad_request(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(self.url, {"status": "invalid"}).status_code, 400)

    def test_other_reporter_cannot_transition(self):
        self.sign_in(self.other)
        self.assertEqual(self.post_json(self.url, {"status": "closed"}).status_code, 404)
