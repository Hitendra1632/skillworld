#!/usr/bin/env python3
"""Tests for the ruby and gold pages (build-new-website.md): what they say must match each job's and each goal's own file.
Run after build_portable.py and build_site.py: python3 tests/test_home.py
"""
import copy, glob, html, json, os, re, shutil, subprocess, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import home_page as HP  # noqa: E402
import plain_pages as PP  # noqa: E402
import simple_pages as SP  # noqa: E402

SITE = os.path.join(ROOT, "site")


def rd(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f: return f.read()


J = lambda *p: json.loads(rd(*p))
ALL = HP.all_words()   # hand-written, or taken from the job itself when it is new or changed
WORDS = {s: ALL[s] for s in HP.HOME_JOBS}
GOALS = J("site_src", "simple.json")["goals"]
JOBS = {r["slug"]: r for r in J("data", "autopilots.json")}
FLOWS = {f["slug"]: f for f in J("data", "orchestrations.json")}
text = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


class Wording(unittest.TestCase):
    def test_every_line_names_a_real_part_of_its_job(self):
        self.assertEqual([p for s, w in ALL.items() for p in HP.problems(s, w, JOBS[s])], [])
        cards = [w["card"] for w in ALL.values()]
        self.assertEqual(len(cards), len(set(cards)), "two jobs share a card name")
        for s, w in ALL.items(): self.assertIn(w["pic"], HP.PICS, s); self.assertTrue(2 <= len(w["work"]) <= 5, s)

    def test_a_changed_job_is_noticed(self):
        s = "find-a-job"
        for change in (lambda r: r["inputs"].insert(0, dict(r["inputs"][0], name="new")), lambda r: r["outputs"].remove("job-tracker.csv"), lambda r: r["steps"].pop(5),
                       lambda r: r["done_when"].pop(1), lambda r: r["next"].pop(0), lambda r: r.update(next=[])):
            r = copy.deepcopy(JOBS[s]); change(r)
            self.assertTrue(HP.problems(s, WORDS[s], r))

    def test_a_new_job_still_gets_a_true_and_plain_page(self):
        """The daily routine adds jobs by itself: wording nobody wrote yet must not stop the site."""
        self.assertEqual(HP.all_words([dict(JOBS["find-a-job"], slug="brand-new")])["brand-new"]["unworded"], True)
        for s, r in JOBS.items():
            w = HP.fallback(r); self.assertEqual(HP.problems(s, w, r), [], s)
            said = " ".join([w["card"]] + [x[1] for k in ("questions", "work", "checks") for x in w[k]] + [g[2] for g in w["gets"]] + (w["next"] or ["", ""])[1:])
            self.assertEqual(SP.plain_words(html.escape(said), new=True), [], s)

    def test_the_promises_are_in_the_words_people_paste(self):
        for s in ALL:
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
            self.assertEqual([s["id"] for s in GOALS[slug]["steps"]], [s["id"] for s in FLOWS[slug]["stages"]])

    def test_numbers_come_from_the_data(self):
        d = J("data", "summary.json"); nums = re.findall(r"<strong>([\d,]+)</strong>", self.h)
        self.assertEqual(nums, [f"{n:,}" for n in (d["skills"], d["winners"], len(JOBS), len(FLOWS))])
        self.assertIn(f"See all {len(JOBS)} jobs", self.h); self.assertIn(f"See all {len(FLOWS)} bigger goals", self.h)

    def test_links_open_pages_that_exist(self):
        """Every kind of page, and every id a link points at."""
        ids = {}
        def known(f):
            if f not in ids: ids[f] = set(re.findall(r'\bid="([^"]+)"', open(f, encoding="utf-8").read())) if f.endswith(".html") else set()
            return ids[f]
        pages = [os.path.join(SITE, *p) for p in (("index.html",), ("jobs", "index.html"), ("goals", "index.html"), ("companies", "index.html"), ("get", "index.html"), ("watch", "index.html"))]
        pages += sorted(glob.glob(os.path.join(SITE, "autopilots", "*", "index.html"))) + sorted(glob.glob(os.path.join(SITE, "workflows", "*", "index.html")))
        for page in pages:
            h = re.sub(r"<script\b.*?</script>", "", open(page, encoding="utf-8").read(), flags=re.S); here = os.path.dirname(page); rel = os.path.relpath(page, SITE)
            for u in set(re.findall(r'<a\b[^>]*?\bhref="([^"]*)"', h)):
                if u.startswith("https://hitendra1632.github.io/skillworld/"): u = os.path.relpath(SITE, here) + "/" + u[42:]
                if re.match(r"[a-z]+:", u) or u in ("#", ""): continue
                path, _, frag = html.unescape(u).partition("#"); path = path.split("?")[0]
                if path == "downloads/simple/any.zip": continue   # the script puts the chosen job's file here
                f = os.path.normpath(os.path.join(here, path)) if path else page
                if os.path.isdir(f): f = os.path.join(f, "index.html")
                self.assertTrue(os.path.exists(f), f"{rel}: {u}")
                if frag: self.assertIn(frag, known(f), f"{rel}: {u}")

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


@unittest.skipUnless(os.path.isdir(SITE), "site/ not built")
class OtherPages(unittest.TestCase):
    def test_every_job_is_in_one_group_and_the_counts_add_up(self):
        h = rd("site", "jobs", "index.html"); gs = PP.groups(list(JOBS.values()))
        self.assertEqual(len(gs), 8)
        self.assertEqual(sorted(r["slug"] for _, js in gs for r in js), sorted(JOBS))
        for slug in JOBS: self.assertEqual(h.count(f'<li data-slug="{slug}">'), 1, slug)
        shown = [int(n) for n in re.findall(r'<span class="c">(\d+)</span>', h)]
        self.assertEqual(shown, [len(js) for _, js in gs]); self.assertEqual(sum(shown), len(JOBS))
        self.assertEqual({g["id"] for g, _ in gs}, set(re.findall(r'data-place="(\w+)"', h)))

    def test_a_category_without_a_group_stops_the_build(self):
        with self.assertRaises(AssertionError): PP.groups([dict(next(iter(JOBS.values())), category="brand-new")])

    def test_every_job_page_matches_its_file(self):
        for s, r in JOBS.items():
            h = rd("site", "autopilots", s, "index.html").split("<!--top-->")[1].split("<!--/top-->")[0]; t = text(h); w = ALL[s]
            for line in [q for _, q in w["questions"]] + [c for _, c in w["checks"]] + [n for _, _, n in w["gets"]]: self.assertIn(line, t, s)
            self.assertEqual(html.unescape(re.search(r"<textarea[^>]*>(.*?)</textarea>", h, re.S).group(1)), rd("dist", "portable", s, "paste.txt"), s)
            steps = re.search(r'<ol class="steplist">(.*?)</ol>', h, re.S).group(1).split("<li>")[1:]
            self.assertEqual(['href="#dia"' in x for x in steps], [bool(x["checkpoint"]) for x in r["steps"]], s)
            self.assertIn(HP.leaves(w), t, s)

    def test_a_job_that_can_publish_says_it_asks_first(self):
        for s in ("deploy-my-app", "ship-a-mobile-release"): self.assertTrue(ALL[s].get("asks_first"), s)

    def test_every_goal_has_a_page_and_true_diamonds(self):
        index = rd("site", "goals", "index.html")
        self.assertEqual(set(GOALS), set(FLOWS)); self.assertGreaterEqual(len(FLOWS), 20)
        for s, f in FLOWS.items():
            h = rd("site", "workflows", s, "index.html"); top = h.split("<!--top-->")[1].split("<!--/top-->")[0]
            self.assertEqual(index.count(f"workflows/{s}/"), 1, s)
            self.assertEqual(SP.plain_words(top, new=True), [], s)
            rows = top.split('<li class="jr')[1:]
            self.assertEqual(['href="#dia"' in x for x in rows], [bool(x.get("gate")) for x in f["stages"]], s)
            self.assertEqual(["You decide:" in x for x in rows], [bool(x.get("gate")) for x in f["stages"]], s)
            self.assertIn(html.escape(PP.goal_words(s)), top, s)
            self.assertTrue(os.path.exists(os.path.join(ROOT, "jobs", s + ".md")), f"{s}: the words point at jobs/{s}.md")

    def test_each_company_line_is_a_true_metro_map(self):
        h = rd("site", "companies", "index.html"); built = [f for f in FLOWS.values() if f.get("company")]
        self.assertEqual({f["slug"] for f, _ in PP.lines(list(FLOWS.values()))}, {f["slug"] for f in built}, "every company line needs wording, and only built lines are shown")
        self.assertEqual(h.count('class="card" data-pick="'), len(built))
        for f in built:
            part = h.split(f'data-company="{f["slug"]}"')[1].split('<div class="company')[0]; stops = part.split('<li class="stop')[1:]
            self.assertEqual(len(stops), len(f["stages"]), f["slug"])
            for li, st in zip(stops, f["stages"]):
                self.assertIn(f'autopilots/{st["run"][0]["autopilot"]}/', li, st["id"])
                self.assertEqual("You decide:" in li, bool(st.get("gate")), st["id"])
            self.assertIn(html.escape(PP.goal_words(f["slug"])), part)
            sample = GOALS[f["slug"]].get("sample")
            self.assertTrue(sample and len(sample["stops"]) == len(stops), f"{f['slug']}: an example for every stop")
            self.assertEqual(part.count("Example, made up:"), len(stops)); self.assertIn("are made up", part)
        self.assertNotRegex(h.lower(), "coming soon|hours saved|save hours|money saved")
        self.assertEqual(rd("site", "goals", "index.html").count('href="../companies/"'), 1)

    def test_the_lists_avoid_engineer_words(self):
        for p in ("jobs", "goals", "companies", "get"):
            self.assertEqual(SP.plain_words(rd("site", p, "index.html").split('<main id="main">')[1].split("</main>")[0].split('<details class="more dev">')[0], new=True), [], p)

    def test_the_watch_page_waits_for_the_person(self):
        v = rd("viewer", "index.html")
        for t in ("It asks you", "It does the work", "It checks it", "You decide", "Show the next part", "Example, with made-up answers"): self.assertIn(t, v)
        self.assertNotIn("setInterval", v)
        head = v.split("<body>")[1].split("<script>")[0]
        self.assertEqual(SP.plain_words(head, new=True), [])

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_the_search_agrees_with_skill_scout(self):
        """Same rules, same words: over the same jobs both must put the same job first."""
        sys.path.insert(0, os.path.join(ROOT, "scout", "scripts"))
        import find
        data = PP.search_data(list(JOBS.values()))
        docs = [({"name": s, "kind": "autopilot", "one_liner": "", "author": "", "license": "", "needs": []}, set(nm), [t for t, n in count.items() for _ in range(n)]) for s, _, nm, count in data["docs"]]
        asks = [c["task"] for c in J("tests", "scout_cases.json")["cases"]] + ["chase my invoices", "sort out my bills", "fly to the moon"]
        js = "const f=require(process.argv[1]);let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const i=JSON.parse(s);console.log(JSON.stringify(i.asks.map(a=>{const r=f(a,i.data);return r.jobs.map(j=>j.slug)})))})"
        out = json.loads(subprocess.run(["node", "-e", js, os.path.join(ROOT, "site_src", "find.js")], input=json.dumps({"asks": asks, "data": data}), capture_output=True, text=True, check=True).stdout)
        differ = [(a, m["name"], r[:1]) for a, r in zip(asks, out) for m in [find.find(a, docs)] if m and r[:1] != [m["name"]]]
        self.assertEqual(differ, [])
        self.assertEqual(out[-3][0], "chase-unpaid-invoices"); self.assertEqual(out[-1], [])


if __name__ == "__main__":
    unittest.main()
