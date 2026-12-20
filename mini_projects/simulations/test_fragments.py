from unittest import TestCase

from .fragments import fragment


class FragmentTest(TestCase):
    def test_3000_byte_example(self):
        rows = fragment(3000, 500)
        self.assertEqual([r.offset for r in rows], [0, 60, 120, 180, 240, 300, 360])
        self.assertEqual([r.size for r in rows], [500] * 6 + [120])

    def test_exact_fit_and_header_only(self):
        self.assertEqual(fragment(1500, 1500, dont_fragment=True)[0].payload, 1480)
        self.assertEqual(fragment(20, 20)[0].payload, 0)

    def test_short_final_fragment_can_use_unaligned_space(self):
        self.assertEqual([f.payload for f in fragment(39, 31)], [8, 11])

    def test_fragmentation_forbidden(self):
        with self.assertRaises(ValueError):
            fragment(1501, 1500, dont_fragment=True)

    def test_bad_sizes(self):
        for args in (
            (10, 60),
            (30, 27),
            (100, 90, 21),
            (65536, 1500),
            (100, 17),
            (100, 200, 64),
        ):
            with self.assertRaises(ValueError):
                fragment(*args)

    def test_reassembly_and_alignment(self):
        for header in (20, 24, 60):
            for mtu in [header + 8, header + 17, 300, 1500]:
                for total in [header, header + 1, mtu, mtu + 1, 3011, 65535]:
                    rows = fragment(total, mtu, header)
                    self.assertEqual(sum(p.payload for p in rows), total - header)
                    self.assertFalse(rows[-1].more)
                    self.assertTrue(
                        all(p.size <= mtu and p.offset * 8 == p.start for p in rows)
                    )
                    for a, b in zip(rows, rows[1:]):
                        self.assertTrue(a.more)
                        self.assertEqual(a.start + a.payload, b.start)
