import unittest
from stock import restock_alerts


class RestockTests(unittest.TestCase):
    def test_flags_items_below_threshold(self):
        items = [{"name": "tape", "qty": 2}, {"name": "pens", "qty": 40}]
        self.assertEqual(restock_alerts(items, 5), ["tape"])

    def test_ignores_items_with_no_count(self):
        self.assertEqual(restock_alerts([{"name": "ink", "qty": None}], 5), [])

    def test_no_duplicate_names(self):
        items = [{"name": "tape", "qty": 1}, {"name": "tape", "qty": 2}]
        self.assertEqual(restock_alerts(items, 5), ["tape"])

    def test_item_exactly_at_threshold_is_flagged(self):
        self.assertEqual(restock_alerts([{"name": "tape", "qty": 5}], 5), ["tape"])


if __name__ == "__main__":
    unittest.main()
