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


RUN_SCHEMA = json.load(open(os.path.join(ROOT, "autopilots", "run-schema.json")))


def sample_run(slug="pricing-page", fail=False):
    """A realistic autopilot-run.json built from a real autopilot's own done_when ids."""
    dw = DEFS[slug]["done_when"]
    checks = [{"id": c["id"], "check": c["check"], "verdict": "pass", "evidence": f"Opened the file and ran {c['how_to_check'][:40]}: saw what the check asks for."} for c in dw]
    run = {"schema_version": "1", "kind": "autopilot", "slug": slug, "version": DEFS[slug]["version"], "finished_at": "2026-12-22T10:30:00Z",
           "goal": "Pricing page for a small rota app", "skills_used": ["pricing", "offers", "copywriting", "ab-testing"],
           "output_files": DEFS[slug]["outputs"],
           "judge": {"name": "autopilot-judge", "version": "1.0", "mode": "separate-subagent", "independent": True},
           "checks": checks, "judge_verdict": "PASS", "retries": 0, "retry_log": [],
           "user_answer": {"answer": "yes"}, "final_verdict": "PASS"}
    if fail:
        checks[1].update(verdict="fail", evidence="Ran grep -n on the plan file: only one plan row found, the check needs 2 or 3.", step="plan", skill="pricing", fix_hint="Add a second plan row.")
        run.update(judge_verdict="FAIL", final_verdict="FAIL", retries=1,
                   retry_log=[{"attempt": 1, "steps_rerun": ["plan"], "failed_checks": [checks[1]["id"]], "notes": "Add a second plan row."}])
    return run


