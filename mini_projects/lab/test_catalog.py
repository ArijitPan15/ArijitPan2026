import json

from django.test import SimpleTestCase

from .catalog import TOOLS, evaluate


class CatalogTest(SimpleTestCase):
    def test_every_preset_round_trips_without_a_database(self):
        for key in TOOLS:
            with self.subTest(tool=key):
                preset = evaluate(key)
                self.assertFalse(preset.form.errors)
                data = json.loads(json.dumps(preset.inputs))
                replay = evaluate(key, data)
                self.assertEqual(replay.summary, preset.summary)
                self.assertEqual(replay.tables, preset.tables)

    def test_does_not_save_extraneous_data_or_fill_optional_fields(self):
        run = evaluate("subnets", {"cidr": "192.0.2.1/32", "owner": "untrusted"})
        self.assertEqual(run.inputs, {"cidr": "192.0.2.1/32", "prefix": ""})
        self.assertEqual(evaluate(run.slug, run.inputs).tables, run.tables)

    def test_zero_and_checkbox(self):
        zero = evaluate("subnets", {"cidr": "0.0.0.0/0", "prefix": "0"})
        self.assertEqual(zero.inputs["prefix"], "0")
        run = evaluate(
            "fragments",
            {"total": "100", "header": "20", "mtu": "128", "dont_fragment": "on"},
        )
        self.assertTrue(
            evaluate(run.slug, run.inputs).form.cleaned_data["dont_fragment"]
        )
        self.assertFalse(
            evaluate("fragments", evaluate("fragments").inputs).form.cleaned_data[
                "dont_fragment"
            ]
        )

    def test_failed_runs_cannot_be_saved(self):
        for data in ({}, {"capacity": 10, "sequence": "1 x", "policy": "lru"}):
            run = evaluate("pages", data)
            self.assertTrue(run.form.errors)
            with self.assertRaises(ValueError):
                _ = run.inputs


class LabNavigationTest(SimpleTestCase):
    def test_grouped_links_match_available_experiments(self):
        response = self.client.get("/lab/edits/")
        self.assertContains(response, 'aria-current="page"', count=1)
        for key, form in TOOLS.items():
            self.assertContains(response, form.name)
            self.assertContains(response, f'href="/lab/{key}/"')
