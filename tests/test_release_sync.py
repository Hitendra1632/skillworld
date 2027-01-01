#!/usr/bin/env python3
"""Tests for scripts/release_sync.py with a made-up release: nothing touches GitHub. Run: python3 tests/test_release_sync.py"""
import contextlib, io, json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import release_sync as R  # noqa: E402


class Sync(unittest.TestCase):
    def setUp(self):
        self.d = tempfile.mkdtemp()
        self.paths = []
        for n, body in (("same.zip", b"a"), ("changed.zip", b"new"), ("added.zip", b"c")):
            p = os.path.join(self.d, n); open(p, "wb").write(body); self.paths.append(p)
        self.remote = [{"id": 1, "name": "same.zip", "digest": R.digest(self.paths[0])}, {"id": 2, "name": "changed.zip", "digest": "sha256:old"},
                       {"id": 3, "name": "gone.zip", "digest": "sha256:x"}]
        self.calls = []

    def fake(self, args):
        self.calls.append(args)
        if args[0] != "api" or "DELETE" in args: return ""
        return json.dumps({"id": 9}) if "tags" in args[1] else json.dumps(self.remote)

    def go(self, *extra):
        with contextlib.redirect_stdout(io.StringIO()): return R.main([*self.paths, *extra], run=self.fake)

    def test_only_changed_files_are_uploaded_and_stale_ones_deleted(self):
        self.go()
        up = [c for c in self.calls if c[0] == "release"]
        self.assertEqual(len(up), 1)
        self.assertEqual([os.path.basename(x) for x in up[0] if x.endswith(".zip")], ["added.zip", "changed.zip"])
        self.assertEqual([c[-1] for c in self.calls if "DELETE" in c], ["repos/Hitendra1632/skillworld/releases/assets/3"])

    def test_nothing_changed_costs_two_calls(self):
        self.remote = [{"id": i, "name": os.path.basename(p), "digest": R.digest(p)} for i, p in enumerate(self.paths)]
        self.go()
        self.assertEqual(len(self.calls), 2)

    def test_dry_run_changes_nothing(self):
        self.go("--dry-run")
        self.assertEqual([c for c in self.calls if c[0] == "release" or "DELETE" in c], [])

    def test_a_half_built_set_does_not_empty_the_release(self):
        self.remote = [{"id": i, "name": f"{i}.zip", "digest": "sha256:x"} for i in range(10)]
        with self.assertRaises(SystemExit): self.go()


    def flaky(self, fails):
        """A GitHub that takes one file, then fails, this many times."""
        def run(args):
            if args[0] == "release" and self.broken < fails:
                self.broken += 1; first = args[3]
                self.remote = [r for r in self.remote if r["name"] != os.path.basename(first)] + [{"id": 50 + self.broken, "name": os.path.basename(first), "digest": R.digest(first)}]
                self.calls.append(args); raise subprocess.CalledProcessError(1, "gh", stderr="HTTP 502")
            return self.fake(args)
        self.broken, self.slept = 0, []
        with contextlib.redirect_stdout(io.StringIO()): return R.main(self.paths, run=run, sleep=self.slept.append)

    def test_a_hiccup_is_tried_again_for_the_missing_files_only(self):
        self.assertEqual(self.flaky(1), 0)
        up = [[os.path.basename(x) for x in c if x.endswith(".zip")] for c in self.calls if c[0] == "release"]
        self.assertEqual(up, [["added.zip", "changed.zip"], ["changed.zip"]])
        self.assertEqual(self.slept, [R.WAITS[0]])
        self.assertEqual(len([c for c in self.calls if "DELETE" in c]), 1)

    def test_it_gives_up_loudly_in_the_end(self):
        self.remote = []; self.paths = self.paths[:1]
        def run(args):
            if args[0] == "release": raise subprocess.CalledProcessError(1, "gh", stderr="HTTP 502")
            return self.fake(args)
        slept = []
        with contextlib.redirect_stdout(io.StringIO()), self.assertRaises(subprocess.CalledProcessError): R.main(self.paths, run=run, sleep=slept.append)
        self.assertEqual(slept, list(R.WAITS))


if __name__ == "__main__":
    unittest.main()
