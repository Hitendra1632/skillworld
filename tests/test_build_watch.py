#!/usr/bin/env python3
"""The build monitor must see every kind of build file. Run: python3 tests/test_build_watch.py"""
import contextlib, io, os, sys, tempfile, unittest

sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "scripts"))
import build_watch as B  # noqa: E402


class BuildWatch(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory(); self.old = B.ROOT, B.STATE
        B.ROOT = self.tmp.name; B.STATE = os.path.join(B.ROOT, "state.json")

    def tearDown(self):
        B.ROOT, B.STATE = self.old; self.tmp.cleanup()

    def put(self, name, text):
        with open(os.path.join(B.ROOT, name), "w") as f: f.write(text)

    def run_it(self, *a):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()): code = B.main(list(a))
        return code, out.getvalue().split("\n")[:-1]

    def test_every_name_pattern_is_seen_once(self):
        for i, n in enumerate(("build.md", "build-new-thing.md", "BUILD-PLAN-3.md", "README.md", "rebuild-x.md")): self.put(n, str(i))
        self.assertEqual(self.run_it()[1], ["BUILD-PLAN-3.md", "build-new-thing.md", "build.md"])

    def test_done_covers_copies_until_the_file_changes(self):
        self.put("build-a.md", "same"); self.put("BUILD-PLAN-9.md", "same")
        self.assertEqual(self.run_it("--done", "BUILD-PLAN-9.md")[0], 0)
        self.assertEqual(self.run_it()[1], [])
        self.put("build-a.md", "changed")
        self.assertEqual(self.run_it()[1], ["build-a.md"])

    def test_waiting_is_quiet_until_the_file_changes(self):
        self.put("build-a.md", "ask first"); self.run_it("--wait", "build-a.md")
        self.assertEqual(self.run_it()[1], [])
        self.assertEqual(self.run_it("--all")[1], ["waiting  build-a.md"])
        self.put("build-a.md", "yes, go on")
        self.assertEqual(self.run_it()[1], ["build-a.md"])

    def test_unknown_file_is_refused(self):
        self.assertEqual(self.run_it("--done", "README.md")[0], 1)


if __name__ == "__main__":
    unittest.main()
