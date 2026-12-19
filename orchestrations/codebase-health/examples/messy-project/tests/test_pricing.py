import unittest
from shop.pricing import total, total_with_tax

ITEMS = [{"price": 60, "qty": 2}]   # 120 -> 10% off = 108

class TestPricing(unittest.TestCase):
    def test_discount_over_100(self):
        self.assertEqual(total(ITEMS), 108.0)
    def test_small_basket_no_discount(self):
        self.assertEqual(total([{"price": 10, "qty": 2}]), 20.0)
    def test_coupon_applies_each_call(self):
        # BUG today: shared default list leaks "SAVE5" state between calls
        self.assertEqual(total(ITEMS, ["SAVE5"]), 103.0)
        self.assertEqual(total(ITEMS), 108.0)
    def test_default_list_not_mutated(self):
        total(ITEMS); total(ITEMS)
        from shop import pricing
        self.assertIsNone(pricing.total.__defaults__[0])
    def test_tax_matches_total(self):
        self.assertEqual(total_with_tax(ITEMS), round(total(ITEMS) * 1.2, 2))
        self.assertEqual(total_with_tax(ITEMS, ["SAVE5"]), round(total(ITEMS, ["SAVE5"]) * 1.2, 2))
