from tickets.models import Ticket
from .base import SupportTestCase

class DashboardTests(SupportTestCase):
    def test_reporter_counts_only_own_records(self):
        self.sign_in()
        result = self.client.get("/api/dashboard/").json()
        self.assertEqual(result["total"], 1)
        self.assertEqual(result["by_status"], {"open": 1, "in_progress": 0, "resolved": 0, "closed": 0})
        self.assertEqual(result["by_priority"]["normal"], 1)

    def test_staff_counts_across_reporters(self):
        self.sign_in(self.staff)
        self.other_ticket.status = Ticket.Status.RESOLVED
        self.other_ticket.save()
        result = self.client.get("/api/dashboard/").json()
        self.assertEqual(result["total"], 2)
        self.assertEqual(result["by_status"]["resolved"], 1)

    def test_anonymous_cannot_access_dashboard(self):
        self.assertEqual(self.client.get("/api/dashboard/").status_code, 401)
