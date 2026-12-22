#!/usr/bin/env python3
"""Tests for the connect step: a fake session, preferences, the setting and the ids-only run record.

Run: python3 tests/test_connect.py   (after python3 scripts/autopilots.py)
"""
import glob, json, os, sys, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import autopilots as RC  # noqa: E402
import connect as C  # noqa: E402

DEFS = {p.split(os.sep)[-2]: json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json"))}


def c(cid, required=False, tools=(), commands=(), env=()):
    return {"id": cid, "required": required, "detect": {"tool_patterns": list(tools), "commands": list(commands), "env": list(env)}}


CONNS = [c("stripe", tools=["stripe"]), c("github", commands=["gh auth status"]), c("posthog", env=["POSTHOG_API_KEY"]), c("sheets", tools=["sheets"])]


class Plan(unittest.TestCase):
    def test_offers_only_missing(self):
        p = C.plan(CONNS, tools=["mcp__stripe__list_charges"], commands_ok=["gh auth status"])
        self.assertEqual(p["connected"], ["stripe", "github"])
        self.assertEqual(p["offer"], ["posthog", "sheets"])

    def test_env_name_counts_as_connected(self):
        self.assertIn("posthog", C.plan(CONNS, env_names=["POSTHOG_API_KEY"])["connected"])

    def test_never_ask_is_honoured(self):
        p = C.plan(CONNS, tools=["stripe_x"], prefs={"stripe": "never-ask", "sheets": "never-ask"})
        self.assertNotIn("stripe", p["connected"] + p["offer"])
        self.assertEqual(p["not_available"], ["stripe", "sheets"])

    def test_required_is_offered_even_if_never_ask(self):
        self.assertEqual(C.plan([c("x", required=True)], prefs={"x": "never-ask"})["offer"], ["x"])

    def test_setting_never_skips(self):
        p = C.plan(CONNS, tools=["stripe"], setting="never")
        self.assertEqual((p["connected"], p["offer"]), ([], []))
        self.assertEqual(len(p["not_available"]), 4)

    def test_setting_minimal_offers_required_only(self):
        self.assertEqual(C.plan(CONNS + [c("need", required=True)], setting="minimal")["offer"], ["need"])

    def test_run_record_is_ids_only_and_valid(self):
        rec = C.record(C.plan(CONNS, commands_ok=["gh auth status"]), connected_after=["sheets"])
        self.assertEqual(rec, {"used": ["github", "sheets"], "offered_and_skipped": ["stripe", "posthog"], "not_available": []})
        schema = json.load(open(os.path.join(ROOT, "autopilots", "run-schema.json")))["properties"]["connections"]
        self.assertEqual(RC.validate(rec, schema), [])


class Library(unittest.TestCase):
    def test_every_autopilot_has_valid_connections(self):
        schema = json.load(open(os.path.join(ROOT, "autopilots", "schema.json")))["properties"]["connections"]
        for slug, d in DEFS.items():
            self.assertIn("connections", d, slug)
            self.assertEqual(RC.validate(d["connections"], schema, slug) + RC.connection_errors(RC.expand(d, {} if not any("use" in s for s in d["steps"]) else json.load(open(os.path.join(ROOT, "autopilots", "step_library.json")))), slug), [], slug)

    def test_broken_connections_are_caught(self):
        good = {"id": "x", "required": False, "access": "read", "without_it": "Asks you to paste it."}
        bad = [dict(good, access="read-write"), dict(good, access="read-write", writes=["sends the email"]),
               dict(good, required=True, without_it="Stops there."), dict(good, without_it="Paste your API key here.")]
        for b in bad:
            self.assertTrue(RC.connection_errors({"connections": [b], "steps": []}), b)
        self.assertTrue(RC.connection_errors({"connections": [], "steps": [{"id": "s", "takes": ["conn:nope"]}]}))
        self.assertTrue(RC.connection_errors({"steps": []}))
        self.assertEqual(RC.connection_errors({"connections": [dict(good, access="read-write", writes=["sends the email after your yes"])], "steps": []}), [])

    def test_no_skill_file_asks_for_a_secret(self):
        for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "SKILL.md")) + glob.glob(os.path.join(ROOT, "orchestrations", "*", "SKILL.md")):
            self.assertEqual(RC.asks_for_secret(open(p, encoding="utf-8").read()), [], p)

    def test_every_conductor_has_step_zero(self):
        for slug in DEFS:
            md = open(os.path.join(ROOT, "autopilots", slug, "SKILL.md")).read()
            self.assertIn("## Step 0: connect (optional)", md, slug)
            self.assertIn("`autopilot-connect`", md, slug)


if __name__ == "__main__":
    unittest.main()
