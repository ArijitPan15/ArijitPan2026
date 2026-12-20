import unittest
from random import Random

from .tlb import translate


class TranslationTests(unittest.TestCase):
    def test_hit_refreshes_recency_and_fault_does_not_replace(self):
        rows = translate()
        self.assertEqual(rows[1].physical, 1025)
        self.assertEqual(rows[2].source, "TLB hit")
        self.assertEqual(rows[2].cache, (1, 0))
        self.assertEqual(rows[3].cache, rows[2].cache)
        self.assertIsNone(rows[3].physical)
        self.assertEqual(rows[4].evicted, 1)
        self.assertEqual(rows[-1].physical, 0)

    def test_disabled_tlb_and_alias_frames(self):
        rows = translate("0 0 -", "0,7,8,16,0", 8, 0)
        self.assertEqual([r.physical for r in rows], [0, 7, 0, None, 0])
        self.assertTrue(all(not r.cache and r.source != "TLB hit" for r in rows))

    def test_cache_never_changes_translated_address(self):
        rng = Random(803)
        sequence = " ".join(str(rng.randrange(80)) for _ in range(300))
        frames = [4, 1, 0, None, 17]
        for capacity in (0, 1, 3, 32):
            last = []
            for row in translate("4 1 0 - 17", sequence, 16, capacity):
                frame = frames[row.address // 16]
                self.assertEqual(
                    row.physical,
                    None if frame is None else frame * 16 + row.address % 16,
                )
                self.assertEqual(row.source == "TLB hit", row.page in last)
                if frame is not None and capacity:
                    last = [v for v in last if v != row.page] + [row.page]
                    last = last[-capacity:]
                self.assertEqual(row.cache, tuple(last))

    def test_bad_addresses_and_parameters(self):
        for table, address, size, slots in [
            ("0", "8", 8, 1),
            ("-3", "0", 1, 1),
            ("1", "-1", 1, 2),
            ("", "0", 8, 1),
            ("0", "", 8, 1),
            ("1", "0", 12, 2),
            ("1", "0", 8, -1),
            ("1", "1 " * 501, 8, 1),
        ]:
            with self.assertRaises(ValueError):
                translate(table, address, size, slots)
