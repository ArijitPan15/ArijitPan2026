from django.contrib.auth import get_user_model
from django.test import Client, TestCase

class SessionTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.user = get_user_model().objects.create_user(username="reporter", password="test-password-123")

    def setUp(self):
        self.browser = Client(enforce_csrf_checks=True)

    def token(self):
        return self.browser.get("/api/auth/csrf/").json()["csrf_token"]

    def login(self):
        return self.browser.post(
            "/api/auth/login/", {"username": "reporter", "password": "test-password-123"},
            content_type="application/json", HTTP_X_CSRFTOKEN=self.token(),
        )

    def test_anonymous_me_is_unauthorized(self):
        self.assertEqual(self.browser.get("/api/auth/me/").status_code, 401)

    def test_missing_csrf_is_rejected_for_login(self):
        response = self.browser.post("/api/auth/login/", {"username": "reporter", "password": "test-password-123"}, content_type="application/json")
        self.assertEqual(response.status_code, 403)
        self.assertEqual(response.json()["error"]["code"], "csrf_failed")

    def test_valid_login_creates_session_and_returns_user(self):
        response = self.login()
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["user"]["username"], "reporter")
        self.assertEqual(self.browser.get("/api/auth/me/").json()["username"], "reporter")

    def test_invalid_credentials_get_generic_message(self):
        response = self.browser.post("/api/auth/login/", {"username": "reporter", "password": "wrong"}, content_type="application/json", HTTP_X_CSRFTOKEN=self.token())
        self.assertEqual(response.status_code, 401)
        self.assertEqual(response.json()["error"]["code"], "invalid_credentials")

    def test_login_password_preserves_whitespace(self):
        get_user_model().objects.create_user(username="space", password="  hi there  ")
        response = self.browser.post("/api/auth/login/", {"username": "space", "password": "  hi there  "}, content_type="application/json", HTTP_X_CSRFTOKEN=self.token())
        self.assertEqual(response.status_code, 200)

    def test_logout_invalidates_session(self):
        logged_in = self.login()
        response = self.browser.post("/api/auth/logout/", HTTP_X_CSRFTOKEN=logged_in.json()["csrf_token"])
        self.assertEqual(response.status_code, 200)
        self.assertEqual(self.browser.get("/api/auth/me/").status_code, 401)

    def test_csrf_protects_ticket_mutations(self):
        logged_in = self.login()
        self.assertEqual(logged_in.status_code, 200)
        response = self.browser.post("/api/tickets/", {"title": "Test", "description": "Details"}, content_type="application/json")
        self.assertEqual(response.status_code, 403)
        response = self.browser.post("/api/tickets/", {"title": "Test", "description": "Details"}, content_type="application/json", HTTP_X_CSRFTOKEN=logged_in.json()["csrf_token"])
        self.assertEqual(response.status_code, 201)
