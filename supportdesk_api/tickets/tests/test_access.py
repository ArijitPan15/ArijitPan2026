from .base import SupportTestCase

class AccessTests(SupportTestCase):
    def test_anonymous_cannot_list_tickets(self):
        self.assertEqual(self.client.get("/api/tickets/").status_code, 401)

    def test_reporter_only_sees_own_tickets(self):
        self.sign_in()
        result = self.client.get("/api/tickets/").json()
        self.assertEqual([item["id"] for item in result["results"]], [self.ticket.pk])

    def test_staff_can_see_all_tickets(self):
        self.sign_in(self.staff)
        result = self.client.get("/api/tickets/").json()
        self.assertEqual(result["count"], 2)

    def test_other_reporter_cannot_read_ticket(self):
        self.sign_in()
        self.assertEqual(self.client.get(f"/api/tickets/{self.other_ticket.pk}/").status_code, 404)

    def test_other_reporter_cannot_patch_ticket(self):
        self.sign_in()
        response = self.patch_json(f"/api/tickets/{self.other_ticket.pk}/", {"title": "changed"})
        self.assertEqual(response.status_code, 404)
        self.other_ticket.refresh_from_db()
        self.assertEqual(self.other_ticket.title, "Printer issue")

    def test_other_reporter_cannot_read_comments_or_audit(self):
        self.sign_in()
        self.assertEqual(self.client.get(f"/api/tickets/{self.other_ticket.pk}/comments/").status_code, 404)
        self.assertEqual(self.client.get(f"/api/tickets/{self.other_ticket.pk}/audit/").status_code, 404)
