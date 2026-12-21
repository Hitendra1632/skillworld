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
            errs = RC.validate(e, SCHEMA, slug) + RC.handoffs(e)
            self.assertEqual(errs, [], slug)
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


def good_checks():
    return [{"id": "report-saved", "check": "The file report.md exists and is not empty.", "how_to_check": "ls -l report.md"},
            {"id": "no-open-markers", "check": "No [to confirm] marker is left unmarked in report.md.", "how_to_check": "grep -c '\\[to confirm\\]' report.md", "kind": "content"},
            {"id": "word-count", "check": "report.md has between 300 and 600 words.", "how_to_check": "wc -w report.md"}]


class DoneWhen(unittest.TestCase):
    """Part 2: every autopilot carries 3-8 objective, checkable done_when checks."""

    def test_schema_requires_done_when(self):
        self.assertIn("done_when", SCHEMA["required"])
        dw = SCHEMA["properties"]["done_when"]
        self.assertEqual((dw["minItems"], dw["maxItems"]), (3, 8))
        self.assertEqual(set(dw["items"]["required"]), {"id", "check", "how_to_check"})

    def test_every_autopilot_has_valid_done_when(self):
        for slug, d in DEFS.items(): self.assertEqual(RC.done_when_errors(d, slug), [], slug)

    def test_valid_checks_pass(self):
        self.assertEqual(RC.done_when_errors({"done_when": good_checks()}), [])
        self.assertEqual(RC.validate({"done_when": good_checks()}, {"type": "object", "properties": {"done_when": SCHEMA["properties"]["done_when"]}}), [])

    def test_missing_is_caught(self):
        self.assertTrue(any("missing 'done_when'" in e for e in RC.done_when_errors({})))
        d = copy.deepcopy(next(iter(DEFS.values()))); d.pop("done_when", None)
        self.assertTrue(any("done_when" in e for e in RC.validate(d, SCHEMA)))

    def test_count_must_be_3_to_8(self):
        for n in (0, 1, 2, 9):
            checks = [dict(good_checks()[0], id=f"check-{i}") for i in range(n)]
            self.assertTrue(any("3-8" in e for e in RC.done_when_errors({"done_when": checks})), n)
        for n in (3, 8):
            checks = [dict(good_checks()[0], id=f"check-{i}") for i in range(n)]
            self.assertEqual(RC.done_when_errors({"done_when": checks}), [], n)
        too_many = [dict(good_checks()[0], id=f"check-{i}") for i in range(9)]
        self.assertTrue(any("at most 8" in e for e in RC.validate({"done_when": too_many}, {"type": "object", "properties": {"done_when": SCHEMA["properties"]["done_when"]}})))

    def test_duplicate_ids_are_caught(self):
        c = good_checks(); c[1]["id"] = c[0]["id"]
        self.assertTrue(any("duplicate id" in e for e in RC.done_when_errors({"done_when": c})))

    def test_bad_id_is_caught(self):
        c = good_checks(); c[0]["id"] = "Not Kebab"
        self.assertTrue(any("kebab" in e for e in RC.done_when_errors({"done_when": c})))

    def test_empty_strings_are_caught(self):
        for k in ("id", "check", "how_to_check"):
            c = good_checks(); c[0][k] = "   "
            self.assertTrue(any(f"'{k}'" in e for e in RC.done_when_errors({"done_when": c})), k)
            c = good_checks(); c[0].pop(k)
            self.assertTrue(any(f"'{k}'" in e for e in RC.done_when_errors({"done_when": c})), k)

    def test_vague_phrases_are_rejected(self):
        for bad in ("The result looks good to a reader.", "The copy is HIGH QUALITY overall.", "The summary reads well and is polished.", "Output looks   good."):
            c = good_checks(); c[0]["check"] = bad
            self.assertTrue(any("vague" in e for e in RC.done_when_errors({"done_when": c})), bad)
        c = good_checks(); c[0]["check"] = "No placeholder text like 'lorem ipsum' remains in report.md."
        self.assertEqual(RC.done_when_errors({"done_when": c}), [])

    def test_conductor_and_readme_show_done_when(self):
        r = RC.expand(copy.deepcopy(next(iter(DEFS.values()))), LIB); r["done_when"] = good_checks()
        steps = r["steps"]; names = list(dict.fromkeys(s["skill"] for s in steps))
        md = RC.conductor(r, steps, names)
        self.assertIn("## Done when", md); self.assertIn("`no-open-markers`", md); self.assertIn("Check it by: wc -w report.md", md)
        self.assertLess(md.index("## Done when"), md.index("## Output"))
        rd = RC.readme(r, steps, {n: "x" for n in names})
        self.assertIn("## Done when", rd); self.assertIn("`report-saved`", rd)
        r.pop("done_when")
        self.assertNotIn("## Done when", RC.conductor(r, steps, names))

    def test_no_downgrade_switch_remains(self):
        self.assertFalse(hasattr(RC, "ALLOW_MISSING_ENV")); self.assertFalse(hasattr(RC, "allow_missing_done_when"))

    def test_filenames_containing_a_vague_word_are_fine(self):
        c = good_checks(); c[0]["check"] = "polished-draft.md exists and is over 0 bytes."
        self.assertEqual(RC.done_when_errors({"done_when": c}), [])

    def test_split_separates_done_when_errors(self):
        dw, rest = RC.split_done_when(["a: missing 'done_when'", "b: too short", "x.done_when[0]: bad"])
        self.assertEqual((len(dw), rest), (2, ["b: too short"]))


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
