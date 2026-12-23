#!/usr/bin/env python3
"""Tests for installing Native skills: the zip, the --native install, and reinstalls that keep the person's changes.

Everything runs in a temporary HOME against a local folder served as file://. A stand-in merge.py is used, so these tests
check the installers only (the real merge is tested in tests/test_native.py).

Run: python3 tests/test_native_install.py
"""
import contextlib, hashlib, io, json, os, shutil, subprocess, sys, tempfile, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.path.insert(0, os.path.join(ROOT, "scout", "scripts"))
import package  # noqa: E402
import install  # noqa: E402

MERGE = '''def merge(upstream_text, overlay_text, slug, source_hash):
    conflicts = [1] if "GONE" in overlay_text else []
    extra = "MINE\\n" if "native:change" in overlay_text else ""
    return upstream_text + extra, conflicts
'''
REVIEW = "def safe_overlay(overlay_text, upstream_text):\n    return overlay_text, {}\n"
OVERLAY = "<!-- native:change id=a op=note rule=r -->\n**Note**: mine\n"


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f: f.write(text)


def read(path):
    with open(path) as f: return f.read()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp, True)
        self.home = os.path.join(self.tmp, "home"); os.makedirs(self.home)
        self.skills = os.path.join(self.home, ".claude", "skills")
        self.web = os.path.join(self.tmp, "web"); self.sums = {}
        self.old_env = dict(os.environ); self.addCleanup(self.restore_env)
        os.environ.update(HOME=self.home, SKILLWORLD_BASE="file://" + self.web)
        src = os.path.join(self.tmp, "native")
        write(os.path.join(src, "native.py"), "import sys\nprint('native', *sys.argv[1:])\n")
        write(os.path.join(src, "merge.py"), MERGE)
        write(os.path.join(src, "review.py"), REVIEW)
        write(os.path.join(src, "skill", "SKILL.md"), "---\nname: skillworld-native\n---\n")
        write(os.path.join(src, "skill", "README.md"), "readme\n")
        os.makedirs(os.path.join(self.web, "downloads"))
        info, errs = package.build_native(src, os.path.join(self.web, "downloads", "native.zip"))
        self.assertEqual(errs, [])
        self.sums["native.zip"] = info["sha256"]
        self.publish("demo", "v1\n")

    def restore_env(self):
        os.environ.clear(); os.environ.update(self.old_env)

    def publish(self, name, body):
        path = os.path.join(self.web, "downloads", name + ".zip")
        with zipfile.ZipFile(path, "w") as z:
            z.writestr(name + "/SKILL.md", body); z.writestr(name + "/scripts/x.txt", body)
        with open(path, "rb") as f: self.sums[name + ".zip"] = hashlib.sha256(f.read()).hexdigest()
        write(os.path.join(self.web, "downloads", "checksums.txt"), "".join(f"{h}  {n}\n" for n, h in self.sums.items()))

    def tailor(self, name, overlay=OVERLAY):
        write(os.path.join(self.skills, name, ".native", "overlay.md"), overlay)
        write(os.path.join(self.skills, name, ".native", "history.jsonl"), "{}\n")
        write(os.path.join(self.skills, name, "SKILL.md"), "v1\nMINE\n")

    def check_kept(self, overlay=OVERLAY):
        d = os.path.join(self.skills, "demo")
        self.assertEqual(read(os.path.join(d, ".native", "overlay.md")), overlay)
        self.assertEqual(read(os.path.join(d, ".native", "history.jsonl")), "{}\n")
        self.assertEqual(read(os.path.join(d, ".native", "upstream", "SKILL.md")), "v2\n")
        self.assertEqual(json.loads(read(os.path.join(d, ".native", "upstream.json")))["source_hash"], hashlib.sha256(b"v2\n").hexdigest())
        self.assertEqual(read(os.path.join(d, "scripts", "x.txt")), "v2\n")


@unittest.skipIf(os.name == "nt", "bash installer")
class Shell(Base):
    def sh(self, *args):
        with open(os.path.join(ROOT, "site_src", "install.sh"), "rb") as f:   # piped, like curl | bash
            p = subprocess.run(["bash", "-s", "--", *args], stdin=f, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, cwd=self.tmp)
        out = p.stdout.decode()
        self.assertEqual(p.returncode, 0, out)
        return out

    def test_native_install_and_wrapper(self):
        out = self.sh("--native")
        for rel in ("SKILL.md", "README.md", "scripts/native.py", "scripts/merge.py"):
            self.assertTrue(os.path.isfile(os.path.join(self.skills, "skillworld-native", rel)), rel)
        self.assertIn("never edits it", out)
        self.assertEqual(sorted(os.listdir(self.home)), [".claude", ".skillworld"])          # no shell profile touched
        run = subprocess.check_output([os.path.join(self.home, ".skillworld", "bin", "skillworld"), "native", "status", "a b"])
        self.assertEqual(run.decode().strip(), "native status a b")

    def test_force_reinstall_keeps_and_rebuilds(self):
        self.sh("--native", "demo"); self.tailor("demo")
        self.publish("demo", "v2\n")
        self.assertIn("skipped demo", self.sh("demo"))
        self.assertEqual(read(os.path.join(self.skills, "demo", "SKILL.md")), "v1\nMINE\n")
        self.assertIn("kept your own changes", self.sh("--force", "demo"))
        self.assertEqual(read(os.path.join(self.skills, "demo", "SKILL.md")), "v2\nMINE\n")
        self.check_kept()

    def test_conflict_is_reported(self):
        self.sh("--native", "demo"); gone = OVERLAY + "GONE\n"; self.tailor("demo", gone)
        self.publish("demo", "v2\n")
        self.assertIn("no longer fit", self.sh("--force", "demo"))
        self.check_kept(gone)

    def test_without_the_tool_the_tailored_file_stays(self):
        self.sh("demo"); self.tailor("demo")
        self.publish("demo", "v2\n")
        self.assertIn("skillworld native rebuild demo", self.sh("--force", "demo"))
        self.assertEqual(read(os.path.join(self.skills, "demo", "SKILL.md")), "v1\nMINE\n")
        self.check_kept()


class Scout(Base):
    def reinstall(self):
        with open(os.path.join(self.web, "downloads", "demo.zip"), "rb") as f: blob = f.read()
        with contextlib.redirect_stdout(io.StringIO()):
            return install.safe_extract(blob, self.skills, True)

    def test_force_keeps_and_rebuilds(self):
        write(os.path.join(self.skills, "skillworld-native", "scripts", "merge.py"), MERGE)
        write(os.path.join(self.skills, "skillworld-native", "scripts", "review.py"), REVIEW)
        self.tailor("demo"); self.publish("demo", "v2\n")
        self.assertEqual(self.reinstall(), (["demo"], []))
        self.assertEqual(read(os.path.join(self.skills, "demo", "SKILL.md")), "v2\nMINE\n")
        self.check_kept()

    def test_without_the_tool_the_tailored_file_stays(self):
        self.tailor("demo"); self.publish("demo", "v2\n")
        self.reinstall()
        self.assertEqual(read(os.path.join(self.skills, "demo", "SKILL.md")), "v1\nMINE\n")
        self.check_kept()


if __name__ == "__main__":
    unittest.main()
