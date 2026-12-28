#!/usr/bin/env python3
"""Tests for the autopilot cards, the health line, the old /recipes/ redirects and the README blocks (scripts/build_site.py).

Needs a built site (python3 scripts/build_site.py) for the checks on site/; those are skipped if site/ is missing.
Run: python3 tests/test_site.py
"""
import json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import build_site as B  # noqa: E402

SITE = os.path.join(ROOT, "site")


def rd(*p):
    with open(os.path.join(ROOT, *p), encoding="utf-8") as f: return f.read()


def autopilots():
    return json.loads(rd("data", "autopilots.json"))


class HealthLine(unittest.TestCase):
    def setUp(self):
        self.old = dict(B.HEALTH); B.HEALTH.clear()

    def tearDown(self):
        B.HEALTH.clear(); B.HEALTH.update(self.old)

    def test_no_reports_is_honest(self):
        self.assertIn("No reports yet", B.health_line("pricing-page"))
        self.assertNotIn("0 of 0", B.health_line("pricing-page"))
        self.assertEqual(B.health_text("pricing-page"), "No reports yet")

    def test_counts_come_from_the_health_file(self):
        B.HEALTH["pricing-page"] = {"reported_runs": 4, "passes": 3}
        self.assertIn("Works 3 of 4 reported runs", B.health_line("pricing-page"))
        B.HEALTH["pricing-page"] = {"reported_runs": 1, "passes": 1}
        self.assertIn("Works 1 of 1 reported run<", B.health_line("pricing-page"))

    def test_html_is_escaped_in_the_start_line(self):
        self.assertIn("/autopilot a-b", B.start_line("a-b"))
        self.assertIn('data-copy="/autopilot a-b"', B.start_line("a-b"))


class Card(unittest.TestCase):
    def test_card_has_every_required_part(self):
        rc = autopilots()[0]
        card = B.autopilot_card(rc)
        self.assertIn(rc["title"].replace("&", "&amp;").replace("'", "&#x27;"), card)
        self.assertIn("You get:", card)
        self.assertIn("Skills used", card)
        used = list(dict.fromkeys(s["skill"] for s in rc["steps"]))
        for sk in used[:3]:
            self.assertIn(f"<li>{sk}</li>", card)
        for sk in used[3:]:
            self.assertNotIn(f"<li>{sk}</li>", card)
        if len(used) > 3: self.assertIn(f"+{len(used) - 3} more", card)
        self.assertIn("health", card)
        self.assertIn(f"/autopilot {rc['slug']}", card)

    def test_readme_blocks_cover_every_autopilot(self):
        aps = autopilots()
        secs, _ = B.plan_sections(aps)
        paths = json.loads(rd("data", "paths.json"))
        flows = json.loads(rd("data", "orchestrations.json"))
        blocks = B.readme_blocks(aps, secs, paths, flows)
        for rc in aps:
            self.assertIn(f"`/autopilot {rc['slug']}`", blocks["autopilots"], rc["slug"])
        self.assertEqual(blocks["autopilots"].count("`/autopilot "), len(aps))
        self.assertEqual(len(blocks["paths"].splitlines()), len(paths))
        self.assertEqual(len(blocks["workflows"].splitlines()), len(flows) + 2)


class ReadmeFiles(unittest.TestCase):
    def test_hero_and_how_it_works(self):
        for rel in (("README.md",), ("docs", "README.head.md")):
            t = rd(*rel)
            self.assertIn("World's best skills. Updated every day.", t)
            self.assertIn("Skills are tools. Autopilots do the job.", t)
            self.assertLess(t.index("World's best skills"), t.index("Skills are tools"))
            self.assertIn("## How autopilots work", t)
            steps = t.split("## How autopilots work")[1].split("## ")[0]
            self.assertEqual(len(re.findall(r"^\d\. \*\*", steps, flags=re.M)), 4)
            for name in ("autopilots", "paths", "workflows"):
                self.assertIn(f"<!-- BEGIN {name} -->", t); self.assertIn(f"<!-- END {name} -->", t)

    def test_readme_lists_every_autopilot_once(self):
        t = rd("README.md").split("<!-- BEGIN autopilots -->")[1].split("<!-- END autopilots -->")[0]
        for rc in autopilots():
            self.assertEqual(t.count(f"`/autopilot {rc['slug']}`"), 1, rc["slug"])


