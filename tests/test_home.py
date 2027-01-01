#!/usr/bin/env python3
"""Tests for the site's pages (build-new-website.md): what they say must match each job's and each goal's own file.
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
GOALS = J("site_src", "simple.json")["goals"]
JOBS = {r["slug"]: r for r in J("data", "autopilots.json")}
FLOWS = {f["slug"]: f for f in J("data", "orchestrations.json")}
text = lambda h: re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", h))).strip()


class Wording(unittest.TestCase):
    def test_every_line_names_a_real_part_of_its_job(self):
        self.assertEqual([p for s, w in ALL.items() for p in HP.problems(s, w, JOBS[s], JOBS)], [])
        cards = [w["card"] for w in ALL.values()]
        self.assertEqual(len(cards), len(set(cards)), "two jobs share a card name")
        for s, w in ALL.items(): self.assertTrue(2 <= len(w["work"]) <= 5, s)

    def test_a_changed_job_is_noticed(self):
        s = "find-a-job"
        for change in (lambda r: r["inputs"].insert(0, dict(r["inputs"][0], name="new")), lambda r: r["outputs"].remove("job-tracker.csv"), lambda r: r["steps"].pop(5),
                       lambda r: r["done_when"].pop(1), lambda r: r["next"].pop(0), lambda r: r.update(next=[])):
            r = copy.deepcopy(JOBS[s]); change(r)
            self.assertTrue(HP.problems(s, ALL[s], r))

    def test_a_next_job_that_was_not_built_today_is_left_out(self):
        """On 2026-12-29 four jobs were dropped for a day and the whole site stopped, because other jobs pointed at them."""
        s, r = next((s, r) for s, r in JOBS.items() if r.get("next") and HP.next_job(r, JOBS)); lost = r["next"][0]["autopilot"]
        self.assertIsNone(HP.next_job(r, set(JOBS) - {lost}))
        self.assertEqual(HP.problems(s, dict(ALL[s], next=None), r, set(JOBS) - {lost}), [])
        gone = copy.deepcopy(r); gone["next"][0]["autopilot"] = "left-today"; w = HP.all_words([gone])[s]
        self.assertIsNone(w["next"])
        for page in (HP.job_box(gone, w, "Work", ALL, "../../"), HP.start_to_end(gone, w, "../../")): self.assertNotIn("left-today", page)

    def test_a_new_job_still_gets_a_true_and_plain_page(self):
        """The daily routine adds jobs by itself: wording nobody wrote yet must not stop the site."""
        self.assertEqual(HP.all_words([dict(JOBS["find-a-job"], slug="brand-new")])["brand-new"]["unworded"], True)
        for s, r in JOBS.items():
            w = HP.fallback(r); self.assertEqual(HP.problems(s, w, r, JOBS), [], s)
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

    def data(self):
        return json.loads(re.search(r'id="data">(.*?)</script>', self.h, re.S).group(1))

    def test_the_parts_in_order(self):
        """The stage, then whole plans, who is in charge, and the kinds of autopilot. Nothing else: the long lists have their own pages."""
        at = [self.h.index(x) for x in ('class="need stage"', 'id="find"', 'id="job"', 'class="pieces"', 'id="how"', 'id="charge"', 'id="jobs"', '<footer')]
        self.assertEqual(at, sorted(at)); self.assertEqual(len(re.findall(r"<h1[ >]", self.h)), 1)
        heads = [text(x) for x in re.findall(r"<h2[^>]*>(.*?)</h2>", self.h)]
        self.assertEqual(heads, [ALL[HP.FIRST_JOB]["card"], "Bigger than one job? Autopilots click together too.", "You stay in charge", f"{len(JOBS)} autopilots, ready to use"])
        main = re.sub(r"<script\b.*?</script>", "", self.h.split("<main")[1].split("</main>")[0], flags=re.S)
        self.assertLess(len(text(main).split()), 620, "the home page is getting long again"); self.assertLess(main.count("<a "), 32)

    def test_the_box_is_true_for_every_job(self):
        """Name, results, time, first question and next job of all jobs, each from the job's own file."""
        d = self.data(); self.assertEqual(set(d["jobs"]), set(JOBS))
        for s, r in JOBS.items():
            group, card, takes, gets, ask, nxt, _ = d["jobs"][s]; w = ALL[s]
            self.assertEqual((card, gets), (w["card"], [n for _, _, n in w["gets"]]), s)
            self.assertIn(r["category"], next(g for g in J("site_src", "world.json")["groups"] if g["id"] == group)["categories"], s)
            self.assertEqual(takes.replace("about ", ""), re.sub(r"\bmin\b", "minutes", r["time_estimate"]), s)
            self.assertEqual(ask, HP.first_question(r), s)
            self.assertEqual(nxt, (HP.next_job(r, JOBS) or {}).get("autopilot", ""), s)
        box = text(self.h.split('id="job"')[1].split("</section>")[0]); w = ALL[HP.FIRST_JOB]
        for line in [w["card"], *[n for _, _, n in w["gets"]], text(HP.first_question(JOBS[HP.FIRST_JOB])), "Copy the words", "They hold every step", "Open ChatGPT", "Open Claude", "Open Gemini", "More about this autopilot"]: self.assertIn(line, box)

    def test_copy_gives_exactly_the_jobs_own_words(self):
        """The words are fetched on the click, not carried in the page."""
        js = rd("site_src", "home.js")
        self.assertIn("fetch('downloads/simple/'+s+'.txt')", js)
        for s in JOBS: self.assertEqual(rd("site", "downloads", "simple", s + ".txt"), rd("dist", "portable", s, "paste.txt"), s)
        self.assertNotIn("QUESTIONS", self.h); self.assertNotIn("FINAL CHECK", self.h)

    def test_every_job_once_in_the_list(self):
        part = rd("site", "jobs", "index.html").split('<div class="cols">')[1].split("</section>")[0]
        self.assertEqual(sorted(re.findall(r'<a href="\.\./autopilots/([a-z0-9-]+)/" data-job="\1">', part)), sorted(JOBS))
        counts = [int(n) for n in re.findall(r"<h3>[^<]+<span>(\d+)</span></h3>", part)]
        self.assertEqual(len(counts), 8); self.assertEqual(sum(counts), len(JOBS))
        for g, js in PP.groups(list(JOBS.values())):
            own = part.split(f'data-g="{g["id"]}" id="g-{g["id"]}">')[1].split("</ul>")[0]
            self.assertEqual(sorted(re.findall(r'data-job="([^"]+)"', own)), sorted(r["slug"] for r in js), g["id"])
            self.assertIn(f'<a href="jobs/#g-{g["id"]}">{html.escape(g["name"])} <span>{len(js)}</span></a>', self.h)
        self.assertNotIn("<svg", rd("site", "jobs", "index.html").split("<main")[1])

    def test_the_pieces_are_the_real_skills(self):
        """Every skill an autopilot uses is shown, with its author, in order; nothing else is. One colour for one skill."""
        made = {s["name"]: s["repo"].split("/")[0] for s in J("data", "skills.json") if s["status"] == "winner"}; d = self.data()["jobs"]
        for s, r in JOBS.items():
            ps = d[s][6]; self.assertEqual([p[0] for p in ps], [t for _, t in ALL[s]["work"]], s)
            self.assertEqual({k for _, ss in ps for k, _ in ss}, {x["skill"] for x in r["steps"]}, s)
            for _, ss in ps:
                self.assertTrue(ss, s)
                for k, a in ss: self.assertEqual(a, made[k], f"{s}: {k}")
            own = rd("site", "autopilots", s, "index.html"); box = own.split('<ol class="pieces">')[1].split("</ol>")[0]
            self.assertEqual(box.count("<li "), len(ps), s); n = len({x["skill"] for x in r["steps"]})
            self.assertIn(f"One autopilot, made of {n} skill{'' if n == 1 else 's'}<", own, s)
            first = [ss[0][0] for _, ss in ps]; col = re.findall(r'<li class="c(\d)">', box)
            for a, x in zip(first, col): self.assertEqual({c for f, c in zip(first, col) if f == a}, {x}, s)

    def test_the_plans_shown_are_made_of_autopilots_only(self):
        rows = self.h.split('<div class="plan">')[1:]; self.assertEqual(len(rows), len(HP.HOME_GOALS))
        for s, row in zip(HP.HOME_GOALS, rows):
            self.assertIn(f'href="workflows/{s}/"', row); self.assertTrue(all("autopilot" in r for st in FLOWS[s]["stages"] for r in st["run"]), s)
            self.assertEqual(re.findall(r"<li><p>(.*?)</p></li>", row), [html.escape(x["name"]) for x in GOALS[s]["steps"]], s)

    def test_numbers_come_from_the_data(self):
        d = J("data", "summary.json"); t = text(self.h.split("<main")[1])
        for x in (f"we score {d['skills']:,} skills from {d['repos']} public collections", f"keep the best {d['winners']}", f"{len(JOBS)} autopilots, ready to use", f"See all {len(FLOWS)} plans", f"Put all {len(JOBS)} in your AI"): self.assertIn(x, t)
        self.assertIn(f"all {d['winners']} skills and scores", text(self.h.split("<footer")[1]))

    def test_the_four_claims_hold_for_every_job(self):
        t = text(self.h)
        self.assertIn("It never sends, pays or publishes anything without your yes.", t)
        self.assertNotIn("Tested", t)

    def test_skill_and_autopilot_are_explained_first(self):
        main = self.h.split('<main id="main">')[1].split("</main>")[0]; self.assertEqual(SP.plain_words(main, new=True), [])
        for x in ("One skill does one task.", "An autopilot finishes the job.", "Skills are instructions people share to make AI good at one thing."): self.assertIn(x, text(main))

    @unittest.skipUnless(shutil.which("node"), "node is not installed")
    def test_plain_requests_find_the_right_job(self):
        want = {"chase my invoices": "chase-unpaid-invoices", "chase an unpaid invoice": "chase-unpaid-invoices", "invoi": "chase-unpaid-invoices", "I need a new job": "find-a-job", "fix a bug": "bug-to-fix-with-tests",
                "plan a holiday": "plan-a-trip", "write my cv": "tailor-my-application", "get more customers": "prospect-list-to-first-meetings", "cook dinner this week": "plan-weekly-meals", "make a video": "idea-to-short-video",
                "organise a party": "plan-an-event", "translate my website": "translate-and-localize", "reply to emails": "clear-my-inbox", "hire a waiter": "hire-someone", "save money": "household-budget", "sort out receipts": "receipts-to-expense-sheet",
                "make a website": "landing-page-from-brief", "my website is not on google": "seo-site-audit", "show up in ai answers": "show-up-in-ai-answers", "will I run out of money": "cash-forecast", "check supplier bills": "bills-to-approve", "a tenant has a broken boiler": "repair-request-to-fix", "chatgpt does not mention my business": "show-up-in-ai-answers", "write a newsletter": "weekly-newsletter", "I got a wrong bill": "dispute-a-bill", "launch my product": "launch-a-product",
                "clean my spreadsheet": "messy-spreadsheet-to-report", "plan my week": "plan-my-week", "fly to the moon": None, "qqqq": None, "climb everest": None}
        js = "const f=require(process.argv[1]);let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const i=JSON.parse(s);console.log(JSON.stringify(i.a.map(a=>f(a,i.d,true).jobs.map(j=>j.slug))))})"
        out = json.loads(subprocess.run(["node", "-e", js, os.path.join(ROOT, "site_src", "find.js")], input=json.dumps({"a": list(want), "d": self.data()["search"]}), capture_output=True, text=True, check=True).stdout)
        self.assertEqual({a: (r[0] if r else None) for a, r in zip(want, out)}, want)
        # a job's own name always finds that job first
        names = {ALL[s]["card"]: s for s in JOBS}
        out = json.loads(subprocess.run(["node", "-e", js, os.path.join(ROOT, "site_src", "find.js")], input=json.dumps({"a": list(names), "d": self.data()["search"]}), capture_output=True, text=True, check=True).stdout)
        self.assertEqual([n for n, r in zip(names, out) if not r or r[0] != names[n]], [])
        self.assertIn("Nothing fits yet. Try other words, or look through all the autopilots below.", rd("site_src", "home.js"))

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
        size = sum(os.path.getsize(os.path.join(SITE, f)) for f in ("index.html", "plain.css", "find.js", "home.js"))
        self.assertLess(size, 250 * 1024)
        self.assertEqual(re.findall(r'<(?:script|link)[^>]+(?:src|href)="([a-z./]+\.(?:js|css))"', self.h), ["plain.css", "find.js", "home.js"])
        self.assertEqual(re.findall(r'(?:src|href)="(https?://[^"]+\.(?:js|css|woff2?))"', self.h), [])
        self.assertNotIn("fonts.g", rd("site", "style.css"))
        for f in re.findall(r"url\((fonts/[^)]+)\)", rd("site", "style.css")): self.assertTrue(os.path.exists(os.path.join(SITE, f)), f)

    def test_without_javascript_the_story_is_there(self):
        css = rd("site_src", "plain.css")
        self.assertIn("html:not(.js) .js-only{display:none!important}", css); self.assertIn(".js .grp:not(.on){display:none}", css)   # hidden only once the script class is there
        self.assertRegex(self.h, r'<form id="find" class="js-only"'); self.assertNotIn("apart", self.h)   # the pieces stand together until a script takes them apart
        self.assertIn('class="nojs"><a href="downloads/simple/', self.h); self.assertIn('href="jobs/#g-', self.h)

    def test_the_look_is_quiet_around_one_moment(self):
        """No gradients, shadows or pictures. One movement, the pieces clicking together, and only for people who have not asked for less."""
        css = re.sub(r"/\*.*?\*/", "", rd("site_src", "plain.css"), flags=re.S)
        for word in ("gradient", "box-shadow", "text-shadow", "animation", "@keyframes", "url("): self.assertNotIn(word, css, word)
        calm = re.sub(r"@media\(prefers-reduced-motion:no-preference\)\{.*?\}\}", "", css, flags=re.S); self.assertNotIn("transition", calm); self.assertNotIn(".apart", calm)
        self.assertNotIn("<svg", self.h.split("<main")[1]); self.assertNotIn("<img", self.h)
        self.assertEqual(sorted(os.listdir(os.path.join(ROOT, "site_src", "fonts"))), ["fraunces-italic.woff2", "fraunces.woff2", "inter.woff2"])
        for word in ("gradient", "animation"): self.assertNotIn(word, rd("viewer", "index.html").split("</style>")[0], word)



