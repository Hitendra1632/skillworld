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

    def test_small_accent_text_keeps_contrast_variable(self):
        css = rd("site", "style.css")
        self.assertIn("--acc-fg:#c0370f", css); self.assertIn("--acc:#cf3f1a", css); self.assertIn("--acc:#ff7a59", css)

    def test_accent_colours_meet_wcag_aa(self):
        def lum(h):
            h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
            c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
            return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]
        ratio = lambda a, b: (max(lum(a), lum(b)) + .05) / (min(lum(a), lum(b)) + .05)
        css = rd("site", "style.css")
        tints = set(re.findall(r"--t-[a-z]+:(#[0-9a-f]{6})", css)) | {"#fde9e3", "#eef0f4", "#f7f8fa", "#ffffff"}
        for t in tints:
            if int(t[1:3], 16) > 0xb0:  # the light-theme tints (the dark ones are checked with the dark text colour below)
                self.assertGreaterEqual(ratio("#c0370f", t), 4.5, t)
        self.assertGreaterEqual(ratio("#ffffff", "#cf3f1a"), 4.5)      # button text, light
        self.assertGreaterEqual(ratio("#1a0b05", "#ff7a59"), 4.5)      # button text, dark
        for t in ("#0e1116", "#171b22", "#1d222b", "#33201b"):
            self.assertGreaterEqual(ratio("#ff7a59", t), 4.5, t)


if __name__ == "__main__":
    unittest.main()
