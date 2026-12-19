import unittest, tempfile, os, io, contextlib
from datetime import date
from pantry.store import Store
from pantry import cli

class TestSlice2(unittest.TestCase):
    def setUp(self):
        self.path = os.path.join(tempfile.mkdtemp(), "p.json")
        self.s = Store(self.path)
        self.s.add("milk", date(2027, 1, 3))
        self.s.add("rice", date(2027, 5, 1))
        self.s.add("old", date(2026, 12, 30))

    def test_expiring_within_days_includes_expired(self):
        names = [i["name"] for i in self.s.expiring(7, today=date(2027, 1, 1))]
        self.assertEqual(names, ["old", "milk"])

    def test_cli_expiring_prints_lines(self):
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cli.main(["--file", self.path, "expiring", "--days", "7", "--today", "2027-01-01"])
        self.assertEqual(code, 0)
        self.assertIn("milk", out.getvalue())
        self.assertNotIn("rice", out.getvalue())
