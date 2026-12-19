from django.contrib.auth import get_user_model
from django.test import TestCase
from tickets.models import Ticket

class SupportTestCase(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.reporter = User.objects.create_user(username="reporter", password="test-pass-123")
        cls.other = User.objects.create_user(username="other", password="test-pass-456")
        cls.staff = User.objects.create_user(username="agent", password="test-pass-789", is_staff=True)
        cls.ticket = Ticket.objects.create(title="Network outage", description="Cannot access service", reporter=cls.reporter)
        cls.other_ticket = Ticket.objects.create(title="Printer issue", description="Printer offline", reporter=cls.other)

    def sign_in(self, user=None):
        self.client.force_login(user or self.reporter)

    def post_json(self, path, payload):
        return self.client.post(path, payload, content_type="application/json")

    def patch_json(self, path, payload):
        return self.client.patch(path, payload, content_type="application/json")
