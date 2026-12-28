#!/usr/bin/env python3
"""The master skill: every job has its file, the links are real, sizes fit, and two builds give the same bytes."""
import hashlib, json, os, re, shutil, sys, tempfile, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import build_master as BM  # noqa: E402
import check_data  # noqa: E402


def rd(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f: return f.read()


class Master(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        BM.build()
        cls.jobs = [r["slug"] for r in json.loads(rd("data", "autopilots.json"))]
        cls.slugs = cls.jobs + [r["slug"] for r in json.loads(rd("data", "orchestrations.json"))]
        cls.text = rd("master", "SKILL.md")

    def test_every_listed_job_has_its_file_and_back(self):
        listed = re.findall(r"^- ([a-z0-9-]+): ", self.text.split("## The jobs")[1], re.M)
        self.assertEqual(sorted(listed), sorted(self.slugs))
        have = {f for f in os.listdir(os.path.join(ROOT, "jobs"))}
        self.assertEqual(have, {s + ".md" for s in self.slugs} | {"skills.md"})

    def test_links_point_at_files_that_exist(self):
        for url in re.findall(r"https://raw\.githubusercontent\.com/[^\s`)]+", self.text):
            path = url.split("/main/", 1)[1] if "/main/" in url else ""
            if path and "<" not in path: self.assertTrue(os.path.exists(os.path.join(ROOT, path)), url)
        paths = re.findall(r"`(skills/[^`]+)`$", rd("jobs", "skills.md"), re.M)
        self.assertGreater(len(paths), 300)
        for p in paths: self.assertTrue(os.path.exists(os.path.join(ROOT, p, "SKILL.md")), p)

    def test_header_and_size(self):
        head = self.text.split("---\n")[1]
        self.assertEqual([l.split(":")[0] for l in head.strip().split("\n")], ["name", "description", "license"])
        self.assertIn(f"{len(self.slugs)} jobs", head)
        flows = "".join(rd("jobs", s + ".md") for s in self.slugs[len(self.jobs):])
        for name in re.findall(r"- Use job `([a-z0-9-]+)`", flows): self.assertIn(name, self.jobs)
        for name in re.findall(r"- Use single skill `([a-z0-9._-]+)`", flows): self.assertRegex(rd("jobs", "skills.md"), rf"(?m)^- {re.escape(name)}: ")
        self.assertLess(len(self.text.encode()), 25_000)

    def test_download_holds_every_job_in_under_100_files(self):
        with zipfile.ZipFile(os.path.join(ROOT, "dist", "master", "skillworld.zip")) as z:
            names = z.namelist()
            self.assertLess(len(names), 100)
            self.assertLess(sum(i.file_size for i in z.infolist()), 5_000_000)
            self.assertTrue(all(n.startswith("skillworld/") for n in names))
            self.assertEqual(z.read("skillworld/SKILL.md").decode(), self.text)
            index = z.read("skillworld/jobs/index.md").decode()
            for s in self.slugs:
                f = re.search(rf"\| {s} \| (jobs/[a-z0-9-]+\.md) \|", index).group(1)
                self.assertIn(f"\n## {s}\n", z.read("skillworld/" + f).decode())
        self.assertEqual(rd("dist", "master", "skillworld.md"), self.text)

    def test_building_twice_gives_the_same_bytes(self):
        sha = lambda: [hashlib.sha256(open(os.path.join(ROOT, p), "rb").read()).hexdigest() for p in
                       ("master/SKILL.md", "jobs/skills.md", "dist/master/skillworld.zip", "jobs/" + self.slugs[0] + ".md")]
        a = sha(); BM.build(); self.assertEqual(a, sha())

    def test_the_safety_rules_are_in_the_file(self):
        for words in ("Never pretend", "Hitendra1632/skillworld", "password", "without the person's yes", "Do not install or run", "Never put the person's words"):
            self.assertIn(words, self.text)

    def test_a_half_built_job_stops_the_publish(self):
        with tempfile.TemporaryDirectory() as t:
            for d in ("jobs", "master"): shutil.copytree(os.path.join(ROOT, d), os.path.join(t, d))
            os.makedirs(os.path.join(t, "data")); shutil.copy(os.path.join(ROOT, "data", "autopilots.json"), os.path.join(t, "data")); shutil.copy(os.path.join(ROOT, "data", "orchestrations.json"), os.path.join(t, "data"))
            self.assertEqual(check_data.job_problems(t), [])
            p = os.path.join(t, "jobs", self.slugs[0] + ".md")
            whole = open(p, encoding="utf-8").read(); open(p, "w").write(whole[:300])
            self.assertTrue(any("cut off" in b for b in check_data.job_problems(t)))


if __name__ == "__main__":
    unittest.main()
