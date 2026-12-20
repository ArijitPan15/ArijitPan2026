from django.contrib.auth import get_user_model
from django.test import Client, TestCase


class AccountTests(TestCase):
    def test_landing(self):
        self.assertContains(self.client.get("/"), "Create an account")

    def test_signup_and_logout(self):
        password = "purple-chair-9421"
        response = self.client.post(
            "/join/",
            {"username": "sam", "password1": password, "password2": password},
            follow=True,
        )
        self.assertContains(response, "Hi, sam.")
        self.assertRedirects(self.client.get("/join/"), "/")
        self.assertEqual(self.client.get("/logout/").status_code, 405)
        self.assertRedirects(self.client.post("/logout/"), "/")
        self.assertNotIn("_auth_user_id", self.client.session)

    def test_invalid_signup(self):
        response = self.client.post(
            "/join/", {"username": "sam", "password1": "1", "password2": "1"}
        )
        self.assertTrue(response.context["form"].errors)
        self.assertFalse(get_user_model().objects.exists())

    def test_csrf(self):
        self.assertEqual(
            Client(enforce_csrf_checks=True).post("/join/").status_code, 403
        )

    def test_login_ignores_external_return_url(self):
        get_user_model().objects.create_user("sam", password="one-safe-pass")
        response = self.client.post(
            "/login/",
            {
                "username": "sam",
                "password": "one-safe-pass",
                "next": "https://example.org/",
            },
        )
        self.assertRedirects(response, "/")
