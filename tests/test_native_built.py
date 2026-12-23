#!/usr/bin/env python3
"""Native skills against the REAL built artifacts: site/ and dist/ as the pipeline wrote them, installed by the built
install.sh into a temporary HOME. Nothing here makes its own ZIP, except to publish a newer copy of a real one.

Build first (package.py, ..., build_site.py), then: python3 tests/test_native_built.py
"""
import datetime, hashlib, io, json, os, shutil, subprocess, sys, tempfile, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
DL = os.path.join(SITE, "downloads")
SLUG = "keep-my-skills-native"
CONDUCTOR = "autopilot-" + SLUG


def digest(path):
    with open(path, "rb") as f: return hashlib.sha256(f.read()).hexdigest()


def sums(downloads):
    with open(os.path.join(downloads, "checksums.txt")) as f:
        return {name: h for h, name in (line.split() for line in f if line.strip())}


@unittest.skipIf(os.name == "nt", "bash installer")
class Built(unittest.TestCase):
    def setUp(self):
        self.assertTrue(os.path.isfile(os.path.join(DL, "checksums.txt")), "site/ is not built: run scripts/build_site.py")
        self.tmp = tempfile.mkdtemp(); self.addCleanup(shutil.rmtree, self.tmp, True)
        self.home = os.path.join(self.tmp, "home"); os.makedirs(self.home)
        self.env = {"HOME": self.home, "PATH": "/usr/bin:/bin:/usr/sbin:/sbin", "SKILLWORLD_BASE": "file://" + SITE,
                    "SKILLWORLD_NATIVE_NO_OPEN": "1", "PYTHONDONTWRITEBYTECODE": "1"}
        self.skills = os.path.join(self.home, ".claude", "skills")

    def run_ok(self, cmd, **env):
        with open(os.path.join(SITE, "install.sh"), "rb") as script:
            p = subprocess.run(cmd, stdin=script if cmd[0] == "bash" else subprocess.DEVNULL, cwd=self.tmp,
                               env=dict(self.env, **env), stdout=subprocess.PIPE, stderr=subprocess.STDOUT, timeout=300)
        out = p.stdout.decode()
        self.assertEqual(p.returncode, 0, out)
        return out

    def install(self, *args, **env):
        return self.run_ok(["bash", "-s", "--", *args], **env)

    def native(self, *args, **env):
        return self.run_ok([os.path.join(self.home, ".skillworld", "bin", "skillworld"), "native", *args], **env)

    def test_native_zip_is_published(self):
        self.assertEqual(sums(DL).get("native.zip"), digest(os.path.join(ROOT, "dist", "native.zip")))
        self.assertEqual(digest(os.path.join(DL, "native.zip")), sums(DL)["native.zip"])
        self.assertIn("Native skills is ready", self.install("--native"))

    def test_installed_conductor_gets_updates_from_its_own_zip(self):
        self.install("--native")
        self.install("--autopilot", SLUG)
        out = self.native("init")
        self.assertNotIn("%s differs from the catalogue" % CONDUCTOR, out)
        meta_path = os.path.join(self.skills, CONDUCTOR, ".native", "upstream.json")
        with open(meta_path) as f:
            self.assertEqual(json.load(f)["zip_sha256"], sums(DL)["autopilots/%s.zip" % CONDUCTOR])
        # Publish a newer conductor, made from the real one, in a copy of the site.
        newer = os.path.join(self.tmp, "newer")
        shutil.copytree(DL, os.path.join(newer, "downloads"))
        rel = "autopilots/%s.zip" % CONDUCTOR
        path = os.path.join(newer, "downloads", rel)
        buf = io.BytesIO()
        with zipfile.ZipFile(path) as src, zipfile.ZipFile(buf, "w") as out_zip:
            for item in src.infolist():
                data = src.read(item)
                if item.filename == CONDUCTOR + "/SKILL.md": data += b"\nNEWER-LINE\n"
                out_zip.writestr(item, data)
        with open(path, "wb") as f: f.write(buf.getvalue())
        table = sums(os.path.join(newer, "downloads")); table[rel] = digest(path)
        with open(os.path.join(newer, "downloads", "checksums.txt"), "w") as f:
            f.write("".join("%s  %s\n" % (h, n) for n, h in table.items()))
        self.native("daily", SKILLWORLD_BASE="file://" + newer)
        with open(os.path.join(self.skills, CONDUCTOR, "SKILL.md")) as f:
            self.assertIn("NEWER-LINE", f.read())

    def test_daily_report_uses_the_local_date(self):
        self.install("--native")
        self.install("test-driven-development")
        self.native("init")
        # One of these two zones is always on a different date from UTC.
        hour = datetime.datetime.utcnow().hour
        zone, shift = ("Etc/GMT-14", 14) if hour >= 10 else ("Etc/GMT+12", -12)
        local = (datetime.datetime.utcnow() + datetime.timedelta(hours=shift)).date().isoformat()
        self.assertNotEqual(local, datetime.datetime.utcnow().date().isoformat())
        history = os.path.join(self.home, ".skillworld", "native", "history.jsonl")
        os.makedirs(os.path.dirname(history), exist_ok=True)
        with open(history, "a") as f:   # an event from just now, stored in UTC like every event
            f.write(json.dumps({"ts": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"), "skill": "demo",
                                "event": "accepted", "change": "demo:just-now"}) + "\n")
        out = self.native("daily", TZ=zone)
        report = os.path.join(self.home, ".skillworld", "native", "reports", local + ".md")
        self.assertIn(report, out)
        with open(report) as f: text = f.read()
        self.assertTrue(text.startswith("# Native report %s\n" % local), text)
        self.assertIn("demo:just-now", text)


if __name__ == "__main__":
    unittest.main()
