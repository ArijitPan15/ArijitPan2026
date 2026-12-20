from django.contrib.auth import get_user_model
from django.test import TestCase

from applications.models import Application
from practice.engine import VARIANTS
from practice.topics import django as problems


class DjangoExamples(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.me = get_user_model().objects.create_user("practice-me")
        cls.other = get_user_model().objects.create_user("practice-other")

    def test_querysets(self):
        Application.objects.bulk_create(
            [
                Application(
                    pk=i,
                    owner=self.me,
                    company="Example",
                    role="Dev",
                    stage="saved" if i % 2 else "applied",
                )
                for i in range(1, 51)
            ]
        )
        jobs = Application.objects.all()
        for n in range(1, VARIANTS + 1):
            high = n + 4 + n % 9
            self.assertEqual(
                jobs.filter(pk__range=(n, high), stage="applied").count(),
                problems.filtered.item(n).answer,
            )
            self.assertEqual(
                jobs.exclude(pk__lte=n, stage="applied").count(),
                problems.excluded.item(n).answer,
            )
            selected = jobs.order_by("-pk").values_list("pk", flat=True)[
                n : n + 3 + n % 4
            ]
            self.assertEqual(selected[0], problems.sliced.item(n).answer)

    def test_real_pagination(self):
        self.client.force_login(self.me)

        def add(owner, stage, count):
            Application.objects.bulk_create(
                [
                    Application(owner=owner, role="Dev", company="Example", stage=stage)
                    for _ in range(count)
                ]
            )

        add(self.other, "saved", 17)
        add(self.me, "applied", 9)
        add(self.me, "saved", 20)
        for n in range(1, VARIANTS + 1):
            add(self.me, "saved", 2)
            page = (20 + 2 * n + 19) // 20
            res = self.client.get("/api/jobs/", {"stage": "saved", "page": page})
            self.assertEqual(res.status_code, 200)
            self.assertEqual(len(res.json()["results"]), problems.page.item(n).answer)

    def test_real_serializer_responses(self):
        self.client.force_login(self.me)
        for n in range(1, VARIANTS + 1):
            res = self.client.post(
                "/api/jobs/",
                {"company": "Example", "role": "A" * (107 + n), "stage": "saved"},
                content_type="application/json",
            )
            self.assertEqual(res.status_code, problems.status.item(n).answer)
