from math import ceil
from unittest import TestCase

from practice.engine import VARIANTS
from practice.topics import networks as net


class NetworkQuestions(TestCase):
    def test_mask_and_hosts(self):
        for n in range(1, VARIANTS + 1):
            mask = (255 << (6 - n % 5)) & 255
            self.assertEqual(net.boundary.item(n).answer, (7 * n + 12) & mask)
            self.assertEqual(
                net.remaining.item(n).answer, 512 // (2 ** (n % 5)) - 2 - (n + 3)
            )
            self.assertGreaterEqual(net.remaining.item(n).answer, 0)

    def test_closed_form_alignment(self):
        for n in range(1, VARIANTS + 1):
            length, mtu, header = net.datagram(n)
            aligned = (mtu - header) // 8 * 8
            nonfinal = ceil((length - mtu) / aligned)
            self.assertEqual(net.count.item(n).answer, nonfinal + 1)
            self.assertEqual(net.offset.item(n).answer, nonfinal * aligned // 8)

    def test_metric_by_range(self):
        for n in range(1, VARIANTS + 1):
            last = n * 39 % 256
            expected = 17 if last < 128 else 55 if last < 192 else 3
            self.assertEqual(net.route.item(n).answer, n + expected)
