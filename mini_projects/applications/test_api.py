from django.contrib.auth import get_user_model
from rest_framework.test import APIClient, APITestCase

from .models import Application


class JobApiTests(APITestCase):
    url = "/api/jobs/"

    @classmethod
    def setUpTestData(cls):
        cls.person = get_user_model().objects.create_user("bob")
        cls.other = get_user_model().objects.create_user("sue")
        cls.data = {"company": "Example", "role": "Python intern", "stage": "saved"}
        cls.foreign = Application.objects.create(owner=cls.other, **cls.data)

    def setUp(self):
        self.client.force_login(self.person)

    def test_unauthenticated(self):
        self.client.logout()
        self.assertEqual(self.client.get(self.url).status_code, 403)
        self.assertEqual(self.client.post(self.url, self.data).status_code, 403)

    def test_post_get_put_patch_delete(self):
        res = self.client.post(
            self.url, {**self.data, "owner": self.other.pk}, format="json"
        )
        self.assertEqual(res.status_code, 201)
        self.assertNotIn("owner", res.data)
        pk = res.data["id"]
        self.assertEqual(Application.objects.get(pk=pk).owner, self.person)
        detail = f"{self.url}{pk}/"
        self.assertEqual(self.client.get(detail).data["role"], "Python intern")
        self.assertEqual(
            self.client.put(
                detail, {**self.data, "role": "Developer"}, format="json"
            ).status_code,
            200,
        )
        res = self.client.patch(detail, {"stage": "interview"}, format="json")
        self.assertEqual(
            (res.data["stage"], res.data["role"]), ("interview", "Developer")
        )
        self.assertEqual(self.client.delete(detail).status_code, 204)
        self.assertEqual(self.client.get(detail).status_code, 404)

    def test_no_leaks(self):
        self.assertEqual(self.client.get(self.url).data["count"], 0)
        detail = f"{self.url}{self.foreign.pk}/"
        for method in ("get", "patch", "delete"):
            self.assertEqual(getattr(self.client, method)(detail).status_code, 404)

    def test_stage_and_search_are_composable(self):
        Application.objects.create(owner=self.person, **self.data)
        Application.objects.create(
            owner=self.person, **{**self.data, "stage": "applied"}
        )
        res = self.client.get(self.url + "?stage=saved&search=python")
        self.assertEqual(res.data["count"], 1)
        self.assertEqual(res.data["results"][0]["stage"], "saved")
        self.assertEqual(self.client.get(self.url + "?stage=unknown").status_code, 400)

    def test_pagination(self):
        Application.objects.bulk_create(
            [Application(owner=self.person, **self.data) for _ in range(21)]
        )
        res = self.client.get(self.url)
        self.assertEqual(len(res.data["results"]), 20)
        self.assertTrue(res.data["next"])
        self.assertEqual(len(self.client.get(self.url + "?page=2").data["results"]), 1)

    def test_validation(self):
        res = self.client.post(
            self.url, {"role": "", "stage": "unsure", "follow_up": "bad"}, format="json"
        )
        self.assertEqual(res.status_code, 400)
        self.assertEqual(set(res.data), {"stage", "follow_up", "role", "company"})

    def test_session_requires_csrf_on_writes(self):
        client = APIClient(enforce_csrf_checks=True)
        client.force_login(self.person)
        self.assertEqual(client.post(self.url, self.data).status_code, 403)
        client.get("/applications/")
        token = client.cookies["csrftoken"].value
        self.assertEqual(
            client.post(self.url, self.data, HTTP_X_CSRFTOKEN=token).status_code, 201
        )
