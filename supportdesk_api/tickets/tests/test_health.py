from unittest.mock import patch
from django.db import DatabaseError
from django.test import TestCase

class HealthTests(TestCase):
    def test_liveness(self):
        self.assertEqual(self.client.get("/api/health/").json(), {"status": "ok"})

    def test_readiness(self):
        self.assertEqual(self.client.get("/api/ready/").json(), {"status": "ready"})

    def test_readiness_database_failure(self):
        with patch("tickets.views.health.connection.cursor", side_effect=DatabaseError("private details")):
            response = self.client.get("/api/ready/")
        self.assertEqual(response.status_code, 503)
        self.assertNotIn("private details", response.content.decode())
