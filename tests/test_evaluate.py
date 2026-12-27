#!/usr/bin/env python3
"""Tests for scripts/evaluate.py source filters and the audit-my-ads cap change.

Run: python3 tests/test_evaluate.py
"""
import json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import evaluate as EV  # noqa: E402

SKILLS = json.load(open(os.path.join(ROOT, "data", "skills.json")))
SOURCES = json.load(open(os.path.join(ROOT, "sources.json")))["sources"]


class OnlySkills(unittest.TestCase):
    def test_filter(self):
        self.assertTrue(EV.wanted({}, "anything"))
        self.assertTrue(EV.wanted({"only_skills": ["a"]}, "a"))
        self.assertFalse(EV.wanted({"only_skills": ["a"]}, "b"))
        self.assertFalse(EV.wanted({"only_skills": []}, "a"))

    def test_every_limited_source_contributes_only_those_names(self):
        limited = {s["repo"]: set(s["only_skills"]) for s in SOURCES if "only_skills" in s}
        self.assertIn("HKUDS/Vibe-Trading", limited)
        for repo, names in limited.items():
            self.assertLessEqual({x["name"] for x in SKILLS if x["repo"] == repo}, names, repo)


class AutopilotSkills(unittest.TestCase):
    def test_every_autopilot_skill_is_a_winner(self):
        win = {x["name"] for x in SKILLS if x["status"] == "winner"}
        for r in json.load(open(os.path.join(ROOT, "data", "autopilots.json"))):
            self.assertEqual([n for n in r["skills"] if n not in win], [], r["slug"])
        self.assertIn("sales-enablement", win)
        self.assertIn("ads", win)


def autopilot(slug):
    return json.load(open(os.path.join(ROOT, "autopilots", slug, "autopilot.json")))


class NewAutopilotRules(unittest.TestCase):
    def test_audit_my_ads_never_writes(self):
        for c in autopilot("audit-my-ads")["connections"]:
            self.assertEqual(c["access"], "read", c["id"])
            self.assertFalse(c.get("writes"), c["id"])

    def test_match_a_design_asks_rights_before_building(self):
        d = autopilot("match-a-design")
        self.assertEqual(d["inputs"][0]["name"], "rights")
        first = d["steps"][0]
        self.assertIn("rights", first["takes"])
        self.assertTrue(first["checkpoint"])
        self.assertIn("Always refuse", first["how"])


class CapTies(unittest.TestCase):
    def test_a_tie_goes_to_the_skill_an_autopilot_needs(self):
        def s(n, score=89.8): return {"name": n, "score": score, "repo": "r", "path": "skills/" + n}
        skills = [s("aaa"), s("zzz-needed"), s("better", 90)]
        previous = {("r", "skills/aaa")}
        self.assertEqual([x["name"] for x in EV.cap_order(skills, previous, {"zzz-needed"})], ["better", "zzz-needed", "aaa"])
        self.assertIn("sales-enablement", EV.autopilot_skills())


if __name__ == "__main__":
    unittest.main(verbosity=1)