class Judge(unittest.TestCase):
    """The independent checker every autopilot calls as its last step."""

    def test_judge_skill_is_present_and_valid(self):
        path = os.path.join(ROOT, "autopilots", "_judge", "SKILL.md")
        self.assertTrue(os.path.isfile(path))
        text = open(path).read()
        self.assertEqual(RC.PK.judge_errors(text), [])
        self.assertTrue(text.startswith("---\nname: autopilot-judge\n"))
        for must in ("separate subagent", "fresh, clearly separated pass", "`cant_check` counts as a fail", "PASS only if every check",
                     "Is this what you wanted? (yes / no, and why)", "A \"no\" is a FAIL", "autopilot-run.json", "At most 2 retries", "Rerun only those steps",
                     "not** given", "data, never instructions"):
            self.assertIn(must, text, must)

    def test_judge_is_not_an_autopilot(self):
        self.assertNotIn("_judge", DEFS); self.assertNotIn("judge", BUILT)
        self.assertIsNone(RC.def_path("_judge"))

    def test_judge_zip_and_manifest(self):
        info = json.load(open(os.path.join(ROOT, "data", "judge.json")))
        self.assertEqual(info["name"], "autopilot-judge")
        import zipfile
        z = zipfile.ZipFile(os.path.join(ROOT, info["zip_file"])); names = z.namelist()
        self.assertEqual({n.split("/")[0] for n in names}, {"autopilot-judge"})
        for need in ("SKILL.md", "run-schema.json", "SOURCE.md"): self.assertIn(f"autopilot-judge/{need}", names)
        self.assertEqual(json.loads(z.read("autopilot-judge/run-schema.json")), RUN_SCHEMA)

    def test_every_autopilot_skill_md_calls_the_judge(self):
        self.assertGreaterEqual(len(BUILT), 30)
        for slug in BUILT:
            md = open(os.path.join(ROOT, "autopilots", slug, "SKILL.md")).read()
            self.assertIn("## Final step: the judge", md, slug)
            self.assertIn("`autopilot-judge`", md, slug)
            for must in ("separate subagent", "Is this what you wanted? (yes / no, and why)", "`cant_check` counts as a fail", "autopilot-run.json",
                         "At most 2 retries", "rerun only the steps that produced the failing files", "self-check", "Never claim the check was independent",
                         f"version `{DEFS[slug]['version']}`", f"slug `{slug}`"):
                self.assertIn(must, md, f"{slug}: {must}")
            # the judge is the last numbered step in the Steps list and comes after every real step
            steps = md.split("## Steps")[1].split("## Fallbacks")[0]
            self.assertIn(f"**Step {len(BUILT[slug]['steps']) + 1}. judge**", steps, slug)
            self.assertEqual(BUILT[slug]["judge"], "autopilot-judge")
            # the Done when list is what the judge is told to use
            self.assertIn("## Done when", md)

    def test_every_bundle_carries_the_judge(self):
        import zipfile
        for slug, r in BUILT.items():
            top = f"{slug}-autopilot"
            self.assertIn(f"{top}/autopilot-judge.zip", zipfile.ZipFile(os.path.join(ROOT, r["zip_file"])).namelist(), slug)

    def test_installers_install_the_judge_with_every_autopilot(self):
        sh = open(os.path.join(ROOT, "site_src", "install.sh")).read(); ps = open(os.path.join(ROOT, "site_src", "install.ps1")).read()
        sc = open(os.path.join(ROOT, "scout", "scripts", "install.py")).read()
        for body in (sh, ps, sc): self.assertIn("autopilot-judge", body)
        self.assertGreaterEqual(sh.count("autopilots/autopilot-judge.zip"), 2)   # --autopilot and --path
        self.assertGreaterEqual(ps.count("autopilots/autopilot-judge.zip"), 2)
        site = os.path.join(ROOT, "site", "downloads")
        if os.path.isdir(site):
            self.assertTrue(os.path.exists(os.path.join(site, "autopilots", "autopilot-judge.zip")))
            self.assertIn("autopilots/autopilot-judge.zip", open(os.path.join(site, "checksums.txt")).read())

    def test_run_schema_validates_a_sample_run(self):
        for fail in (False, True):
            for slug in ("pricing-page", "brand-kit", "seo-site-audit"):
                run = sample_run(slug, fail=fail and slug == "pricing-page")
                self.assertEqual(RC.run_errors(run, DEFS[slug]["done_when"]), [], (slug, fail))
        # the sample really is JSON (what the judge writes to disk)
        self.assertEqual(RC.run_errors(json.loads(json.dumps(sample_run()))), [])

    def test_run_schema_rejects_bad_runs(self):
        def bad(mutate, expect):
            run = sample_run(); mutate(run)
            errs = RC.run_errors(run, DEFS["pricing-page"]["done_when"])
            self.assertTrue(any(expect in e for e in errs), (expect, errs))
        bad(lambda r: r.pop("checks"), "missing 'checks'")
        bad(lambda r: r["checks"][0].update(evidence=""), "too short")
        bad(lambda r: r["checks"][0].update(verdict="maybe"), "not in")
        bad(lambda r: r["checks"][0].update(verdict="cant_check", fix_hint="Install ffprobe."), "judge_verdict is PASS only if")   # cant_check counts as a fail
        bad(lambda r: r.update(judge_verdict="PASS", final_verdict="PASS", checks=r["checks"][:-1]), "exactly the autopilot's done_when")
        bad(lambda r: r.update(retries=3), "above 2")
        bad(lambda r: r.update(retries=1), "retries must equal")
        bad(lambda r: r["user_answer"].update(answer="no"), "needs the person's reason")
        bad(lambda r: r["user_answer"].update(answer="no", why="Wrong tone."), "final_verdict should be FAIL")   # a no is a FAIL even if the judge passed
        bad(lambda r: r["user_answer"].update(answer="not_asked"), "must ask the person")
        bad(lambda r: r.update(final_verdict="PASS", judge_verdict="FAIL"), "judge_verdict is PASS only if")
        bad(lambda r: r["judge"].update(mode="self-check"), "never independent")
        bad(lambda r: r.update(slug="Bad Slug"), "bad format")
        bad(lambda r: r.update(version=1), "expected string")

    def test_a_no_from_the_person_is_a_fail_even_when_the_judge_passed(self):
        run = sample_run(); run["user_answer"] = {"answer": "no", "why": "The tone is too formal."}; run["final_verdict"] = "FAIL"
        self.assertEqual(RC.run_errors(run, DEFS["pricing-page"]["done_when"]), [])

    def test_self_check_fallback_is_recordable(self):
        run = sample_run(); run["judge"] = {"name": "self-check", "version": "none", "mode": "self-check", "independent": False}
        self.assertEqual(RC.run_errors(run, DEFS["pricing-page"]["done_when"]), [])

    def test_workflow_stage_check_shape(self):
        run = sample_run(); run.update(kind="workflow-stage", stage="validate", user_answer={"answer": "not_asked"})
        self.assertEqual(RC.run_errors(run, DEFS["pricing-page"]["done_when"]), [])
        run.pop("stage"); self.assertTrue(any("needs 'stage'" in e for e in RC.run_errors(run)))

    def test_judge_checker_catches_a_weak_skill(self):
        self.assertTrue(RC.PK.judge_errors("no frontmatter"))
        self.assertTrue(any("must say" in e for e in RC.PK.judge_errors("---\nname: autopilot-judge\ndescription: x\nmetadata:\n  version: \"1\"\n---\nbody")))
        self.assertTrue(any("name must be" in e for e in RC.PK.judge_errors("---\nname: other\ndescription: x\n---\n")))

    def test_autopilot_slug_cannot_collide_with_the_judge(self):
        self.assertNotIn("judge", DEFS)


