from .base import SupportTestCase

class AuditTests(SupportTestCase):
    def test_creation_update_and_comment_history(self):
        self.sign_in()
        result = self.post_json("/api/tickets/", {"title": "New", "description": "Details"})
        pk = result.json()["id"]
        self.patch_json(f"/api/tickets/{pk}/", {"title": "Changed"})
        self.post_json(f"/api/tickets/{pk}/comments/", {"body": "Message"})
        response = self.client.get(f"/api/tickets/{pk}/audit/")
        self.assertEqual(response.status_code, 200)
        self.assertEqual([record["action"] for record in response.json()["results"]], ["created", "updated", "commented"])

    def test_cannot_post_audit_event(self):
        self.sign_in(self.staff)
        self.assertEqual(self.post_json(f"/api/tickets/{self.ticket.pk}/audit/", {"action": "created"}).status_code, 405)
