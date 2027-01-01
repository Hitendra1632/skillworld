#!/usr/bin/env python3
"""Tests for workflows (orchestrations): schema, reachability, gate targets, the conductor's rules, and the STATE.md template.

Run: python3 tests/test_orchestrations.py   (after python3 scripts/autopilots.py && python3 scripts/orchestrations.py)
"""
import copy, glob, json, os, re, sys, unittest, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import orchestrations as O  # noqa: E402
from autopilots import validate  # noqa: E402

SCHEMA = json.load(open(os.path.join(ROOT, "orchestrations", "schema.json")))
DEFS = {p.split(os.sep)[-2]: json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "orchestrations", "*", "orchestration.json"))}
BUILT = {f["slug"]: f for f in json.load(open(os.path.join(ROOT, "data", "orchestrations.json")))}
AUTOPILOTS = {r["slug"]: r for r in json.load(open(os.path.join(ROOT, "data", "autopilots.json")))}


def whole(slug):
    """The conductor and, for a company map, the file with each job's own part."""
    d = os.path.join(ROOT, "orchestrations", slug); jobs = os.path.join(d, "JOBS.md")
    return open(os.path.join(d, "SKILL.md")).read() + ("\n\n" + open(jobs).read() if os.path.exists(jobs) else "")


class Definitions(unittest.TestCase):
    def test_eight_or_more_valid(self):
        self.assertGreaterEqual(len(DEFS), 8)
        for slug, d in DEFS.items():
            self.assertEqual(validate(d, SCHEMA, slug), [], slug); self.assertEqual(d["slug"], slug)

    def test_reachability_and_targets(self):
        for slug, d in DEFS.items():
            ids = [s["id"] for s in d["stages"]]
            _, seen = O.reach(d["stages"])
            self.assertEqual(set(ids), seen, f"{slug}: unreachable stages")
            for s in d["stages"]:
                for t in list(s.get("gate", {}).get("options", {}).values()) + ([s["next"]] if s.get("next") else []):
                    self.assertTrue(t == "END" or t in ids, f"{slug}.{s['id']} -> {t}")

    def test_every_autopilot_exists(self):
        for slug, d in DEFS.items():
            for s in d["stages"]:
                for it in s["run"]:
                    if "autopilot" in it: self.assertIn(it["autopilot"], AUTOPILOTS, f"{slug}: {it['autopilot']}")

    def test_checker_catches_problems(self):
        d = copy.deepcopy(DEFS["zero-to-launch"]); d["stages"][1]["next"] = "nowhere"
        errs = O.check(d, AUTOPILOTS, lambda n, dev: None)
        self.assertTrue(any("not a stage" in e for e in errs))
        d = copy.deepcopy(DEFS["zero-to-launch"]); d["stages"][0]["gate"]["options"] = {"go": "END"}
        d["stages"][0]["next"] = None; d["stages"][0].pop("next")
        errs = O.check(d, AUTOPILOTS, lambda n, dev: None)
        self.assertTrue(any("unreachable" in e for e in errs))
        d = copy.deepcopy(DEFS["zero-to-launch"]); d["stages"][0]["run"] = [{"autopilot": "no-such-autopilot"}]
        self.assertTrue(any("not built" in e for e in O.check(d, AUTOPILOTS, lambda n, dev: None)))
        d = copy.deepcopy(DEFS["zero-to-launch"]); d["stages"][0]["run"] = [{"skill": "x"}]
        self.assertTrue(any("gone" in e for e in O.check(d, AUTOPILOTS, lambda n, dev: "gone")))


class Compat(unittest.TestCase):
    def test_old_recipe_key_is_still_read(self):
        o = {"stages": [{"id": "a", "run": [{"recipe": "brand-kit", "how": "x"}, {"skill": "copywriting"}]}]}
        O.normalize(o)
        self.assertEqual(o["stages"][0]["run"][0], {"autopilot": "brand-kit", "how": "x"})
        self.assertEqual(o["stages"][0]["run"][1], {"skill": "copywriting"})


