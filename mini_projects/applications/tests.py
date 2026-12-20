from django.contrib.auth import get_user_model
from django.test import TestCase

from .models import Application


class JobsTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("me")
        cls.other = get_user_model().objects.create_user("other")
        cls.data = {"company": "Orbit", "role": "Developer", "stage": "applied"}
        cls.job = Application.objects.create(owner=cls.me, **cls.data)

    def setUp(self):
        self.client.force_login(self.me)

    def test_owner_comes_from_session(self):
        response = self.client.post(
            "/applications/", {**self.data, "company": "Moon", "owner": self.other.pk}
        )
        self.assertRedirects(response, "/applications/")
        self.assertEqual(Application.objects.get(company="Moon").owner, self.me)

    def test_edit(self):
        self.client.post(
            f"/applications/{self.job.pk}/edit/", {**self.data, "stage": "offer"}
        )
        self.job.refresh_from_db()
        self.assertEqual(self.job.stage, "offer")

    def test_no_cross_account_access(self):
        self.client.force_login(self.other)
        self.assertNotContains(self.client.get("/applications/"), "Orbit")
        for path in ["edit", "remove"]:
            response = self.client.post(
                f"/applications/{self.job.pk}/{path}/", self.data
            )
            self.assertEqual(response.status_code, 404)
        self.assertTrue(Application.objects.filter(pk=self.job.pk).exists())

    def test_remove_requires_post(self):
        url = f"/applications/{self.job.pk}/remove/"
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertRedirects(self.client.post(url), "/applications/")
        self.assertFalse(Application.objects.exists())

    def test_search_combines_criteria(self):
        self.assertContains(
            self.client.get("/applications/?q=dev&stage=applied"), "Orbit"
        )
        self.assertNotContains(
            self.client.get("/applications/?q=dev&stage=offer"), "Orbit"
        )

    def test_invalid_fields_do_not_write(self):
        response = self.client.post(
            "/applications/", {**self.data, "stage": "fake", "follow_up": "2025-02-29"}
        )
        self.assertEqual(set(response.context["form"].errors), {"stage", "follow_up"})
        self.assertEqual(Application.objects.count(), 1)

    def test_anonymous_redirect(self):
        self.client.logout()
        self.assertRedirects(
            self.client.get("/applications/"), "/login/?next=/applications/"
        )
