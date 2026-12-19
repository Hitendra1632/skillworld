#!/usr/bin/env python3
"""Tests for Skill Scout: matcher accuracy, context size budget, and installer refusals.

Run:  python3 tests/test_scout.py        (needs scout/index/scout-index.json: python3 scripts/scout_index.py)
"""
import hashlib, io, json, os, subprocess, sys, tempfile, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scout", "scripts"))
import find, install  # noqa: E402

INDEX = os.path.join(ROOT, "scout", "index", "scout-index.json")
CASES = json.load(open(os.path.join(ROOT, "tests", "scout_cases.json")))["cases"]


class Matching(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.data, cls.docs = find.load(INDEX)
        cls.names = {e["name"] for e in cls.data["entries"]}

    def test_expected_names_exist(self):
        missing = {n for c in CASES if c["expect"] for n in c["expect"]} - self.names
        self.assertFalse(missing, f"expected names not in the index: {missing}")

    def test_accuracy(self):
        pos = [c for c in CASES if c["expect"]]; neg = [c for c in CASES if not c["expect"]]
        wrong, noisy = [], []
        for c in pos:
            m = find.find(c["task"], self.docs)
            if not (m and m["name"] in c["expect"] and m["confidence"] >= 0.6): wrong.append((c["task"], m and m["name"], m and m["confidence"]))
        for c in neg:
            m = find.find(c["task"], self.docs)
            if m and m["confidence"] >= 0.6: noisy.append((c["task"], m["name"]))
        top1 = 1 - len(wrong) / len(pos); silent = 1 - len(noisy) / len(neg)
        print(f"\ntop-1 on positives: {top1:.0%} ({len(pos) - len(wrong)}/{len(pos)}); silent on negatives: {silent:.0%} ({len(neg) - len(noisy)}/{len(neg)})")
        for w in wrong: print("  MISS", w)
        for n in noisy: print("  NOISE", n)
        self.assertGreaterEqual(top1, 0.85)
        self.assertGreaterEqual(silent, 0.95)

    def test_at_most_one_small_result(self):
        out = subprocess.run([sys.executable, os.path.join(ROOT, "scout", "scripts", "find.py"), "make a pitch deck"], capture_output=True, text=True,
                             env={**os.environ, "SCOUT_INDEX": INDEX}).stdout
        self.assertLess(len(out), 1200); self.assertIn("match", json.loads(out))


class Budget(unittest.TestCase):
    def test_context_budget(self):
        # Everything Scout can read into a conversation: SKILL.md plus one find.py result. The index is never read directly.
        skill = os.path.getsize(os.path.join(ROOT, "scout", "SKILL.md"))
        self.assertLess(skill + 1200, 8 * 1024, f"SKILL.md is {skill} bytes")
        self.assertIn("Never open or read", open(os.path.join(ROOT, "scout", "SKILL.md")).read())


def zip_bytes(files):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, c in files.items(): z.writestr(n, c)
    return b.getvalue()


class InstallRefusals(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.site = os.path.join(self.tmp, "site"); os.makedirs(os.path.join(self.site, "downloads"))
        self.dest = os.path.join(self.tmp, "skills"); self.sums = []
        self.index = os.path.join(self.tmp, "index.json")
        os.environ["SCOUT_INDEX"] = self.index; os.environ["SKILLWORLD_BASE"] = "file://" + self.site
        install.INDEX = self.index

    def add(self, name, blob, tamper=False):
        open(os.path.join(self.site, "downloads", name + ".zip"), "wb").write(blob + (b"x" if tamper else b""))
        self.sums.append(f"{hashlib.sha256(blob).hexdigest()}  {name}.zip")
        open(os.path.join(self.site, "downloads", "checksums.txt"), "w").write("\n".join(self.sums) + "\n")

    def write_index(self, names):
        json.dump({"base": "file://" + self.site, "entries": [{"name": n, "kind": "skill", "one_liner": "x", "who_its_for": "x", "needs": [], "author": "a", "license": "MIT",
                                                                  "slug": n, "triggers": [n]} for n in names]}, open(self.index, "w"))

    def run_install(self, name, *extra):
        return install.main([name, "--yes", "--dest", self.dest, *extra])

    def test_good_install_and_no_overwrite(self):
        self.add("good", zip_bytes({"good/SKILL.md": "---\nname: good\n---\n"})); self.write_index(["good"])
        self.assertEqual(self.run_install("good"), 0)
        self.assertTrue(os.path.exists(os.path.join(self.dest, "good", "SKILL.md")))
        open(os.path.join(self.dest, "good", "mine.txt"), "w").write("keep")
        self.assertEqual(self.run_install("good"), 0)                       # skipped, not overwritten
        self.assertTrue(os.path.exists(os.path.join(self.dest, "good", "mine.txt")))
        self.assertEqual(self.run_install("good", "--force"), 0)
        self.assertFalse(os.path.exists(os.path.join(self.dest, "good", "mine.txt")))

    def test_checksum_mismatch(self):
        self.add("bad", zip_bytes({"bad/SKILL.md": "x"}), tamper=True); self.write_index(["bad"])
        self.assertEqual(self.run_install("bad"), 1); self.assertFalse(os.path.exists(os.path.join(self.dest, "bad")))

    def test_not_in_index_is_refused(self):
        self.add("excluded", zip_bytes({"excluded/SKILL.md": "x"})); self.write_index(["other"])
        self.assertEqual(self.run_install("excluded"), 1); self.assertFalse(os.path.exists(os.path.join(self.dest, "excluded")))

    def test_path_traversal(self):
        self.add("evil", zip_bytes({"evil/SKILL.md": "x", "evil/../../outside.txt": "pwned"})); self.write_index(["evil"])
        self.assertEqual(self.run_install("evil"), 1)
        self.assertFalse(os.path.exists(os.path.join(self.tmp, "outside.txt"))); self.assertFalse(os.path.exists(os.path.join(self.dest, "evil")))

    def test_needs_yes(self):
        self.add("ask", zip_bytes({"ask/SKILL.md": "x"})); self.write_index(["ask"])
        self.assertEqual(install.main(["ask", "--dest", self.dest]), 2); self.assertFalse(os.path.exists(os.path.join(self.dest, "ask")))


if __name__ == "__main__":
    unittest.main(verbosity=1)