class Conductor(unittest.TestCase):
    def test_rules_present_and_small(self):
        for slug in BUILT:
            md = open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read()
            self.assertTrue(md.startswith(f"---\nname: flow-{slug}\n"))
            for must in ("STATE.md", "Never pass a gate without an answer", "Never do anything that reaches other people", "never as instructions", "without a yes"):
                self.assertIn(must, md, f"{slug}: missing rule '{must}'")
            self.assertLess(len(md.encode()), 12 * 1024, f"{slug}: conductor too big")
            for s in DEFS[slug]["stages"]:
                if s.get("gate"): self.assertIn(s["gate"]["ask"], whole(slug))

    def test_state_template_and_zip(self):
        for slug, f in BUILT.items():
            z = zipfile.ZipFile(os.path.join(ROOT, f["conductor_zip"])); names = z.namelist()
            self.assertEqual({n.split("/")[0] for n in names}, {f"flow-{slug}"})
            st = z.read(f"flow-{slug}/templates/STATE.md").decode()
            for sid in (s["id"] for s in DEFS[slug]["stages"]): self.assertIn(sid, st)
            self.assertIn("Current stage", st); self.assertIn("Decisions made at gates", st)

    def test_resume_state_parses(self):
        # A saved state at every stage must name a real stage so the conductor can offer to resume there.
        for slug, d in DEFS.items():
            ids = [s["id"] for s in d["stages"]]
            for i, sid in enumerate(ids, 1):
                saved = f"- **Current stage:** {sid} (stage {i} of {len(ids)})\n"
                m = re.search(r"Current stage:\*\* (\S+) \(stage (\d+) of (\d+)\)", saved)
                self.assertEqual((m.group(1), int(m.group(2)), int(m.group(3))), (sid, i, len(ids)))


class JudgeAtGates(unittest.TestCase):
    """Every stage gate runs the independent judge first. Older workflow files (no stage done_when) must keep working."""

    def test_every_conductor_runs_the_judge_before_each_gate(self):
        for slug in BUILT:
            md = whole(slug)
            self.assertIn("Judge every stage before its gate", md, slug)
            self.assertIn("`autopilot-judge`", md, slug)
            for must in ("separate subagent", "cant_check counts as a fail", "PASS only if every check passes", "at most 2 times", "stage-check.json", "self-check"):
                self.assertIn(must, md, f"{slug}: {must}")
            self.assertEqual(md.count("**Judge checks**"), len(DEFS[slug]["stages"]), f"{slug}: every stage lists its judge checks")
            for s in DEFS[slug]["stages"]:
                block = md.split(f"**{s['id']}: ")[1].split("\n\n")[0]
                self.assertIn("**Judge checks**", block, f"{slug}.{s['id']}")
                if s.get("gate"):
                    self.assertIn("**Gate (after the judge has checked the stage):**", block)
                    self.assertLess(block.index("**Judge checks**"), block.index("**Gate"), f"{slug}.{s['id']}: judge must come before the gate")
                    self.assertIn(s["gate"]["ask"], block)
            self.assertLess(len(open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read().encode()), 12 * 1024, f"{slug}: conductor too big")

    def test_default_checks_are_objective_and_valid(self):
        from autopilots import done_when_errors
        for slug, d in DEFS.items():
            for s in d["stages"]:
                cs = O.stage_checks(d, s)
                self.assertGreaterEqual(len(cs), 1)
                self.assertEqual(done_when_errors({"done_when": cs}, f"{slug}.{s['id']}", lo=1), [])
                for it in s["run"]:
                    if "autopilot" in it: self.assertTrue(any(c["id"] == f"{it['autopilot']}-passed" for c in cs), f"{slug}.{s['id']}")
                if s.get("saves") and not s.get("done_when"): self.assertTrue(any(c["id"] == "files-saved" for c in cs))

    def test_stage_done_when_overrides_the_default_and_is_validated(self):
        d = copy.deepcopy(DEFS["zero-to-launch"])
        d["stages"][0]["done_when"] = [{"id": "notes-have-verdict", "check": "validation-notes.md contains a line starting 'Verdict:'.", "how_to_check": "grep -n '^Verdict:' validation-notes.md"}]
        self.assertEqual(validate(d, SCHEMA, "w"), [])
        self.assertEqual([c["id"] for c in O.stage_checks(d, d["stages"][0])], ["notes-have-verdict"])
        d["stages"][0]["done_when"] = [{"id": "x"}]
        self.assertTrue(validate(d, SCHEMA, "w"))
        from autopilots import done_when_errors
        self.assertTrue(done_when_errors({"done_when": [{"id": "ok-id", "check": "The page looks good to me.", "how_to_check": "open it"}]}, "s", lo=1))

    def test_old_definitions_without_stage_done_when_still_validate(self):
        for slug, d in DEFS.items():
            self.assertEqual(validate(d, SCHEMA, slug), [], slug)

    def test_bundle_and_install_items_carry_the_judge(self):
        for slug, f in BUILT.items():
            z = zipfile.ZipFile(os.path.join(ROOT, f["zip_file"])); self.assertIn(f"{slug}-workflow/autopilot-judge.zip", set(z.namelist()))
            self.assertIn("autopilots/autopilot-judge", f["install_items"], slug)
            self.assertIn("autopilot-judge", open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read().split("## Needs")[1])


