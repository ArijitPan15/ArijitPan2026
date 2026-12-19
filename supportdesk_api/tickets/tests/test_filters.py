from tickets.models import Ticket
from .base import SupportTestCase

class FilterTests(SupportTestCase):
    def setUp(self):
        self.sign_in(self.staff)
        self.ticket.priority = Ticket.Priority.HIGH
        self.ticket.assignee = self.staff
        self.ticket.save()

    def results(self, **query):
        response = self.client.get("/api/tickets/", query)
        self.assertEqual(response.status_code, 200)
        return response.json()

    def test_priority_filter(self):
        self.assertEqual(self.results(priority="high")["count"], 1)

    def test_search_matches_case_insensitively(self):
        self.assertEqual(self.results(search="NETWORK")["results"][0]["id"], self.ticket.pk)

    def test_assignment_filters(self):
        self.assertEqual(self.results(assignee="me")["count"], 1)
        self.assertEqual(self.results(assignee="unassigned")["count"], 1)

    def test_page_limit_and_next(self):
        result = self.results(limit=1, order="oldest")
        self.assertEqual(result["count"], 2)
        self.assertEqual(result["next_offset"], 1)
        self.assertEqual(result["results"][0]["id"], self.ticket.pk)
        next_page = self.results(limit=1, offset=1, order="oldest")
        self.assertIsNone(next_page["next_offset"])
        self.assertEqual(next_page["results"][0]["id"], self.other_ticket.pk)

    def test_invalid_pagination(self):
        for query in [{"limit": 0}, {"limit": 101}, {"offset": -1}, {"offset": "abc"}]:
            with self.subTest(query=query):
                self.assertEqual(self.client.get("/api/tickets/", query).status_code, 400)

    def test_invalid_filters(self):
        for query in [{"priority": "nonsense"}, {"status": "unknown"}, {"order": "invalid"}, {"assignee": "unknown"}]:
            with self.subTest(query=query):
                self.assertEqual(self.client.get("/api/tickets/", query).status_code, 400)
