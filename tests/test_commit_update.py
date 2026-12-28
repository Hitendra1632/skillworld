#!/usr/bin/env python3
"""Tests for the daily run's data check and its push, with throwaway git repos. Run: python3 tests/test_commit_update.py"""
import json, os, re, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check_data, commit_update as CU  # noqa: E402


def write(root, rel, text):
    p = os.path.join(root, rel); os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as f: f.write(text)


def data(root, names, cards=None, excluded=(), said=None):
    skills = [{"repo": "a/b", "path": n, "name": n, "status": "winner", "excluded": "no" if n in excluded else None} for n in names]
    write(root, "data/skills.json", json.dumps(skills, indent=1))
    write(root, "data/skills.csv", "name\n" + "".join(n + "\n" for n in names))
    write(root, "data/summary.json", json.dumps({"skills": len(names) if said is None else said, "winners": len(names)}))
    write(root, "data/cards.json", json.dumps([{"name": n} for n in (names if cards is None else cards)], indent=1))


class Check(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup)

    def test_good_data_passes(self):
        data(self.t.name, ["x", "y"]); self.assertEqual(check_data.problems(self.t.name), [])

    def test_each_sign_of_a_splice_is_caught(self):
        for kw, text in (({"said": 1}, "summary.json says 1"), ({"excluded": ["x"]}, "excluded skill is a winner"),
                         ({"cards": ["x", "x", "y"]}, "card listed twice: x"), ({"cards": ["x"]}, "winner without a card: y")):
            data(self.t.name, ["x", "y"], **kw)
            self.assertTrue(any(text in b for b in check_data.problems(self.t.name)), text)
        data(self.t.name, ["x", "x"], cards=["x"]); self.assertTrue(any("skill listed twice" in b for b in check_data.problems(self.t.name)))
        write(self.t.name, "data/skills.json", "[<<<<<<< HEAD"); self.assertTrue(any("cannot be read" in b for b in check_data.problems(self.t.name)))

    def test_the_repo_itself_is_consistent(self):
        self.assertEqual(check_data.problems(), [])


class Push(unittest.TestCase):
    """origin holds a hand-edited input; build() writes data from it, like the real run."""
    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup)
        self.origin, self.run_, self.other = (os.path.join(t.name, x) for x in ("origin.git", "run", "other"))
        self.git(t.name, "init", "-q", "--bare", self.origin); self.git(self.origin, "symbolic-ref", "HEAD", "refs/heads/main")
        self.git(t.name, "clone", "-q", self.origin, self.other); self.git(self.other, "checkout", "-q", "-B", "main")
        write(self.other, "input.txt", "a b c"); data(self.other, ["old"]); self.commit(self.other, "start")
        self.git(t.name, "clone", "-q", self.origin, self.run_); self.builds = 0

    def git(self, cwd, *a):
        return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *a], cwd=cwd, check=True, capture_output=True, text=True).stdout

    def commit(self, cwd, msg):
        self.git(cwd, "add", "-A"); self.git(cwd, "commit", "-q", "-m", msg); self.git(cwd, "push", "-q", "origin", "HEAD:main")

    def build(self):
        self.builds += 1; data(self.run_, open(os.path.join(self.run_, "input.txt")).read().split())

    def update(self, **kw):
        for k, v in (("user.name", "t"), ("user.email", "t@t")): self.git(self.run_, "config", k, v)
        return CU.update(self.run_, self.build, **kw)

    def names(self):
        return [s["name"] for s in json.loads(self.git(self.origin, "show", "main:data/skills.json"))]

    def test_pushes_when_main_stayed(self):
        self.build(); self.assertEqual(self.update(), "pushed")
        self.assertEqual((self.names(), self.builds), (["a", "b", "c"], 1))
        self.assertEqual(self.update(), "nothing to commit")

    def test_builds_again_when_main_moved_instead_of_merging(self):
        self.build()
        write(self.other, "input.txt", "b c d"); data(self.other, ["b", "z"]); self.commit(self.other, "someone else")
        self.assertEqual(self.update(), "pushed")
        self.assertEqual((self.names(), self.builds), (["b", "c", "d"], 2))
        self.assertIn("someone else", self.git(self.origin, "log", "--format=%s", "main"))

    def test_gives_up_when_main_never_stops_moving(self):
        self.build(); real = self.build
        def busy():
            real(); write(self.other, "note.txt", str(self.builds)); self.commit(self.other, f"busy {self.builds}")
        self.build = busy; write(self.other, "note.txt", "0"); self.commit(self.other, "busy 0")
        with self.assertRaises(CU.Stop): self.update()
        self.assertEqual((self.builds, self.names()), (3, ["old"]))

    def test_bad_data_is_never_pushed(self):
        data(self.run_, ["x", "y"], cards=["x", "x"])
        with self.assertRaisesRegex(CU.Stop, "card listed twice"): self.update()
        self.assertEqual(self.names(), ["old"])

    def test_a_refused_push_does_not_loop(self):
        hook = os.path.join(self.origin, "hooks", "pre-receive"); write(self.origin, "hooks/pre-receive", "#!/bin/sh\nexit 1\n"); os.chmod(hook, 0o755)
        self.build()
        with self.assertRaisesRegex(CU.Stop, "not because main moved"): self.update()
        self.assertEqual(self.builds, 1)


class Workflow(unittest.TestCase):
    def test_runs_queue_start_from_the_latest_main_and_never_merge(self):
        w = open(os.path.join(ROOT, ".github", "workflows", "daily-update.yml"), encoding="utf-8").read()
        self.assertRegex(w, r"concurrency:\n  group: daily-update\n  cancel-in-progress: false")
        self.assertRegex(w, r"actions/checkout@v4\n        with:\n(?:\s*#.*\n)*          ref: main")
        self.assertIn("scripts/commit_update.py", w); self.assertIn("scripts/daily_build.sh", w)
        self.assertIsNone(re.search(r"git (pull|merge|rebase)", w))


if __name__ == "__main__":
    unittest.main()
