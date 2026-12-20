"""Optional browser tests. Run with python manage.py test browser_checks."""

import os
from datetime import timedelta

from django.contrib.staticfiles.testing import StaticLiveServerTestCase
from django.utils import timezone
from playwright.sync_api import expect, sync_playwright


class CampusBrowser(StaticLiveServerTestCase):
    def setUp(self):
        # Shut down Playwright's event loop before Django flushes the database.
        engine = sync_playwright().start()
        self.addCleanup(engine.stop)
        self.browser = engine.chromium.launch(executable_path=os.getenv("CHROMIUM_BIN"))
        self.addCleanup(self.browser.close)
        self.page = self.browser.new_page(viewport={"width": 1280, "height": 900})
        self.addCleanup(self.page.close)
        self.page.set_default_timeout(3500)
        self.page.goto(self.live_server_url + "/")

    def test_student_day(self):
        page = self.page
        page.get_by_role("link", name="Create an account").click()
        page.locator("#id_username").fill("demo_student")
        for n in (1, 2):
            page.locator(f"#id_password{n}").fill("Local-study-session-7912")
        page.get_by_role("button", name="Create account").click()
        expect(page.locator("h1")).to_have_text("Hi, demo_student.")

        page.get_by_role("link", name="Jobs", exact=True).click()
        page.locator("#id_company").fill("Example Labs")
        page.locator("#id_role").fill("Python trainee")
        page.get_by_role("button", name="Save application").click()
        expect(page.locator("article")).to_contain_text("Python trainee")
        page.get_by_text("Browse the API").click()
        expect(page.locator("body")).to_contain_text("Example Labs")
        page.go_back()

        page.get_by_role("link", name="Expenses", exact=True).click()
        page.locator("#id_item").fill("Lunch")
        page.locator("#id_amount").fill("45.20")
        page.locator("#id_category").select_option("food")
        page.get_by_role("button", name="Add expense").click()
        expect(page.locator("body")).to_contain_text("₹45.20 spent")
        with page.expect_download() as download:
            page.get_by_text("Download CSV").click()
        self.assertIn("Lunch", download.value.path().read_text(encoding="utf-8"))

        page.get_by_role("link", name="Cards", exact=True).click()
        for field, value in {
            "topic": "OS",
            "question": "What does CPU mean?",
            "answer": "Central processing unit",
        }.items():
            page.locator("#id_" + field).fill(value)
        page.get_by_role("button", name="Save card").click()
        page.get_by_text("Reveal answer").click()
        page.get_by_role("button", name="I knew it").click()
        expect(page.locator("article")).to_contain_text("No cards due")

        page.get_by_role("link", name="Rooms", exact=True).click()
        tomorrow = timezone.localdate() + timedelta(days=1)
        page.locator("#id_day").fill(tomorrow.isoformat())
        page.get_by_role("button", name="Check availability").click()
        page.get_by_role("button", name="Book North room at 13:00").click()
        expect(page.locator("table")).to_contain_text("Yours")
        page.get_by_role("button", name="Cancel").click()
        expect(page.locator("body")).to_contain_text("No upcoming bookings.")
        page.get_by_role("button", name="Sign out").click()
        expect(page.get_by_role("link", name="Join")).to_be_visible()

    def test_mobile(self):
        page = self.page
        page.set_viewport_size({"width": 360, "height": 800})
        for url in (
            "/",
            "/join/",
            "/login/",
            "/lab/",
            "/lab/cpu/",
            "/lab/pages/",
            "/lab/fragments/",
            "/lab/disk/",
            "/lab/routes/",
        ):
            page.goto(self.live_server_url + url)
            self.assertTrue(
                page.evaluate(
                    "document.documentElement.scrollWidth <= window.innerWidth"
                ),
                url,
            )
        page.get_by_role("link", name="Page replacement").click()
        page.locator("#id_capacity").fill("4")
        page.get_by_role("button", name="Calculate").click()
        expect(page.get_by_role("status")).to_contain_text("10 faults")
