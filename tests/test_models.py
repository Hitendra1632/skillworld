#!/usr/bin/env python3
"""Tests for the model switching rules, with made-up providers, so they cost nothing. Run: python3 tests/test_models.py"""
import glob, json, os, re, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import switcher as S  # noqa: E402
import autopilots as A  # noqa: E402
import model_bench as B  # noqa: E402


def m(provider, tier, vision=True, context=10 ** 6):
    return {"provider": provider, "tier": tier, "id": f"{provider}-{tier}", "vision": vision, "context": context, "price_in": 1.0, "price_out": 1.0}


ONE = [m("acme", t) for t in S.TIERS]
TWO = ONE + [m("other", t) for t in S.TIERS]


class Choose(unittest.TestCase):
    def test_one_provider_uses_more_than_one_level(self):
        a = S.choose({"model_tier": "fast"}, ONE)["model"]; b = S.choose({"model_tier": "deep"}, ONE)["model"]
        self.assertEqual((a["id"], b["id"]), ("acme-fast", "acme-deep"))

    def test_unlabelled_is_standard(self):
        self.assertEqual(S.choose({}, ONE)["model"]["tier"], "standard")

    def test_never_leaves_what_is_connected(self):
        for t in S.TIERS:
            self.assertEqual(S.choose({"model_tier": t, "needs": ["vision"]}, ONE)["model"]["provider"], "acme")

    def test_second_provider_only_for_a_need_or_a_proven_result(self):
        blind = [m("acme", t, vision=False) for t in S.TIERS] + [m("other", t) for t in S.TIERS]
        self.assertEqual(S.choose({}, TWO, main="acme")["model"]["provider"], "acme")
        self.assertEqual(S.choose({"needs": ["vision"]}, blind, main="acme")["model"]["provider"], "other")
        self.assertEqual(S.choose({"id": "x"}, TWO, main="acme", proven={"x": "other"})["model"]["provider"], "other")

    def test_named_model_wins(self):
        for t in S.TIERS:
            self.assertEqual(S.choose({"model_tier": t}, ONE, user_model="mine")["model"], "mine")

    def test_no_switching_still_finishes(self):
        r = S.choose({"model_tier": "deep"}, ONE, current="now", can_switch=False)
        self.assertEqual((r["model"], r["switched"]), ("now", False))
        self.assertEqual(S.choose({"needs": ["vision"]}, [m("acme", "fast", vision=None)], current="now")["model"], "now")

    def test_goes_up_before_down(self):
        self.assertEqual(S.choose({"model_tier": "standard"}, [m("acme", "fast"), m("acme", "deep")])["model"]["tier"], "deep")
        self.assertEqual(S.choose({"model_tier": "deep"}, [m("acme", "fast")])["model"]["tier"], "fast")


class StepUp(unittest.TestCase):
    def test_once_and_one_level(self):
        up = S.step_up({}, ONE[1], ONE)
        self.assertEqual(up["tier"], "deep")
        self.assertIsNone(S.step_up({}, ONE[0], ONE, already=True))
        self.assertIsNone(S.step_up({}, ONE[2], ONE))

    def test_not_for_things_a_model_cannot_fix(self):
        for f in ("missing-login", "missing-file", "no-permission"):
            self.assertIsNone(S.step_up({}, ONE[0], ONE, failure=f))


class Bench(unittest.TestCase):
    def test_cheapest_level_within_the_threshold(self):
        r = {"fast": {"pass_rate": .80, "cost": 1}, "standard": {"pass_rate": .90, "cost": 2}, "deep": {"pass_rate": .93, "cost": 9}}
        self.assertEqual(S.cheapest_good(r, 5), "standard")

    def test_nothing_is_spent_without_yes(self):
        import contextlib, io, subprocess
        real, subprocess.run = subprocess.run, lambda *a, **k: self.fail("a model was called")
        try:
            with contextlib.redirect_stdout(io.StringIO()) as out: self.assertEqual(B.main(["launch-a-product"]), 0)
        finally: subprocess.run = real
        self.assertIn("Estimated cost", out.getvalue())


class Files(unittest.TestCase):
    def test_model_names_only_in_the_model_list(self):
        ids = [x["id"] for x in S.load()["models"]]
        paths = glob.glob(os.path.join(ROOT, "scripts", "*.py")) + glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json")) + glob.glob(os.path.join(ROOT, "autopilots", "*", "SKILL.md"))
        for p in paths:
            t = open(p, encoding="utf-8").read()
            self.assertFalse([i for i in ids if i in t], p)
            if p.endswith(("switcher.py", "SKILL.md", "autopilot.json")):
                self.assertFalse(re.search(r"\b(haiku|sonnet|opus)\b", t, re.I), p)

    def test_every_step_is_labelled_and_conductors_say_so(self):
        for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json")):
            r = json.load(open(p, encoding="utf-8"))
            for s in r["steps"]:
                if "skill" in s: self.assertIn(s.get("model_tier"), S.TIERS, f"{p}: {s.get('id')}")
        t = open(os.path.join(ROOT, "autopilots", "launch-a-product", "SKILL.md"), encoding="utf-8").read()
        for text in ("Which model does each step", "Never ask the person to pick a model", "Level: standard", "rerun the failed step once"):
            self.assertIn(text, t)

    def test_site_promises_switching_only_where_tried(self):
        import simple_pages as SP
        line = SP.switching_line()
        tried = [x["name"] for x in S.load()["platforms"] if x.get("tested")]
        self.assertEqual(bool(line), bool(tried))
        for x in S.load()["platforms"]:
            self.assertEqual(x["name"] in line, bool(x.get("tested")) or any(x["name"] in n for n in tried), x["id"])
        self.assertEqual(SP.plain_words(line), [])

    def test_each_step_shows_one_plain_line_and_hides_the_model_name(self):
        import simple_pages as SP
        h = SP.step_model({"model_tier": "fast"})
        ids = {x["id"] for x in S.load()["models"] if x["tier"] == "fast" and x["provider"] == "anthropic"}
        self.assertIn("uses a fast model for this simple step", h)
        for i in ids:
            self.assertIn(i, h.split("<details>")[1])
            self.assertNotIn(i, h.split("<details>")[0])

    def test_run_file_may_list_models(self):
        schema = json.load(open(os.path.join(ROOT, "autopilots", "run-schema.json")))["properties"]["models"]
        self.assertEqual(A.validate([{"step": "a", "level": "fast", "model": "x"}], schema, "m"), [])
        self.assertTrue(A.validate([{"step": "a", "level": "huge", "model": "x"}], schema, "m"))


if __name__ == "__main__":
    unittest.main()
