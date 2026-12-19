from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class TicketCreationTests(SupportTestCase):
    def setUp(self):
        self.sign_in()

    def test_creation_sets_reporter_and_default_status(self):
        response = self.post_json("/api/tickets/", {"title": "  New request  ", "description": "Please help"})
        self.assertEqual(response.status_code, 201)
        record = Ticket.objects.get(pk=response.json()["id"])
        self.assertEqual(record.reporter, self.reporter)
        self.assertEqual(record.title, "New request")
        self.assertEqual(record.status, Ticket.Status.OPEN)
        self.assertEqual(record.priority, Ticket.Priority.NORMAL)
        self.assertTrue(AuditEvent.objects.filter(ticket=record, action=AuditEvent.Action.CREATED).exists())

    def test_rejects_missing_title(self):
        self.assertEqual(self.post_json("/api/tickets/", {"description": "Details"}).status_code, 400)

    def test_rejects_blank_description(self):
        self.assertEqual(self.post_json("/api/tickets/", {"title": "New", "description": "  "}).status_code, 400)

    def test_rejects_oversized_title(self):
        self.assertEqual(self.post_json("/api/tickets/", {"title": "x" * 161, "description": "Details"}).status_code, 400)

    def test_rejects_invalid_priority(self):
        response = self.post_json("/api/tickets/", {"title": "New", "description": "Details", "priority": "invalid"})
        self.assertEqual(response.status_code, 400)

    def test_rejects_client_reporter_field(self):
        response = self.post_json("/api/tickets/", {"title": "New", "description": "Details", "reporter": self.other.pk})
        self.assertEqual(response.status_code, 400)

    def test_rejects_non_object_json(self):
        response = self.client.post("/api/tickets/", "[1, 2]", content_type="application/json")
        self.assertEqual(response.status_code, 400)

    def test_rejects_malformed_json(self):
        response = self.client.post("/api/tickets/", "{", content_type="application/json")
        self.assertEqual(response.status_code, 400)

    def test_rejects_incorrect_content_type(self):
        response = self.client.post("/api/tickets/", {"title": "Test"})
        self.assertEqual(response.status_code, 415)

    def test_rejects_delete(self):
        response = self.client.delete(f"/api/tickets/{self.ticket.pk}/")
        self.assertEqual(response.status_code, 405)
        self.assertEqual(response["Allow"], "GET, PATCH")
