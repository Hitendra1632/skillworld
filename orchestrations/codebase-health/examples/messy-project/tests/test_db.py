import unittest
from shop import db

class TestDb(unittest.TestCase):
    def test_find_user(self):
        db.add_user("ann", "ann@example.com")
        self.assertEqual(db.find_user("ann"), [("ann", "ann@example.com")])
    def test_quote_in_name_is_data_not_sql(self):
        db.add_user("o'neil", "o@example.com")
        self.assertEqual(db.find_user("o'neil"), [("o'neil", "o@example.com")])
    def test_injection_returns_nothing(self):
        self.assertEqual(db.find_user("x' OR '1'='1"), [])