@unittest.skipUnless(os.path.isdir(SITE), "site/ not built")
class OtherPages(unittest.TestCase):
    def test_a_category_without_a_group_stops_the_build(self):
        with self.assertRaises(AssertionError): PP.groups([dict(next(iter(JOBS.values())), category="brand-new")])

    def test_every_job_page_matches_its_file(self):
        for s, r in JOBS.items():
            h = rd("site", "autopilots", s, "index.html").split("<!--top-->")[1].split("<!--/top-->")[0]; t = text(h); w = ALL[s]
            for line in [q for _, q in w["questions"]] + [c for _, c in w["checks"]] + [n for _, _, n in w["gets"]]: self.assertIn(line, t, s)
            self.assertEqual(html.unescape(re.search(r"<textarea[^>]*>(.*?)</textarea>", h, re.S).group(1)), rd("dist", "portable", s, "paste.txt"), s)
            steps = re.split(r"<li[^>]*>", re.search(r'<ol class="steplist">(.*?)</ol>', h, re.S).group(1))[1:]
            self.assertEqual(['class="d"' in x for x in steps], [bool(x["checkpoint"]) for x in r["steps"]], s)
            box = h.split('id="job"')[1].split("</section>")[0]; b = text(box)
            self.assertEqual(text(re.search(r"<h1>(.*?)</h1>", h).group(1)), w["card"], s); self.assertEqual(len(re.findall(r"<h1[ >]", h)), 1, s)
            for line in (HP.takes(r), text(HP.first_question(r)), "Start it now", "Copy the words", "Open ChatGPT", "Open Claude", "Open Gemini"): self.assertIn(line, b, s)
            if HP.next_job(r, JOBS): self.assertIn(f'A good next job: <a href="../../autopilots/{r["next"][0]["autopilot"]}/"', box, s)
            g = next(g for g in J("site_src", "world.json")["groups"] if r["category"] in g["categories"])
            self.assertIn(f'href="../../jobs/#g-{g["id"]}"', h, s); self.assertIn(f'id="g-{g["id"]}"', rd("site", "jobs", "index.html"))
            order = [h.index(x) for x in ('id="job"', 'id="example"', 'See every step', 'Which AI it works on', 'Keep it for next time</summary>')] if "Keep it for next time</summary>" in h else [0]
            self.assertEqual(order, sorted(order), s)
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
            rows = top.split('<li class="stop"')[1:]
            self.assertEqual(['class="d"' in x for x in rows], [bool(x.get("gate")) for x in f["stages"]], s)
            self.assertEqual(["You decide:" in x for x in rows], [bool(x.get("gate")) for x in f["stages"]], s)
            self.assertIn(html.escape(PP.goal_words(s)), top, s); self.assertIn('data-paste="w-goal"', top); self.assertIn(f'data-goal="{s}"', index, s)
            for st, row in zip(GOALS[s]["steps"], rows): self.assertIn(html.escape(st["what"]), row, s); self.assertIn(html.escape(st["hands"] or ""), row, s)
            self.assertTrue(os.path.exists(os.path.join(ROOT, "jobs", s + ".md")), f"{s}: the words point at jobs/{s}.md")

    def test_each_company_line_is_true(self):
        h = rd("site", "companies", "index.html"); built = [f for f in FLOWS.values() if f.get("company")]
        self.assertEqual({f["slug"] for f, _ in PP.lines(list(FLOWS.values()))}, {f["slug"] for f in built}, "every company line needs wording, and only built lines are shown")
        self.assertEqual(h.count('<div class="co" data-company="'), len(built))
        for f in built: self.assertEqual(h.count(f'href="#c-{f["slug"]}"'), 1, f"{f['slug']}: a link at the top to jump to it")
        for f in built:
            part = h.split(f'data-company="{f["slug"]}"')[1].split('<div class="co"')[0]; stops = part.split('<li class="stop"')[1:]
            self.assertEqual(len(stops), len(f["stages"]), f["slug"])
            for li, st in zip(stops, f["stages"]):
                self.assertIn(f'autopilots/{st["run"][0]["autopilot"]}/', li, st["id"])
                self.assertEqual("You decide:" in li, bool(st.get("gate")), st["id"])
                self.assertEqual('class="d"' in li, bool(st.get("gate")), st["id"])
            self.assertIn(f'data-goal="{f["slug"]}"', part); self.assertIn(f'id="c-{f["slug"]}"', h)
            self.assertEqual(re.search(r'id="goalwords">(.*?)</script>', h, re.S).group(1).replace("{goal}", f["slug"]), PP.goal_words(f["slug"]))
            sample = GOALS[f["slug"]].get("sample")
            self.assertTrue(sample and len(sample["stops"]) == len(stops), f"{f['slug']}: an example for every stop")
            self.assertEqual(part.count("Example, made up:"), len(stops)); self.assertIn("are made up", part)
        self.assertNotRegex(h.lower(), "coming soon|hours saved|save hours|money saved")
        self.assertEqual(rd("site", "goals", "index.html").count('href="../companies/"'), 2)   # the menu and the line above the list

    def test_the_whole_company_is_a_map_not_a_line(self):
        f = FLOWS["run-my-company"]; h = rd("site", "companies", "index.html"); box = h.split('id="whole"')[1]; name = {s["id"]: s["name"] for s in GOALS["run-my-company"]["steps"]}
        self.assertEqual(h.count('href="#whole"'), 1)
        for d in f["departments"]:
            self.assertIn(f"<h3>{html.escape(d['name'])}</h3>", box)
            for j in d["jobs"]: self.assertIn(f'autopilots/{j}/">{html.escape(name[j])}</a>', box, j)
        self.assertEqual(box.count("when you need it</span>"), sum(s.get("repeat") == "when-needed" for s in f["stages"]))
        top = rd("site", "workflows", "run-my-company", "index.html").split("<!--top-->")[1].split("<!--/top-->")[0]
        self.assertEqual(re.findall(r'<div class="dep"><h2>(.*?)</h2>', top), ["Start here"] + [html.escape(d["name"]) for d in f["departments"]])
        for must in ("You set up three first", "Nothing starts by itself"): self.assertIn(must, top)
        self.assertNotIn("joined in the right order", top)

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
        docs = [({"name": s, "kind": "autopilot", "one_liner": "", "author": "", "license": "", "needs": []}, set(nm), [t for t, n in count.items() for _ in range(n)]) for s, _, nm, count, _ in data["docs"]]
        asks = [c["task"] for c in J("tests", "scout_cases.json")["cases"]] + ["chase my invoices", "sort out my bills", "fly to the moon"]
        js = "const f=require(process.argv[1]);let s='';process.stdin.on('data',d=>s+=d).on('end',()=>{const i=JSON.parse(s);console.log(JSON.stringify(i.asks.map(a=>{const r=f(a,i.data);return r.jobs.map(j=>j.slug)})))})"
        out = json.loads(subprocess.run(["node", "-e", js, os.path.join(ROOT, "site_src", "find.js")], input=json.dumps({"asks": asks, "data": data}), capture_output=True, text=True, check=True).stdout)
        differ = [(a, m["name"], r[:1]) for a, r in zip(asks, out) for m in [find.find(a, docs)] if m and r[:1] != [m["name"]]]
        self.assertEqual(differ, [])
        self.assertEqual(out[-3][0], "chase-unpaid-invoices"); self.assertEqual(out[-1], [])


if __name__ == "__main__":
    unittest.main()
