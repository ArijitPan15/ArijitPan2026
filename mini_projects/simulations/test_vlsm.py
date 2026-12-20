import unittest
from ipaddress import IPv4Network
from random import Random

from .vlsm import SAMPLE, plan


class VlsmTests(unittest.TestCase):
    def test_largest_first_and_remainder(self):
        blocks, free = plan("192.0.2.0/24", SAMPLE)
        self.assertEqual(
            [b.name for b in blocks], ["Hostel", "Lab", "Library", "Office"]
        )
        self.assertEqual([b.spare for b in blocks], [26, 12, 2, 2])
        self.assertEqual(
            (str(blocks[2].first), str(blocks[2].last)), ("192.0.2.193", "192.0.2.222")
        )
        self.assertEqual(free, [IPv4Network("192.0.2.240/28")])

    def test_equal_size_tie_and_high_address(self):
        blocks, free = plan("255.255.255.248/29", "B 1\nA 2")
        self.assertEqual([b.name for b in blocks], ["B", "A"])
        self.assertEqual(free, [])
        self.assertEqual(str(blocks[-1].last), "255.255.255.254")

    def test_never_enumerates_every_host(self):
        blocks, free = plan("0.0.0.0/0", "A 4294967294")
        self.assertEqual(blocks[0].network.prefixlen, 0)
        self.assertFalse(free)

    def test_minimal_nonoverlapping_exact_cover(self):
        rng = Random(204)
        for _ in range(50):
            parent = IPv4Network("10.0.0.0/16")
            blocks, free = plan(
                str(parent), "\n".join(f"L{i} {rng.randint(1, 300)}" for i in range(12))
            )
            for b in blocks:
                self.assertGreaterEqual(b.spare, 0)
                self.assertLess(b.network.num_addresses // 2, b.requested + 2)
            cursor = int(parent.network_address)
            for subnet in [b.network for b in blocks] + free:
                self.assertEqual(int(subnet.network_address), cursor)
                cursor += subnet.num_addresses
            self.assertEqual(cursor, int(parent.broadcast_address) + 1)

    def test_invalid_or_oversubscribed(self):
        for network, request in [
            ("192.0.2.1/24", "A 4"),
            ("192.0.2.0", "A 4"),
            ("192.0.2.0/30", "A 3"),
            ("0.0.0.0/0", "A 4294967295"),
        ]:
            with self.assertRaises(ValueError):
                plan(network, request)
        for request in (
            "",
            "A 0",
            "A 3\na 2",
            "A one",
            "A 1 extra",
            "\n".join(f"L{i} 1" for i in range(65)),
        ):
            with self.assertRaises(ValueError):
                plan("192.0.2.0/24", request)