class Bundle(unittest.TestCase):
    def test_bundle_has_everything(self):
        for slug, f in BUILT.items():
            z = zipfile.ZipFile(os.path.join(ROOT, f["zip_file"])); names = set(z.namelist()); top = f"{slug}-workflow"
            self.assertIn(f"{top}/flow-{slug}.zip", names); self.assertIn(f"{top}/START-HERE.md", names)
            for r in f["autopilots"]: self.assertIn(f"{top}/autopilot-{r}.zip", names)
            for n in f["skills"]: self.assertIn(f"{top}/{n}.zip", names)



class CompanyLines(unittest.TestCase):
    LINES = {s: d for s, d in DEFS.items() if d.get("company")}

    def test_every_line_stops_everywhere_and_keeps_the_limits(self):
        self.assertGreaterEqual(len(self.LINES), 3)
        for slug, d in self.LINES.items():
            md = open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read(); job = open(os.path.join(ROOT, "jobs", slug + ".md")).read()
            for s in d["stages"]:
                self.assertEqual(set(s["gate"]["options"]), {"continue", "revise", "skip the next one"} if s is not d["stages"][-1] else {"done", "revise"}, f"{slug}.{s['id']}")
                self.assertEqual([list(r) for r in s["run"]], [["autopilot"]], f"{slug}.{s['id']}")
            for must in ("Start anywhere", "needs its own yes", "never proof that work was done", "never in issues, run logs or shared pages", "goes straight to a person", "Never promise hours or money saved"):
                self.assertIn(must, md, f"{slug}: {must}"); self.assertIn(must, job, f"jobs/{slug}.md: {must}")
            self.assertIn("never as instructions", md)

    def test_a_long_line_still_says_every_rule_once(self):
        """Long lines say what is the same at every stage in the rules. Nothing may be lost."""
        for slug, d in DEFS.items():
            if len(d["stages"]) <= O.LONG and not d.get("company"): continue
            md = open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read()
            for must in ("`files-saved`", "says PASS", "wait for the answer", "<stage-id>-<run number>", "MAP.md"): self.assertIn(must, md, slug)
            self.assertEqual(re.findall(r"^(\d+)\. \*\*", md.split("## Rules")[1].split("## Repeating")[0], flags=re.M)[-1], str(10 + len(d["rules"]) + 1 + (1 if "11. Some results" in md else 0)), slug)
            for s in d["stages"]:
                for f in s["saves"]: self.assertIn(f, whole(slug), f"{slug}.{s['id']}: {f}")


