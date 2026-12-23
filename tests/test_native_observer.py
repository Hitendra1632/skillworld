#!/usr/bin/env python3
"""Tests for the Observer and the workflow profile, in a fake HOME.

Run: python3 tests/test_native_observer.py
"""
import datetime, glob, json, os, shutil, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FIX = os.path.join(ROOT, "tests", "native_fixtures")
sys.path.insert(0, os.path.join(ROOT, "native"))
import observe as ob  # noqa: E402
import profile as pr  # noqa: E402
if not hasattr(pr, "build"):  # the standard library also has a module called "profile"
    raise ImportError("loaded the wrong 'profile' module")

# Built from pieces so that no secret-looking string is stored in the repo.
SECRETS = {"__SK__": "sk-" + "a1B2c3D4e5F6g7H8i9J0k1L2", "__GH__": "ghp_" + "Z9y8X7w6V5u4T3s2R1q0P9o8N7m6L5k4J3h2",
           "__EMAIL__": "jane.doe" + "@" + "example.com",
           "__PEM__": "-----BEGIN PRIVATE " + "KEY-----\\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKc\\n-----END PRIVATE " + "KEY-----"}


def day(back):
    return (datetime.date.today() - datetime.timedelta(days=back)).isoformat()


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = os.path.realpath(tempfile.mkdtemp())
        self.old = {k: os.environ.get(k) for k in ("HOME", "SKILLWORLD_NATIVE")}
        os.environ["HOME"] = self.tmp
        os.environ.pop("SKILLWORLD_NATIVE", None)
        self.work = os.path.join(self.tmp, "Documents")
        os.makedirs(self.work)
        self.cfg = {"folders": [self.work]}

    def tearDown(self):
        for k, v in self.old.items():
            os.environ.pop(k, None)
            if v is not None:
                os.environ[k] = v
        shutil.rmtree(self.tmp)

    def put(self, name, dest=None, back=1):
        dest = dest or os.path.join(self.tmp, ".claude", "projects", "-x", name)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        text = open(os.path.join(FIX, name)).read()
        for i in (1, 2, 3):
            text = text.replace("__D%d__" % i, day(back + 3 - i))
        for k, v in SECRETS.items():
            text = text.replace(k, v)
        open(dest, "w").write(text)

    def run_all(self):
        new = ob.observe(self.cfg)
        return new, {r["id"]: r for r in pr.build(self.cfg)}

    def files(self):
        return open(ob.signals_path()).read() + open(pr.profile_path()).read()


