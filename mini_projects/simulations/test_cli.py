"""Run as a learner with no site-packages, even on a machine with Django installed."""

import subprocess
import sys
import unittest
from pathlib import Path

from .__main__ import PRESETS


class LabCommandTests(unittest.TestCase):
    def command(self, *args, expected=0):
        result = subprocess.run(
            [sys.executable, "-X", "utf8", "-S", "-m", "simulations", *args],
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True,
            encoding="utf-8",
            timeout=10,
        )
        self.assertEqual(result.returncode, expected, result.stderr)
        return result.stdout

    def test_listing_and_presets(self):
        expected = {
            "subnets": "192.0.2.112/28",
            "fragments": "2880",
            "routes": "Selected 192.0.2.64",
            "vlsm": "192.0.2.240/28",
            "bucket": "Bytes admitted 2050",
            "cpu": "turnaround",
            "pages": "Page faults 9",
            "disk": "Total movement 331",
            "tlb": "TLB hit",
            "waits": "P1 -> P2 -> P3 -> P1",
            "edits": "Minimum edits 3",
            "skyline": "Largest area 10",
        }
        self.assertEqual(set(expected), set(PRESETS))
        listing = self.command()
        for name, marker in expected.items():
            with self.subTest(name=name):
                self.assertIn(name, listing)
                self.assertIn(marker, self.command(name))

    def test_override_and_error(self):
        self.assertIn("Page faults 10", self.command("pages", "fifo", "4"))
        self.assertIn("Minimum edits 1", self.command("edits", "cat", "cats"))
        self.assertIn("Bytes admitted 0", self.command("bucket", "--packet", "0 1001"))
        self.command("skyline", "-1", expected=2)
        self.command("unknown", expected=2)
