import unittest
from splitter import split_bill


class SplitBillTests(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(split_bill(1200, 4), [300, 300, 300, 300])

    def test_one_person_pays_all(self):
        self.assertEqual(split_bill(999, 1), [999])

    def test_zero_people_rejected(self):
        with self.assertRaises(ValueError):
            split_bill(100, 0)

    def test_shares_add_up_to_total_when_not_divisible(self):
        # Bug report: 10.00 split three ways charged 9.99 in total.
        shares = split_bill(1000, 3)
        self.assertEqual(sum(shares), 1000)
        self.assertEqual(sorted(shares), [333, 333, 334])

    def test_remainder_spread_over_first_people(self):
        self.assertEqual(split_bill(1001, 4), [251, 250, 250, 250])


if __name__ == "__main__":
    unittest.main()
