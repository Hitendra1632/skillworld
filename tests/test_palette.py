#!/usr/bin/env python3
"""Tests for the three-colour contrast check. Run: python3 tests/test_palette.py"""
import contextlib, io, json, os, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "autopilots", "_palette"))
sys.dont_write_bytecode = True
import check_palette as P  # noqa: E402

GOOD = {"base": "#ffffff", "surface": "#ffffff", "ink": "#000000", "muted": "#555555", "support": "#123b5c", "accent": "#a3300f",
        "accent_ink": "#ffffff", "accent_text": "#a3300f", "field": "#767676", "focus": "#a3300f"}
DARK = {"base": "#000000", "surface": "#101010", "ink": "#ffffff", "muted": "#bbbbbb", "support": "#9cc7ee", "accent": "#ff9a7a",
        "accent_ink": "#000000", "accent_text": "#ff9a7a", "field": "#8a8a8a", "focus": "#ff9a7a"}


class Palette(unittest.TestCase):
    def test_known_ratios(self):
        self.assertAlmostEqual(P.ratio("#000000", "#ffffff"), 21.0, places=2)
        self.assertAlmostEqual(P.ratio("#767676", "#ffffff"), 4.54, places=2)

    def run_on(self, light):
        with tempfile.NamedTemporaryFile("w", suffix=".json", delete=False) as f: json.dump({"light": light, "dark": DARK}, f)
        with contextlib.redirect_stdout(io.StringIO()): return P.main([f.name])

    def test_good_passes_and_bad_fails(self):
        self.assertEqual(self.run_on(GOOD), 0)
        self.assertEqual(self.run_on(dict(GOOD, muted="#cccccc")), 1)

    def test_a_missing_or_odd_value_is_an_error(self):
        self.assertEqual(self.run_on(dict(GOOD, ink="black")), 2)


if __name__ == "__main__":
    unittest.main()
