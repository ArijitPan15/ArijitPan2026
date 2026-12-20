from unittest import TestCase

from .subnets import describe, split


class SubnetTests(TestCase):
    def test_mid_block(self):
        self.assertEqual(
            describe("192.0.2.73/26"),
            {
                "Network": "192.0.2.64/26",
                "Mask": "255.255.255.192",
                "Broadcast": "192.0.2.127",
                "First host": "192.0.2.65",
                "Last host": "192.0.2.126",
                "Usable addresses": 62,
                "Address role": "host",
            },
        )

    def test_special_addresses(self):
        self.assertEqual(describe("192.0.2.64/26")["Address role"], "network")
        self.assertEqual(describe("192.0.2.127/26")["Address role"], "broadcast")

    def test_point_to_point_and_host(self):
        link = describe("203.0.113.11/31")
        self.assertEqual(
            (link["First host"], link["Last host"], link["Usable addresses"]),
            ("203.0.113.10", "203.0.113.11", 2),
        )
        self.assertEqual(describe("255.255.255.255/32")["Usable addresses"], 1)

    def test_all_ipv4_is_constant_space(self):
        self.assertEqual(describe("0.0.0.0/0")["Usable addresses"], 2**32 - 2)

    def test_split(self):
        self.assertEqual(
            split("192.0.2.73/26", 28), [f"192.0.2.{i}/28" for i in [64, 80, 96, 112]]
        )
        self.assertEqual(split("192.0.2.1/32", 32), ["192.0.2.1/32"])

    def test_invalid(self):
        for address in ("x", "300.0.0.1/24", "192.0.2.1", "::1/64"):
            with self.assertRaises(ValueError):
                describe(address)
        for prefix in (5, 33):
            with self.assertRaises(ValueError):
                split("192.0.2.1/24", prefix)
        with self.assertRaises(ValueError):
            split("0.0.0.0/0", 32)
