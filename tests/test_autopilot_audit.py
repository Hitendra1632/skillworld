#!/usr/bin/env python3
"""Tests for scripts/autopilot_audit.py on temporary trees. They do not judge the real autopilots.

Run: python3 tests/test_autopilot_audit.py
"""
import contextlib, copy, io, json, os, shutil, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import autopilot_audit as AU  # noqa: E402


def step(i, produces, takes):
    return {"id": i, "skill": "alpha", "goal": "Do the work.", "takes": takes, "produces": produces, "checkpoint": False, "plain": "Doing the work"}


def autopilot(slug="demo"):
    return {"slug": slug, "title": "Demo", "one_liner": "A demo autopilot for tests.", "audience": "founder", "time_estimate": "10 min",
            "needs": ["nothing"], "inputs": [{"name": "idea", "ask": "Describe your idea.", "required": True}],
            "outputs": ["a.md", "b.md", "c.md"],
            "steps": [step("one", "a.md", ["idea"]), step("two", "b.md", ["a.md"]), step("three", "c.md", ["b.md"])],
            "fallbacks": {}, "first_prompt": "Run it", "version": "1.0.0", "connections": [],
            "done_when": [{"id": "a-exists", "check": "The file a.md exists and is not empty.", "how_to_check": "ls -l a.md"},
                          {"id": "b-exists", "check": "The file b.md exists and is not empty.", "how_to_check": "ls -l b.md"},
                          {"id": "c-exists", "check": "The file c.md exists and is not empty.", "how_to_check": "ls -l c.md"}]}


class Tree(unittest.TestCase):
    def setUp(self):
        self.root = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, self.root)
        with open(os.path.join(ROOT, "autopilots", "schema.json")) as f: self.put("autopilots/schema.json", json.load(f))
        self.put("data/skills.json", [{"name": "alpha", "status": "winner", "risk_flags": [], "excluded": None},
                                      {"name": "cut", "status": "cut-by-cap", "risk_flags": [], "excluded": None},
                                      {"name": "risky", "status": "winner", "risk_flags": ["net"], "excluded": None},
                                      {"name": "banned", "status": "winner", "risk_flags": [], "excluded": "unsafe"},
                                      {"name": "coder", "status": "winner", "risk_flags": [], "excluded": None}])
        self.put("data/cards.json", [{"name": "alpha", "level": "beginner"}, {"name": "coder", "level": "engineer"}])
        self.put("data/autopilots_review.json", [])
        self.put("paths.json", [{"slug": "p", "autopilots": ["demo", "other"]}])

    def put(self, rel, value):
        p = os.path.join(self.root, rel)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w") as f: f.write(value if isinstance(value, str) else json.dumps(value))

    def add(self, d, example=True):
        self.put(f"autopilots/{d['slug']}/autopilot.json", d)
        if example: self.put(f"autopilots/{d['slug']}/examples/input.md", "idea: x\n")

    def codes(self, level=AU.ERROR):
        return [f["code"] for f in AU.audit(self.root)["findings"] if f["level"] == level]

    def one(self, change, **kw):
        d = autopilot(); change(d); self.add(d, **kw)
        return AU.audit(self.root)

    def assertFinding(self, rep, level, code, text=""):
        hits = [f for f in rep["findings"] if f["level"] == level and f["code"] == code and text in f["message"]]
        self.assertTrue(hits, (code, text, rep["findings"]))


class Errors(Tree):
    def test_clean_tree(self):
        self.add(autopilot())
        rep = AU.audit(self.root)
        self.assertEqual((rep["errors"], rep["warnings"], rep["findings"]), (0, 0, []))

    def test_schema(self):
        self.assertFinding(self.one(lambda d: d.pop("first_prompt")), AU.ERROR, "schema", "first_prompt")

    def test_unreadable_definition(self):
        self.put("autopilots/demo/autopilot.json", "{not json")
        self.assertFinding(AU.audit(self.root), AU.ERROR, "schema", "cannot be read")

    def test_done_when_invalid_and_missing(self):
        self.assertFinding(self.one(lambda d: d["done_when"][0].update(check="The result looks good to a reader.")), AU.ERROR, "done-when", "vague")
        self.assertFinding(self.one(lambda d: d.pop("done_when")), AU.ERROR, "done-when", "missing")

    def test_skill_and_fallback_must_be_clean_winners(self):
        for name, why in (("cut", "not a final-set winner"), ("risky", "risk flags"), ("banned", "excluded"), ("ghost", "not in data/skills.json")):
            self.assertFinding(self.one(lambda d: d["steps"][0].update(skill=name)), AU.ERROR, "skill", why)
            self.assertFinding(self.one(lambda d: d.update(fallbacks={"one": [name]})), AU.ERROR, "skill", "fallback")

    def test_outputs_match_produces(self):
        self.assertFinding(self.one(lambda d: d["outputs"].append("extra.md")), AU.ERROR, "outputs", "extra.md")
        self.assertFinding(self.one(lambda d: d["outputs"].remove("b.md")), AU.ERROR, "outputs", "b.md")

    def test_takes_before_produced(self):
        self.assertFinding(self.one(lambda d: d["steps"][0].update(takes=["c.md"])), AU.ERROR, "handoff", "c.md")

    def test_links_to_missing_slugs(self):
        self.assertFinding(self.one(lambda d: d.update(next=[{"autopilot": "nope", "why": "x"}])), AU.ERROR, "links", "nope")
        self.assertFinding(self.one(lambda d: d.update(related=["gone"])), AU.ERROR, "links", "gone")

    def test_loop(self):
        a, b = autopilot(), autopilot("other")
        a["next"] = [{"autopilot": "other", "why": "x"}]; b["next"] = [{"autopilot": "demo", "why": "x"}]
        self.add(a); self.add(b)
        self.assertFinding(AU.audit(self.root), AU.ERROR, "links", "loop")

    def test_link_to_an_invalid_autopilot_is_not_reported_as_missing(self):
        a, b = autopilot(), autopilot("other")
        a["next"] = [{"autopilot": "other", "why": "x", "feeds": {"a.md": "idea"}}]; b.pop("first_prompt")
        self.add(a); self.add(b)
        self.assertEqual(self.codes(), ["schema"])

    def test_done_when_names_a_file_never_produced(self):
        rep = self.one(lambda d: d["done_when"][0].update(check="The file ghost.pdf exists and is not empty."))
        self.assertFinding(rep, AU.ERROR, "done-when-file", "ghost.pdf")

    def test_stated_fallback_files_are_allowed(self):
        def change(d):
            d["steps"][0]["how"] = "If that fails, write outline.md instead."
            d["done_when"][0]["check"] = "Either a.md or a.csv exists, or outline.md does, next to autopilot-run.json."
            d["done_when"][1]["how_to_check"] = "Grab a frame with ffmpeg into frame.png and open it."
        self.assertEqual(self.one(change)["errors"], 0)

    def test_missing_example(self):
        self.add(autopilot(), example=False)
        self.assertEqual(self.codes(), ["no-example"])