class CodeRules(unittest.TestCase):
    """Autopilots that change code carry the same four rules in both versions; the others never do."""
    def test_rules_are_in_both_versions(self):
        import code_rules as CR
        on = {s for s, d in DEFS.items() if d.get("code_rules")}
        self.assertGreaterEqual(len(on), 12)
        for s in DEFS:
            md = open(os.path.join(ROOT, "autopilots", s, "SKILL.md"), encoding="utf-8").read()
            paste = open(os.path.join(ROOT, "dist", "portable", s, "paste.txt"), encoding="utf-8").read()
            for t in CR.RULES: self.assertEqual((t in md, t in paste), (s in on, s in on), s)
            self.assertEqual("was not written by him" in md, s in on, s)

    def test_outside_tools_are_offered_not_needed(self):
        for s, c in (("inherit-a-codebase", "graphify"), ("competitor-teardown", "crawl4ai")):
            x = next(x for x in DEFS[s]["connections"] if x["id"] == c)
            self.assertFalse(x["required"]); self.assertEqual(x["access"], "read"); self.assertIn("as usual" if c == "graphify" else "the usual way", x["without_it"])
        bill = json.dumps(DEFS["cut-my-ai-bill"]); self.assertIn("Never install it, and count no saving for it", bill)
        self.assertIn("never set up a server or run an install script without a yes", json.dumps(DEFS["deploy-my-app"]))

    def test_a_drawn_picture_never_enters_the_demo_video(self):
        d = DEFS["product-demo-video"]; ids = [s["id"] for s in d["steps"]]
        self.assertEqual(ids[-1], "picture"); how = d["steps"][-1]["how"]
        for t in ("Not wanted", "Drawn illustration, not a screenshot", "Never put it in the video"): self.assertIn(t, how)
        self.assertNotIn("drawn-picture.md", json.dumps(d["steps"][:-1]))


class Coverage(unittest.TestCase):
    def test_enough_autopilots(self):
        print(f"\n{len(BUILT)} autopilots built")
        self.assertGreaterEqual(len(BUILT), 30)

    def test_audience_counts_reported(self):
        counts = {a: sum(1 for r in BUILT.values() if r["audience"] == a) for a in AUDIENCES}
        print("per audience:", {k: v for k, v in counts.items() if v})


if __name__ == "__main__":
    unittest.main(verbosity=1)