@unittest.skipUnless(os.path.isdir(SITE), "site/ not built")
class BuiltSite(unittest.TestCase):
    def test_home_has_autopilots_before_skills(self):
        h = rd("site", "browse.html")
        self.assertLess(h.index('id="autopilots"'), h.index('id="browse"'))
        self.assertLess(h.index('id="autopilots"'), h.index('id="workflows"'))
        self.assertIn("Pick a job.", h); self.assertIn("AI does it with you.", h)
        self.assertIn("How autopilots work", h)
        for rc in autopilots():
            self.assertIn(f'aria-label="Copy the prompt for /autopilot {rc["slug"]}"', h, rc["slug"])
        self.assertIn("No reports yet", h)

    def test_autopilot_page_has_start_and_health(self):
        for rc in autopilots():
            p = rd("site", "autopilots", rc["slug"], "index.html")
            self.assertIn(f'/main/autopilots/{rc["slug"]}/SKILL.md', p)
            self.assertIn('class="health', p)

    def test_old_recipe_urls_redirect(self):
        aps = [r["slug"] for r in autopilots()]
        for slug in aps + [""]:
            p = os.path.join(SITE, "recipes", slug, "index.html") if slug else os.path.join(SITE, "recipes", "index.html")
            self.assertTrue(os.path.exists(p), slug)
            t = rd(os.path.relpath(p, ROOT))
            self.assertIn('http-equiv="refresh"', t); self.assertIn("autopilots", t)
        self.assertTrue(os.path.exists(os.path.join(SITE, "downloads", "recipes", aps[0] + ".zip")))

    def test_live_colours_pass_the_contrast_check(self):
        sys.path.insert(0, os.path.join(ROOT, "autopilots", "_palette"))
        import check_palette as P
        css = rd("site_src", "style.css")
        palette = {}
        for mode, start in (("light", ":root{--bg:"), ("dark", "[data-theme=dark]{--bg:")):
            block = next(l for l in css.split("\n") if l.startswith(start))
            v = dict(re.findall(r"--([a-z-]+):(#[0-9a-f]{6})", block))
            palette[mode] = {"base": v["bg"], "surface": v["surface"], "ink": v["ink"], "muted": v["mut"], "support": v["support"], "accent": v["acc"],
                             "accent_ink": v["acc-ink"], "accent_text": v["acc-fg"], "field": v["field"], "focus": v["acc"]}
            for soft in ("acc-soft", "tint"):   # labels and tinted boxes carry body text and accent text
                for fg in ("ink", "acc-fg", "support"):
                    self.assertGreaterEqual(P.ratio(v[fg], v[soft]), 4.5, f"{mode}: {fg} on {soft}")
        self.assertEqual([(m, w, round(r, 2)) for m, w, r, _, ok in P.check(palette) if not ok], [])
        # The ruby parts are the same in both modes: text on the darkest and the lightest part of each, and on the darkest part of the button.
        r = dict(re.findall(r"--([a-z-]+):(#[0-9a-f]{6})", next(l for l in css.split("\n") if l.startswith(":root{--glow:"))))
        for fg, grounds in (("on-ruby", ("ruby", "glow", "band", "foot", "card-a", "card-b")), ("on-ruby-mut", ("ruby", "glow", "band", "foot")),
                            ("gold-hi", ("band",)), ("draw", ("card-a", "card-b")), ("on-gold", ("gold", "gold-hi", "gold-lo"))):
            for bg in grounds: self.assertGreaterEqual(P.ratio(r[fg], r[bg]), 4.5, f"{fg} on {bg}")

    def test_no_fixed_colour_outside_the_variables(self):
        colour = re.compile(r"#[0-9a-fA-F]{8}\b|#[0-9a-fA-F]{6}\b|#[0-9a-fA-F]{3}\b|rgba?\(|hsl\(")
        for name in ("style.css", "simple.css", "home.css"):
            for line in rd("site_src", name).split("\n"):
                if line.startswith((":root{", "[data-theme=dark]{", "/*")): continue
                self.assertEqual(colour.findall(line), [], f"{name}: {line[:90]}")
        for line in rd("viewer", "index.html").split("</style>")[0].split("\n"):
            if not line.startswith((":root{", "@media(prefers-color-scheme:dark){:root{")): self.assertEqual(colour.findall(line), [], line[:90])
        v = dict(re.findall(r"--([a-z-]+):(#[0-9a-f]{6})", next(l for l in rd("site_src", "style.css").split("\n") if l.startswith(":root{--glow:"))))
        builder = rd("scripts", "build_site.py")
        self.assertEqual(set(re.findall(r'(?<![&\w])#[0-9a-fA-F]{6}\b', builder)), {v["ruby"]})        # the browser's theme colour
        self.assertEqual(set(re.findall(r"%23([0-9a-f]{6}|fff)", builder)), {v["card-b"][1:], v["gold"][1:]})   # the tab icon
        for name in ("home_page.py", "plain_pages.py"): self.assertEqual(colour.findall(rd("scripts", name).replace("url(#", "url(")), [], name)
        self.assertEqual(colour.findall(rd("site_src", "map.svg")), [])


if __name__ == "__main__":
    unittest.main()