class Warnings(Tree):
    def assertWarnOnly(self, rep, code, text=""):
        self.assertEqual(rep["errors"], 0, rep["findings"])
        self.assertFinding(rep, AU.WARN, code, text)

    def test_long_how_note(self):
        self.assertWarnOnly(self.one(lambda d: d["steps"][0].update(how="word " * 81)), "long-how", "81 words")
        self.assertNotIn("long-how", [f["code"] for f in self.one(lambda d: d["steps"][0].update(how="word " * 80))["findings"]])

    def test_engineer_skill_only_warns_for_non_developers(self):
        self.assertWarnOnly(self.one(lambda d: d["steps"][0].update(skill="coder")), "needs-terminal")
        rep = self.one(lambda d: (d.update(audience="developer"), d["steps"][0].update(skill="coder")))
        self.assertEqual(rep["findings"], [])

    def test_no_path(self):
        self.put("paths.json", [])
        self.add(autopilot())
        self.assertWarnOnly(AU.audit(self.root), "no-path")

    def test_fallback_in_use_and_dropped(self):
        self.put("data/autopilots_review.json", [{"slug": "demo", "kind": "fallback", "step": "one", "was": "cut", "now": "alpha"},
                                                 {"slug": "demo", "kind": "dropped", "reason": "no ZIP"},
                                                 {"slug": "p", "kind": "path-dropped", "reason": "x"}])
        self.add(autopilot())
        rep = AU.audit(self.root)
        self.assertEqual(sorted(f["code"] for f in rep["findings"]), ["dropped", "fallback-in-use"])

    def ranged(self, d):
        d["done_when"][0]["check"] = "a.md lists between 30 and 60 lines."

    def test_range_without_outside_handling(self):
        self.assertWarnOnly(self.one(self.ranged), "range", "30 to 60")
        def ask_only_states_the_limit(d):
            self.ranged(d); d["inputs"][0]["ask"] = "Give a number from 30 to 60."
        self.assertWarnOnly(self.one(ask_only_states_the_limit), "range")

    def test_range_handled_in_ask_or_how(self):
        def in_ask(d):
            self.ranged(d); d["inputs"][0]["ask"] = "Give a number from 30 to 60. If you ask for more I will use 60."
        def in_how(d):
            self.ranged(d); d["steps"][0]["how"] = "Outside 30-60, say so and use the nearest limit."
        for change in (in_ask, in_how): self.assertEqual(self.one(change)["findings"], [])

    def test_quoted_examples_are_not_limits(self):
        rep = self.one(lambda d: d["done_when"][0].update(check="a.md uses a dated period like 'in this file (1 to 7 March)' only."))
        self.assertEqual(rep["findings"], [])


class Output(Tree):
    def run_main(self, *args):
        buf = io.StringIO()
        with contextlib.redirect_stdout(buf): code = AU.main(["--root", self.root] + list(args))
        return code, buf.getvalue()

    def test_exit_code_and_json(self):
        d = autopilot(); d["steps"][0]["how"] = "word " * 90; self.add(d)
        code, out = self.run_main("--json")
        self.assertEqual((code, json.loads(out)["errors"], json.loads(out)["warnings"]), (0, 0, 1))   # WARNs never fail
        d = copy.deepcopy(d); d["outputs"].append("z.md"); self.add(d)
        self.assertEqual(self.run_main("--json")[0], 1)
        code, out = self.run_main()
        self.assertEqual(code, 1); self.assertIn("ERROR demo [outputs]", out); self.assertIn("WARN long-how (1)", out)

    def test_out_file_is_deterministic_even_with_errors(self):
        d = autopilot(); d["outputs"].append("z.md"); self.add(d); self.add(autopilot("other"))
        path = os.path.join(self.root, "report.json")
        bodies = []
        for _ in range(2):
            self.run_main("--out", path)
            with open(path) as f: bodies.append(f.read())
        self.assertEqual(bodies[0], bodies[1])
        self.assertEqual(json.loads(bodies[0])["autopilots"], 2)


if __name__ == "__main__":
    unittest.main(verbosity=1)
