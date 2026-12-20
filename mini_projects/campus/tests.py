from django.contrib.auth import get_user_model
from django.test import Client, TestCase


class AccountTests(TestCase):
    def test_landing(self):
        response = self.client.get("/")
        self.assertContains(response, "Create an account")
        self.assertContains(response, "12 simulations without signing in")
        self.assertContains(response, 'href="/lab/edits/">Try a simulation')
        self.assertContains(response, 'href="/lab/notebook/"')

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

    def test_custom_simulator_survives_login_and_registration(self):
        path = "/lab/edits/?source=bag&target=bug"
        self.assertContains(
            self.client.get(path),
            "next=%2Flab%2Fedits%2F%3Fsource%3Dbag%26target%3Dbug",
        )
        login_page = self.client.get("/login/", {"next": path})
        self.assertContains(
            login_page, "/join/?next=%2Flab%2Fedits%2F%3Fsource%3Dbag%26target%3Dbug"
        )
        self.assertEqual(
            self.client.get("/join/", {"next": path}).context["next"], path
        )
        password = "season-library-357"
        response = self.client.post(
            "/join/",
            {
                "username": "lee",
                "password1": password,
                "password2": password,
                "next": path,
            },
            follow=True,
        )
        self.assertRedirects(response, path)
        self.assertContains(response, "Minimum edits · 1")
        self.assertContains(response, "Save this result")
        self.client.post("/logout/")
        response = self.client.post(
            "/login/", {"username": "lee", "password": password, "next": path}
        )
        self.assertRedirects(response, path)

    def test_signup_rejects_external_targets(self):
        for next_page in (
            "https://example.org/",
            "//example.org/",
            "/\\example.org/",
            "javascript:void(0)",
        ):
            self.assertEqual(
                self.client.get("/join/", {"next": next_page}).context["next"], ""
            )
        payload = {
            "username": "sara",
            "password1": "desk-blue-846",
            "password2": "desk-blue-846",
            "next": "//example.org/",
        }
        self.assertRedirects(self.client.post("/join/", payload), "/")
