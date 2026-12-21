#!/usr/bin/env python3
"""Tests for autopilots: schema, handoffs, final-set membership, fallbacks, the shared step library, and Phase 5/8 metadata.

Run: python3 tests/test_autopilots.py   (after python3 scripts/autopilots.py)
"""
import copy, glob, json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import autopilots as RC  # noqa: E402

SCHEMA = json.load(open(os.path.join(ROOT, "autopilots", "schema.json")))
LIB = json.load(open(os.path.join(ROOT, "autopilots", "step_library.json")))
DEFS = {p.split(os.sep)[-2]: json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json"))}
BUILT = {r["slug"]: r for r in json.load(open(os.path.join(ROOT, "data", "autopilots.json")))}
WIN = {s["name"] for s in json.load(open(os.path.join(ROOT, "data", "skills.json"))) if s["status"] == "winner"}
AUDIENCES = ["founder", "marketer", "sales", "freelancer", "jobseeker", "analyst", "student", "researcher", "teacher", "creator", "designer", "developer", "pm", "legal-finance", "everyday"]


class Definitions(unittest.TestCase):
    def test_all_valid(self):
        self.assertGreaterEqual(len(DEFS), 12)
        for slug, d in DEFS.items():
            e = RC.expand(d, LIB)
            self.assertEqual(RC.validate(e, SCHEMA, slug) + RC.handoffs(e), [], slug)
            self.assertEqual(d["slug"], slug)

    def test_every_autopilot_has_an_example_and_metadata(self):
        for slug, d in DEFS.items():
            self.assertTrue(os.listdir(os.path.join(ROOT, "autopilots", slug, "examples")), f"{slug}: no worked example")
            for k in ("category", "difficulty"): self.assertIn(k, d, f"{slug}: missing {k}")

    def test_final_set_membership(self):
        for slug, r in BUILT.items():
            for n in r["skills"]: self.assertIn(n, WIN, f"{slug}: {n} not in the final set")

    def test_related_slugs_exist(self):
        for slug, d in DEFS.items():
            for x in d.get("related", []) + d.get("before", []) + [n["autopilot"] for n in d.get("next", [])]:
                self.assertIn(x, DEFS, f"{slug}: unknown autopilot '{x}'")


class Checks(unittest.TestCase):
    def test_handoff_break_is_caught(self):
        d = copy.deepcopy(next(iter(DEFS.values()))); d = RC.expand(d, LIB)
        d["steps"][1]["takes"] = ["never-made.md"]
        self.assertTrue(RC.handoffs(d))

    def test_missing_field_is_caught(self):
        d = copy.deepcopy(next(iter(DEFS.values()))); d.pop("first_prompt")
        self.assertTrue(RC.validate(d, SCHEMA))

    def test_step_library_expands_and_overrides(self):
        r = {"steps": [{"use": "final-copy-edit", "id": "edit", "takes": ["draft"], "produces": "x.md"}]}
        s = RC.expand(r, LIB)["steps"][0]
        self.assertEqual((s["skill"], s["produces"], s["id"]), ("copy-editing", "x.md", "edit"))
        self.assertIn("__missing__", RC.expand({"steps": [{"use": "nope"}]}, LIB)["steps"][0])

    def test_library_skills_are_in_final_set(self):
        for k, st in LIB.items(): self.assertIn(st["skill"], WIN, k)


class Paths(unittest.TestCase):
    def test_graph_has_no_errors(self):
        ALL = {k: RC.expand(v, LIB) for k, v in DEFS.items()}
        self.assertEqual(RC.graph_errors(ALL), [])

    def test_graph_catches_loop_and_bad_feeds(self):
        ALL = {k: RC.expand(copy.deepcopy(v), LIB) for k, v in DEFS.items()}
        a, b = "validate-an-idea", "launch-a-product"
        ALL[b]["next"] = [{"autopilot": a, "why": "x"}]; ALL[a]["next"] = [{"autopilot": b, "why": "x"}]
        self.assertTrue(any("loop" in e for e in RC.graph_errors(ALL)))
        ALL = {k: RC.expand(copy.deepcopy(v), LIB) for k, v in DEFS.items()}
        ALL[a]["next"] = [{"autopilot": b, "why": "x", "feeds": {"nope.md": "product_brief"}}]
        self.assertTrue(any("not one of its outputs" in e for e in RC.graph_errors(ALL)))
        ALL[a]["next"] = [{"autopilot": b, "why": "x", "feeds": {"clarified-idea.md": "nope"}}]
        self.assertTrue(any("does not exist" in e for e in RC.graph_errors(ALL)))

    def test_paths(self):
        paths = json.load(open(os.path.join(ROOT, "paths.json")))
        self.assertGreaterEqual(len(paths), 6)
        for p in paths:
            self.assertGreaterEqual(len(p["autopilots"]), 3, p["slug"])
            for x in p["autopilots"]: self.assertIn(x, BUILT, f"{p['slug']}: {x}")
        built = json.load(open(os.path.join(ROOT, "data", "paths.json")))
        self.assertEqual(len(built), len(paths))

    def test_every_autopilot_is_in_a_section_and_featured_exist(self):
        self.assertTrue(all(r.get("category") for r in BUILT.values()))
        self.assertGreaterEqual(sum(1 for r in BUILT.values() if r.get("featured")), 3)

    def test_conductor_suggests_next_max_two_and_never_auto_starts(self):
        md = open(os.path.join(ROOT, "autopilots", "validate-an-idea", "SKILL.md")).read()
        self.assertEqual(md.count("Next, you could run"), 2); self.assertIn("never start it without a yes", md)


class Rename(unittest.TestCase):
    """Recipes became autopilots. The old names must keep working for one release."""

    def test_conductor_names_and_triggers(self):
        for slug in BUILT:
            md = open(os.path.join(ROOT, "autopilots", slug, "SKILL.md")).read()
            self.assertTrue(md.startswith(f"---\nname: autopilot-{slug}\n"), slug)
            self.assertIn(f"/autopilot {slug}", md); self.assertIn(f"run the {slug} recipe", md)   # old phrase stays as a trigger

    def test_old_conductor_zip_is_a_copy_of_the_new_one(self):
        for slug, r in BUILT.items():
            old = os.path.join(ROOT, os.path.dirname(r["conductor_zip"]), f"recipe-{slug}.zip")
            self.assertEqual(open(old, "rb").read(), open(os.path.join(ROOT, r["conductor_zip"]), "rb").read(), slug)

    def test_old_next_key_is_still_read(self):
        old = {"steps": [], "next": [{"recipe": "brand-kit", "why": "x"}]}
        self.assertEqual(RC.expand(old, LIB)["next"][0]["autopilot"], "brand-kit")
        self.assertNotIn("recipe", RC.expand(old, LIB)["next"][0])

    def test_old_definition_file_name_is_found(self):
        self.assertTrue(RC.def_path("brand-kit").endswith("autopilot.json"))
        self.assertIsNone(RC.def_path("no-such-autopilot"))

    def test_old_site_urls_redirect(self):
        site = os.path.join(ROOT, "site")
        if not os.path.isdir(site): self.skipTest("site not built")
        for slug in list(BUILT)[:5]:
            html = open(os.path.join(site, "recipes", slug, "index.html")).read()
            self.assertIn(f"../../autopilots/{slug}/", html); self.assertIn("http-equiv=\"refresh\"", html)
            self.assertTrue(os.path.exists(os.path.join(site, "autopilots", slug, "index.html")))
            self.assertTrue(os.path.exists(os.path.join(site, "downloads", "recipes", f"recipe-{slug}.zip")))
        self.assertTrue(os.path.exists(os.path.join(site, "downloads", "recipes.tsv")))


class Coverage(unittest.TestCase):
    def test_enough_autopilots(self):
        print(f"\n{len(BUILT)} autopilots built")
        self.assertGreaterEqual(len(BUILT), 30)

    def test_audience_counts_reported(self):
        counts = {a: sum(1 for r in BUILT.values() if r["audience"] == a) for a in AUDIENCES}
        print("per audience:", {k: v for k, v in counts.items() if v})


if __name__ == "__main__":
    unittest.main(verbosity=1)
