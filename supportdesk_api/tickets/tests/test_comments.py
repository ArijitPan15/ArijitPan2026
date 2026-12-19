from tickets.models import AuditEvent, Ticket
from .base import SupportTestCase

class CommentTests(SupportTestCase):
    def setUp(self):
        self.url = f"/api/tickets/{self.ticket.pk}/comments/"
        self.sign_in()

    def test_reporter_can_comment_and_read_comments(self):
        response = self.post_json(self.url, {"body": "  Additional details  "})
        self.assertEqual(response.status_code, 201)
        comment = self.ticket.comments.get()
        self.assertEqual(comment.author, self.reporter)
        self.assertEqual(comment.body, "Additional details")
        self.assertEqual(self.client.get(self.url).json()["count"], 1)
        event = self.ticket.audit_events.get(action=AuditEvent.Action.COMMENTED)
        self.assertEqual(event.details, {"comment_id": comment.pk})

    def test_blank_comment(self):
        self.assertEqual(self.post_json(self.url, {"body": "  "}).status_code, 400)

    def test_long_comment(self):
        self.assertEqual(self.post_json(self.url, {"body": "x" * 2001}).status_code, 400)

    def test_other_reporter_cannot_comment(self):
        self.sign_in(self.other)
        self.assertEqual(self.post_json(self.url, {"body": "Not mine"}).status_code, 404)

    def test_closed_ticket_cannot_receive_comments(self):
        self.ticket.status = Ticket.Status.CLOSED
        self.ticket.save()
        self.assertEqual(self.post_json(self.url, {"body": "Details"}).status_code, 409)
