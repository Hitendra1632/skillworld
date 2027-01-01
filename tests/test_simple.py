#!/usr/bin/env python3
"""Tests for BUILD-PLAN-6: the paste message, the one-upload file, the Start page and the plain-word check.
Run after build_portable.py and build_site.py: python3 tests/test_simple.py
"""
import io, json, os, sys, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import check_portable as C  # noqa: E402
import simple_pages as SP  # noqa: E402

SITE = os.path.join(ROOT, "site")


def rd(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f: return f.read()


def make(files):
    b = io.BytesIO()
    with zipfile.ZipFile(b, "w") as z:
        for n, d in files.items(): z.writestr(n, d)
    return b.getvalue()


GOOD = {"a-job/SKILL.md": '---\nname: a-job\ndescription: "Does a job."\n---\nDo it.\n', "a-job/CREDITS.md": "x"}


class Rules(unittest.TestCase):
    def test_a_good_file_passes(self):
        self.assertEqual(C.zip_problems(make(GOOD), "a-job"), [])

    def test_each_limit_is_enforced(self):
        for extra in ({"a-job/references/x/SKILL.md": "x"}, {"a-job/inner.zip": "x"}, {"a-job/s.ts": "x"}, {"a-job/Makefile": "x"}, {"outside.md": "x"},
                      {f"a-job/f{i}.md": "x" for i in range(100)}):
            self.assertTrue(C.zip_problems(make(dict(GOOD, **extra)), "a-job"), list(extra)[:1])
        long = dict(GOOD, **{"a-job/SKILL.md": GOOD["a-job/SKILL.md"].replace("Does a job.", "x" * 201)})
        self.assertTrue(C.zip_problems(make(long), "a-job"))

    def test_paste_rules(self):
        self.assertTrue(C.paste_problems("Open https://github.com/x and /autopilot y in Claude"))

    def test_built_files_pass_and_need_no_links(self):
        for job in SP.jobs():
            s = job["slug"]
            with open(os.path.join(ROOT, "dist", "portable", s, s + ".zip"), "rb") as f: self.assertEqual(C.zip_problems(f.read(), s), [], s)
            t = rd("dist", "portable", s, "paste.txt")
            self.assertEqual(C.paste_problems(t), [], s)
            r = json.loads(rd("autopilots", s, "autopilot.json"))
            for st in r["steps"]: self.assertIn(st["produces"], t, s)


class PlainWords(unittest.TestCase):
    def test_finds_engineer_words(self):
        self.assertEqual(SP.plain_words('<p>Run the judge</p><input placeholder="zip">'), ["judge", "run", "zip"])

    def test_button_names_and_labels_are_allowed(self):
        self.assertEqual(SP.plain_words('<kbd>Upload plugin</kbd> <span class="ui">Example run</span> autopilot'), [])

    def test_the_new_pages_also_avoid_these(self):
        self.assertEqual(SP.plain_words("<p>An autopilot, a workflow and an LLM agent</p>", new=True), ["agent", "llm", "workflow"])   # "skill" and "autopilot" are explained on the home page and used everywhere since 2027-01-02


class Support(unittest.TestCase):
    def test_nothing_is_tested_without_a_dated_pass(self):
        for job in SP.jobs():
            self.assertNotIn("Tested ", SP.support_table(job["slug"]), job["slug"])
            self.assertTrue(os.path.exists(os.path.join(ROOT, "tests", "platforms", job["slug"] + ".md")))


@unittest.skipUnless(os.path.isdir(SITE), "site/ not built")
class Built(unittest.TestCase):
    def test_home_is_the_start_flow(self):
        h = rd("site", "index.html")
        for text in ("An autopilot finishes the job.", "What do you need done?", "Start it now", "Copy the words", "More about this autopilot", "For developers"):
            self.assertIn(text, h)
        self.assertNotIn('class="cmd', h)
        self.assertNotIn('id="side"', h)
        self.assertTrue(os.path.exists(os.path.join(SITE, "browse.html")))
        self.assertTrue(os.path.exists(os.path.join(SITE, "data", "platforms.json")))
        for job in json.loads(rd("data", "autopilots.json")):   # what left the home page is on the job's own page
            p = rd("site", "autopilots", job["slug"], "index.html")
            for text in ("Which AI do you use?", "Keep it for next time", "Stuck?"): self.assertIn(text, p, job["slug"])

    def test_every_autopilot_page_has_the_plain_top(self):
        for job in json.loads(rd("data", "autopilots.json")):
            p = rd("site", "autopilots", job["slug"], "index.html")
            top = p.split("<!--top-->")[1].split("<!--/top-->")[0]
            self.assertEqual(SP.plain_words(top, new=True), [], job["slug"])
            for text in ("What you get", "Example", "data-play", "Start this job", "See every step", "Which AI it works on", "from start to finish", "Copy the words"):
                self.assertIn(text, top, job["slug"])
            self.assertLess(p.index("<!--/top-->"), p.index("<summary>For developers</summary>"))
            for ext in (".zip", ".txt"):
                self.assertTrue(os.path.exists(os.path.join(SITE, "downloads", "simple", job["slug"] + ext)))


if __name__ == "__main__":
    unittest.main()