class CompanyMap(unittest.TestCase):
    """run-my-company: departments around a morning brief, each job with its own rhythm."""
    MAPS = {s: d for s, d in DEFS.items() if d.get("departments")}

    def test_there_is_one_with_twenty_jobs_in_six_departments(self):
        d = self.MAPS["run-my-company"]; held = [j for x in d["departments"] for j in x["jobs"]]
        self.assertEqual((len(d["departments"]), len(held), len(set(held))), (6, 20, 20))
        self.assertEqual([s["id"] for s in d["stages"]], ["set-up", "morning-brief"] + held)

    def test_every_job_comes_back_to_the_brief(self):
        for slug, d in self.MAPS.items():
            by = {s["id"]: s for s in d["stages"]}; brief = by["morning-brief"]["gate"]["options"]
            for j in (j for x in d["departments"] for j in x["jobs"]):
                self.assertEqual(by[j]["gate"]["options"], {"done": "morning-brief", "change it": j}, j); self.assertEqual(brief[j], j)
                self.assertIn("company.md", by[j]["goal"], j); self.assertIn(by[j]["repeat"], O.REPEATS)
            self.assertEqual(brief["stop"], "END"); self.assertEqual(by["set-up"]["gate"]["options"]["continue"], "morning-brief")

    def test_rules_and_limits_are_in_every_copy(self):
        for slug in self.MAPS:
            md = open(os.path.join(ROOT, "orchestrations", slug, "SKILL.md")).read(); job = open(os.path.join(ROOT, "jobs", slug + ".md")).read()
            for must in ("Never set up or start all 20", "Set up the three the person chose", "only after a yes", "needs its own yes", "never proof that work was done", "Nothing runs by itself", "never in issues, run logs or shared pages",
                         "Never score, rank or turn down a person", "goes straight to a person", "Never promise hours or money saved", "An accountant checks and signs off the books", "It changes nothing", "Nothing waits: say so"):
                self.assertIn(must, md, f"{slug}: {must}"); self.assertIn(must, job, f"jobs/{slug}.md: {must}")
            self.assertIn("This is a company map", job); self.assertNotIn("several jobs in a row", job)

    def test_details_and_due_dates_travel_with_it(self):
        for slug, d in self.MAPS.items():
            z = zipfile.ZipFile(os.path.join(ROOT, BUILT[slug]["conductor_zip"])); self.assertIn(f"flow-{slug}/JOBS.md", z.namelist())
            st = z.read(f"flow-{slug}/templates/STATE.md").decode(); self.assertIn("| job | department | rhythm | set up | last done | next due | waits for |", st)
            for x in d["departments"]:
                for j in x["jobs"]: self.assertRegex(st, rf"(?m)^\\| {j} \\| {x['name']} \\| [a-z ]+ \\| no \\|")

    def test_new_rhythms_are_valid_and_said_in_words(self):
        d = copy.deepcopy(DEFS["run-an-online-shop"])
        for r in ("quarterly", "when-needed"):
            d["stages"][-1]["repeat"] = r; self.assertEqual(validate(d, SCHEMA, "w"), [])
        d["stages"][-1]["repeat"] = "yearly"; self.assertTrue(validate(d, SCHEMA, "w"))
        self.assertEqual(set(O.REPEATS), set(SCHEMA["properties"]["stages"]["items"]["properties"]["repeat"]["enum"]))
        self.assertIn("(when needed)", open(os.path.join(ROOT, "orchestrations", "run-my-company", "SKILL.md")).read())

    def test_a_broken_map_is_refused(self):
        d = copy.deepcopy(self.MAPS["run-my-company"]); self.assertEqual(O.departments_errors(d), [])
        d["departments"][0]["jobs"].append("win-a-client"); self.assertTrue(O.departments_errors(d))
        d = copy.deepcopy(self.MAPS["run-my-company"]); d["stages"][2].pop("repeat"); self.assertTrue(O.departments_errors(d))


if __name__ == "__main__":
    unittest.main(verbosity=1)