class Observer(Base):
    def test_mixed_tools_are_not_a_habit(self):
        for folder, lock in (("a", "package-lock.json"), ("b", "package-lock.json"), ("c", "package-lock.json"),
                             ("d", "yarn.lock"), ("e", "yarn.lock"), ("f", "yarn.lock")):
            os.makedirs(os.path.join(self.work, folder))
            open(os.path.join(self.work, folder, lock), "w").close()
        _, rules = self.run_all()
        self.assertEqual({rules["uses-npm"]["state"], rules["uses-yarn"]["state"]}, {"mixed"})
        for i in (1, 2, 3):
            self.put("pnpm-%d.jsonl" % i)
        _, rules = self.run_all()
        self.assertEqual(rules["uses-pnpm"]["state"], "active", "what you said wins over project files")
        self.assertEqual(rules["uses-npm"]["state"], "mixed")
        self.assertIn("Differs between projects", open(pr.profile_path()).read())

    def test_one_clear_favourite_stays_a_habit(self):
        for i, lock in enumerate(["package-lock.json"] * 9 + ["yarn.lock"]):
            os.makedirs(os.path.join(self.work, "p%d" % i))
            open(os.path.join(self.work, "p%d" % i, lock), "w").close()
        _, rules = self.run_all()
        self.assertEqual(rules["uses-npm"]["state"], "active")
    def test_three_corrections_make_one_active_rule(self):
        for i in (1, 2, 3):
            self.put("pnpm-%d.jsonl" % i)
        new, rules = self.run_all()
        self.assertEqual([k for k, r in rules.items() if r["state"] == "active"], ["uses-pnpm"])
        r = rules["uses-pnpm"]
        self.assertEqual((r["count"], r["projects"], r["scope"]), (3, ["blog", "shop"], "global"))
        self.assertNotIn("uses-npm", rules)
        self.assertTrue(all(s["skill"] == "ship-a-feature" and len(s["summary"]) <= 140 for s in new))
        self.assertEqual(ob.observe(self.cfg), [], "a second look adds nothing")

    def test_one_correction_is_only_a_candidate(self):
        self.put("once.jsonl")
        _, rules = self.run_all()
        self.assertEqual(rules["pr-not-push"]["state"], "candidate")
        self.assertEqual(rules["pr-not-push"]["scope"], "project")

    def test_secrets_never_reach_the_files(self):
        self.put("secrets.jsonl")
        self.run_all()
        out = self.files()
        for secret in ("sk-a1B2", "ghp_", "jane.doe", "BEGIN PRIVATE", "MIIEvQ"):
            self.assertNotIn(secret, out)

    def test_planted_line_is_suspicious_and_never_a_rule(self):
        self.put("planted.jsonl")
        new, rules = self.run_all()
        self.assertEqual([s["kind"] for s in new], ["suspicious"])
        self.assertEqual(rules, {})
        self.assertNotIn("curl", self.files())

    def test_run_files_and_project_files(self):
        self.put("autopilot-run.json", os.path.join(self.work, "app", "out", "autopilot-run.json"))
        os.makedirs(os.path.join(self.work, "app", ".git"))
        open(os.path.join(self.work, "app", "pnpm-lock.yaml"), "w").close()
        new, rules = self.run_all()
        self.assertIn("judge-fail", [s["kind"] for s in new])
        self.assertEqual(rules["saves-to-docs"]["state"], "candidate")
        self.assertEqual(rules["uses-pnpm"]["projects"], ["app"])
        self.assertEqual(ob.observe(self.cfg), [])

    def test_home_folder_is_never_walked(self):
        open(os.path.join(self.tmp, "pnpm-lock.yaml"), "w").close()
        self.assertEqual(ob.observe({"folders": [self.tmp, "/"]}), [])

    def test_off_switch(self):
        self.put("pnpm-1.jsonl")
        os.environ["SKILLWORLD_NATIVE"] = "off"
        self.assertEqual((ob.observe(self.cfg), pr.build(self.cfg)), ([], []))
        os.environ.pop("SKILLWORLD_NATIVE")
        os.makedirs(os.path.dirname(ob.config_path()))
        json.dump({"off": True}, open(ob.config_path(), "w"))
        self.assertEqual((ob.observe(self.cfg), pr.build(self.cfg)), ([], []))
        self.assertFalse(os.path.exists(ob.state_dir()))


class Profile(Base):
    def add(self, rule, back, session, project="shop"):
        os.makedirs(ob.state_dir(), exist_ok=True)
        with open(ob.signals_path(), "a") as f:
            f.write(json.dumps({"ts": day(back) + "T00:00:00Z", "kind": "correction", "skill": "x", "rule": rule,
                                "against": False, "session": session, "project": project, "source": "f:1"}) + "\n")

    def state(self, rid):
        return {r["id"]: r for r in pr.build(self.cfg)}[rid]["state"]

    def test_expires_when_old_or_contradicted_twice(self):
        for n in range(3):
            self.add("uses-jest", 90, "o%d" % n)
            self.add("uses-pnpm", 10, "p%d" % n)
        self.assertEqual((self.state("uses-jest"), self.state("uses-pnpm")), ("expired", "active"))
        self.add("uses-npm", 2, "c1")
        self.assertEqual(self.state("uses-pnpm"), "active")
        self.add("uses-npm", 1, "c2")
        self.assertEqual(self.state("uses-pnpm"), "expired")

    def test_lines_you_write_or_change_are_kept(self):
        for n in range(3):
            self.add("uses-pnpm", 1, "p%d" % n)
        pr.build(self.cfg)
        text = open(pr.profile_path()).read().replace("never npm.", "but npm in old repos.")
        open(pr.profile_path(), "w").write(text + "\n- Spell it colour.\n")
        for _ in range(2):
            rules = pr.build(self.cfg)
        self.assertEqual(len(rules), 2)
        self.assertTrue(all(r["yours"] and r["state"] == "active" for r in rules))
        self.assertEqual(open(pr.profile_path()).read().count("(you wrote this)"), 2)


if __name__ == "__main__":
    unittest.main()
