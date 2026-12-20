from unittest import TestCase

from practice.catalog import BY_SKILL, SIZE, TRACKS, exercises, resolve


class CatalogTests(TestCase):
    def test_all_questions_and_keys(self):
        all_items = list(exercises())
        self.assertEqual(SIZE, 1000)
        self.assertEqual(len(all_items), SIZE)
        self.assertEqual(len(BY_SKILL), 40)
        examples = set()
        for item in all_items:
            self.assertRegex(item.key, r"^[a-z0-9-]+-[0-9]{2}$")
            self.assertEqual(resolve(item.key), item)
            q = item.question
            self.assertEqual(q, item.question)
            self.assertTrue(q.check(str(q.answer)))
            self.assertFalse(q.check(str(q.answer + 1)))
            self.assertNotIn((q.prompt, q.example), examples)
            examples.add((q.prompt, q.example))

    def test_tracks(self):
        for track in TRACKS:
            items = list(exercises(track.key))
            self.assertEqual(len(items), track.size)
            self.assertTrue(all(x.track == track for x in items))
            self.assertEqual(len({i.skill.key for i in items[:5]}), 5)

    def test_reject_unknown_or_noncanonical_keys(self):
        for key in (
            "slicing",
            "slicing-00",
            "slicing-1",
            "slicing-26",
            "slicing-٠١",
            "bad-03",
            "",
        ):
            with self.assertRaises(KeyError):
                resolve(key)
