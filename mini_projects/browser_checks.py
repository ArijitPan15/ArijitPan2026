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

    def test_practice_review_on_mobile(self):
        page = self.page
        page.set_viewport_size({"width": 360, "height": 800})

        def fits_screen():
            self.assertTrue(
                page.evaluate(
                    "document.documentElement.scrollWidth <= window.innerWidth"
                ),
                page.url,
            )

        page.get_by_role("link", name="Create an account").click()
        page.locator("#id_username").fill("learner")
        for n in (1, 2):
            page.locator(f"#id_password{n}").fill("Local-study-session-7912")
        page.get_by_role("button", name="Create account").click()
        page.get_by_role("link", name="Practice", exact=True).click()
        expect(page.locator("h1")).to_have_text("Predict the output.")
        fits_screen()
        page.get_by_text("Try the first question").click()
        expect(page.locator(".chip")).to_have_text("slicing-01")
        page.get_by_text("Show hint").click()
        expect(page.locator("details p")).to_be_visible()
        fits_screen()
        page.get_by_label("Your answer").fill("10")
        page.get_by_role("button", name="Check answer").click()
        expect(page.locator("aside")).to_contain_text("Try this again")
        page.get_by_role("button", name="Save for later").click()
        expect(page.locator("aside")).to_contain_text("Their sum is 12.")
        page.get_by_text("All subjects").click()
        page.get_by_role("link", name="Saved (1)").click()
        page.get_by_label("Concept or exercise ID").fill("slicing-01")
        page.get_by_role("button", name="Search").click()
        expect(page.locator(".row .chip").last).to_have_text("Retry")
        fits_screen()
        page.locator("section a").first.click()
        page.get_by_label("Your answer").fill("12")
        page.get_by_role("button", name="Check answer").click()
        expect(page.locator("aside")).to_contain_text("1 of 125 solved")
        page.get_by_text("All subjects").click()
        expect(page.locator(".metrics")).to_contain_text("50%")
        with page.expect_download() as download:
            page.get_by_text("Export progress (CSV)").click()
        self.assertIn(
            ",solved,yes,2,1,", download.value.path().read_text(encoding="utf-8")
        )

    def test_mobile_algorithm_controls(self):
        page = self.page
        page.set_viewport_size({"width": 360, "height": 800})
        for slug in ("vlsm", "bucket", "waits", "tlb", "skyline", "edits"):
            page.goto(self.live_server_url + f"/lab/{slug}/")
            expect(page.get_by_role("status")).to_be_visible()
            self.assertTrue(
                page.evaluate(
                    "document.documentElement.scrollWidth === window.innerWidth"
                ),
                slug,
            )
        page.get_by_label("Target").fill("sitting on a bench")
        page.get_by_role("button", name="Calculate").click()
        slider = page.get_by_label("Trace the path")
        grid = page.get_by_role("region", name="Edit distance matrix")
        expect(slider).to_be_visible()
        self.assertTrue(grid.evaluate("node => node.scrollLeft > 0"))
        slider.press("Home")
        expect(page.locator(".matrix .current")).to_have_text("0")
        self.assertEqual(grid.evaluate("node => node.scrollLeft"), 0)
        slider.press("ArrowRight")
        expect(page.locator(".matrix .current")).to_have_attribute("data-step", "1")
        slider.press("End")
        self.assertTrue(
            grid.evaluate(
                "node => node.querySelector('.current').getBoundingClientRect().right <= node.getBoundingClientRect().right"
            )
        )
        page.get_by_role("link", name="Largest rectangle").click()
        expect(
            page.get_by_role("img", name="Histogram with maximum area 10")
        ).to_be_visible()

    def test_lab_notebook_end_to_end(self):
        page = self.page
        page.get_by_role("link", name="Create an account").click()
        page.locator("#id_username").fill("experimenter")
        for n in (1, 2):
            page.locator(f"#id_password{n}").fill("Local-study-session-7912")
        page.get_by_role("button", name="Create account").click()
        page.get_by_role("link", name="Lab", exact=True).click()
        page.get_by_role("link", name="Page replacement").click()
        for capacity, title in (("3", "Smaller cache"), ("4", "Larger cache")):
            page.get_by_label("Frames", exact=False).fill(capacity)
            page.get_by_role("button", name="Calculate").click()
            page.get_by_text("Save this result", exact=True).click()
            page.get_by_label("Run title").fill(title)
            page.get_by_role("button", name="Save to notebook").click()
            expect(page.get_by_role("article")).to_contain_text(title)
            expect(page.get_by_label("Frames", exact=False)).to_have_value(capacity)
        page.get_by_role("link", name="Notebook", exact=True).click()
        page.get_by_role("article").filter(has_text="Smaller cache").get_by_text(
            "Compare"
        ).click()
        page.get_by_role("button", name="Compare results").click()
        expect(page.get_by_role("row").filter(has_text="Page faults")).to_contain_text(
            "+1"
        )
        page.set_viewport_size({"width": 360, "height": 800})
        self.assertTrue(
            page.evaluate("document.documentElement.scrollWidth === window.innerWidth")
        )
        page.get_by_text("Swap order").click()
        expect(page.get_by_role("row").filter(has_text="Page faults")).to_contain_text(
            "-1"
        )
        page.get_by_role("link", name="Notebook", exact=True).click()
        page.get_by_role("article").first.get_by_text("Remove").click()
        page.get_by_role("button", name="Confirm removal").click()
        expect(page.get_by_role("article")).to_have_count(1)
        page.get_by_text("Browse the notebook API").click()
        expect(page.locator("body")).to_contain_text("Smaller cache")
