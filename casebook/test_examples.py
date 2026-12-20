"""Check one calculation per chapter against a separate calculation or invariant."""

import unittest

from casebook import lab


def answer(key, extended=False):
    folder, prompt = lab.locate(key)
    return lab.execute(lab.fixture(folder, extended), prompt.solution)[1]


class Examples(unittest.TestCase):
    def test_reply_delay(self):
        self.assertEqual(answer("01/03"), [(6,)])  # 26 - 24 = 2

    def test_paid_items(self):
        self.assertEqual(answer("02/04"), [(2*80 + 150 + 2*140 + 60 + 3*60 + 90,)])

    def test_unreturned_books(self):
        self.assertEqual(dict(answer("03/08"))["Di"], 2 * (2 + 15 + 7))

    def test_even_median(self):
        self.assertEqual(answer("04/19", True), [((90 + 110) / 2,)])

    def test_retakes(self):
        self.assertEqual(answer("05/16"), [(3,)])  # 91 then 78

    def test_warehouse_value(self):
        self.assertEqual(answer("06/07"), [(20*5 + 5*80 + 11*20,)])

    def test_transit_peak(self):
        self.assertEqual(answer("07/24", True), [(3,)])  # B, C and A at minute 721

    def test_delivery_promises(self):
        self.assertEqual(dict(answer("08/11", True)), {2: 40 - 36, 3: 45 - 24})

    def test_night_of_checkout(self):
        self.assertEqual(answer("09/19", True), [(100 * 3/5,)])

    def test_quick_skips(self):
        self.assertEqual(answer("10/14"), [(100 * 2/10,)])

    def test_rollbacks_excluded(self):
        self.assertEqual(answer("11/05"), [(round(100 * 2/6, 2),)])

    def test_application_denominator(self):
        self.assertEqual(dict(answer("12/12"))["web"], round(100/3, 1))

    def test_weekends(self):
        self.assertEqual(answer("13/23"), [(3,)])  # Jan 12, Dec 1 and Mar 1

    def test_reporting_depth(self):
        self.assertEqual(answer("14/23"), [(3,)])  # Maya, Kai, Mia, Lila

    def test_league_points(self):
        # Five decisive matches and three draws.
        self.assertEqual(sum(dict(answer("15/17")).values()), 5*3 + 3*2)

    def test_rainfall_gap(self):
        bay = [(a, b) for site, a, b in answer("16/21", True) if site == "Bay"]
        self.assertCountEqual(bay, [(0, 1), (5, 6)])

    def test_combined_shopping(self):
        self.assertEqual(dict(answer("17/13", True)), {
            "Milk": 300 - 200, "Peas": 150 + 60 - 120, "Beans": 200 + 150 + 220 - 400,
        })

    def test_all_free_seats_covered(self):
        self.assertEqual(sum(n for _, _, n in answer("18/20")), 3 + 4)

    def test_monthly_changes_telescope(self):
        self.assertEqual(sum(dict(answer("19/21")).values()), 230 + 250 + 120)

    def test_conversion_gap(self):
        self.assertEqual(answer("20/21"), [(100 * (2/4 - 1/4),)])

    def test_open_age(self):
        self.assertEqual(dict(answer("21/14"))["api"], 30 - 4)

    def test_deduplicate_faults(self):
        self.assertEqual(dict(answer("22/20"))["L1"], 100 * (125-2)/125)

    def test_retries_are_one_task(self):
        self.assertEqual(answer("23/20"), [(round(100 * 3/7, 2),)])

    def test_effective_prices(self):
        self.assertEqual(dict(answer("24/16"))["X"], 2*50 + 4*55 + 2*45)


if __name__ == "__main__":
    unittest.main()
