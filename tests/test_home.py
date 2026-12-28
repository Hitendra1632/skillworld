#!/usr/bin/env python3
"""Tests for the ruby and gold home page (build-new-website.md): what it says must match each job's own file.
Run after build_portable.py and build_site.py: python3 tests/test_home.py
"""
import copy, html, json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import home_page as HP  # noqa: E402

SITE = os.path.join(ROOT, "site")


def rd(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f: return f.read()


J = lambda *p: json.loads(rd(*p))
WORDS = J("site_src", "simple.json")["words"]
GOALS = J("site_src", "simple.json")["goals"]
JOBS = {r["slug"]: r for r in J("data", "autopilots.json")}
FLOWS = {f["slug"]: f for f in J("data", "orchestrations.json")}
text = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


class Wording(unittest.TestCase):
    def test_every_line_names_a_real_part_of_its_job(self):
        self.assertEqual([p for s, w in WORDS.items() for p in HP.problems(s, w, JOBS[s])], [])

    def test_a_changed_job_is_noticed(self):
        s = "find-a-job"
        for change in (lambda r: r["inputs"].insert(0, dict(r["inputs"][0], name="new")), lambda r: r["outputs"].remove("job-tracker.csv"), lambda r: r["steps"].pop(5),
                       lambda r: r["done_when"].pop(1), lambda r: r["next"].pop(0), lambda r: r.update(next=[])):
            r = copy.deepcopy(JOBS[s]); change(r)
            self.assertTrue(HP.problems(s, WORDS[s], r))

    def test_the_promises_are_in_the_words_people_paste(self):
        for s in WORDS:
            t = rd("dist", "portable", s, "paste.txt")
            self.assertIn("Never send, post, publish, apply, buy or sign anything.", t, s)   # "Nothing is sent, paid or published for you."
            self.assertIn("one at a time", t, s)
            self.assertIn("fix any fail", t, s)


@unittest.skipUnless(os.path.isdir(SITE), "site/ not built")
class Built(unittest.TestCase):
    @classmethod
    def setUpClass(cls): cls.h = rd("site", "index.html")

    def part(self, cls_, slug):
        return re.search(rf'<div class="{cls_}(?: on)?" data-for="{slug}">(.*?)(?=<div class="{cls_}(?: on)?" data-for=|</section>)', self.h, re.S).group(1)

    def test_seven_parts_in_order(self):
        at = [self.h.index(x) for x in ('id="choose"', 'id="see"', 'id="start"', 'id="instead"', 'id="goals"', 'id="source"', '<footer')]
        self.assertEqual(at, sorted(at))
        heads = [text(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", self.h)]
        self.assertEqual(heads[len(WORDS):], ["Start it in the AI you already use", "Why not just ask your AI?", "When one job isn’t enough", "Where the steps come from"])

    def test_all_eight_jobs_are_whole(self):
        self.assertEqual(len(WORDS), 8)
        for s, w in WORDS.items():
            p = text(self.part("jobpath", s))
            for line in [w["card"] + ", from start to finish", *[q for _, q in w["questions"]], *[x for _, x in w["work"]], *[c for _, c in w["checks"]], *[n for _, _, n in w["gets"]]]:
                self.assertIn(line, p, s)
            self.assertIn("It takes about " + JOBS[s]["time_estimate"].replace("min", "minutes"), p)
            if w["next"]: self.assertIn(w["next"][1], p)
            else: self.assertNotIn("A good next job", p)
            self.assertIn("Start this job", p)

    def test_copy_gives_the_jobs_own_words_and_first_question(self):
        for s in WORDS:
            g = self.part("jobgo", s)
            self.assertEqual(html.unescape(re.search(r"<textarea[^>]*>(.*?)</textarea>", g, re.S).group(1)), rd("dist", "portable", s, "paste.txt"), s)
            self.assertIn(text(HP.first_question(JOBS[s])), text(g), s)
        rest = json.loads(re.search(r'id="jobs">(.*?)</script>', self.h, re.S).group(1))
        self.assertEqual(set(rest) | set(WORDS), set(JOBS))

    def test_a_diamond_only_where_the_goal_stops(self):
        goals = re.findall(r'<div class="goal">(.*?)</ol>', self.h, re.S)
        self.assertEqual(len(goals), 3)
        for slug, g in zip(HP.HOME_GOALS, goals):
            self.assertIn(f"workflows/{slug}/", g)
            lis = re.findall(r"<li class=.*?</li>", g, re.S)
            self.assertEqual(['href="#dia"' in li for li in lis], [bool(s.get("gate")) for s in FLOWS[slug]["stages"]], slug)
            self.assertEqual([s[0] for s in GOALS[slug]["steps"]], [s["id"] for s in FLOWS[slug]["stages"]])

    def test_numbers_come_from_the_data(self):
        d = J("data", "summary.json"); nums = re.findall(r"<strong>([\d,]+)</strong>", self.h)
        self.assertEqual(nums, [f"{n:,}" for n in (d["skills"], d["winners"], len(JOBS), len(FLOWS))])
        self.assertIn(f"See all {len(JOBS)} jobs", self.h); self.assertIn(f"See all {len(FLOWS)} bigger goals", self.h)

    def test_links_open_pages_that_exist(self):
        ids = set(re.findall(r'\bid="([^"]+)"', self.h)); browse = set(re.findall(r'\bid="([^"]+)"', rd("site", "browse.html")))
        for u in set(re.findall(r'<a [^>]*href="([^"]+)"', self.h)):
            if u.startswith("http"): continue
            path, _, frag = u.partition("#")
            if not path: self.assertTrue(not frag or frag in ids, u); continue
            f = os.path.join(SITE, path.split("?")[0]); f = os.path.join(f, "index.html") if u.split("#")[0].endswith("/") else f
            if path == "downloads/simple/any.zip": continue   # the script puts the chosen job's file here
            self.assertTrue(os.path.exists(f), u)
            if frag and path == "browse.html": self.assertIn(frag, browse, u)

    def test_light_and_nothing_from_other_sites(self):
        size = sum(os.path.getsize(os.path.join(SITE, f)) for f in ("index.html", "style.css", "start.js"))
        self.assertLess(size, 300 * 1024)
        self.assertEqual(re.findall(r'(?:src|href)="(https?://[^"]+\.(?:js|css|woff2?))"', self.h), [])
        self.assertNotIn("fonts.g", rd("site", "style.css"))
        for f in re.findall(r"url\((fonts/[^)]+)\)", rd("site", "style.css")): self.assertTrue(os.path.exists(os.path.join(SITE, f)), f)

    def test_all_jobs_can_be_read_without_javascript(self):
        css = rd("site_src", "home.css")
        self.assertIn(".js .jobpath:not(.on)", css); self.assertIn(".js .jobgo:not(.on)", css)   # hidden only once the script class is there
        self.assertNotRegex(self.h, r"<textarea[^>]*hidden")


if __name__ == "__main__":
    unittest.main()
