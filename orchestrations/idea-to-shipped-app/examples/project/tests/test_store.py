import unittest, tempfile, os
from datetime import date
from pantry.store import Store

class TestSlice1(unittest.TestCase):
    def setUp(self):
        self.path = os.path.join(tempfile.mkdtemp(), "p.json")
        self.s = Store(self.path)

    def test_add_and_list_sorted_by_expiry(self):
        self.s.add("rice", date(2027, 5, 1))
        self.s.add("milk", date(2027, 1, 3))
        self.assertEqual([i["name"] for i in self.s.list()], ["milk", "rice"])

    def test_persists_between_instances(self):
        self.s.add("tea", date(2027, 2, 2))
        self.assertEqual(Store(self.path).list()[0]["name"], "tea")

    def test_empty_name_rejected(self):
        with self.assertRaises(ValueError):
            self.s.add("  ", date(2027, 1, 1))
