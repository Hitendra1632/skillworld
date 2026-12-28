#!/usr/bin/env python3
"""Tests for the run log, the local viewer server and the viewer page. Run: python3 tests/test_run_events.py"""
import glob, json, os, re, sys, tempfile, threading, unittest, urllib.error, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import run_event as E  # noqa: E402
import serve_run as V  # noqa: E402

FAKE = "sk-" + "test1234567890abcdef"
PLAN = {"autopilot": "demo", "steps": [{"id": "a", "plain": "Reading your notes", "skill": "xlsx"}]}


class Log(unittest.TestCase):
    def test_no_key_or_private_text_is_stored(self):
        d = tempfile.mkdtemp()
        E.main([d, "ask", "step=a", f"question=Is {FAKE} right for jo@example.com?", "answer=my private reply", "content=secret letter"])
        E.main([d, "answer", "step=a", "message=my private reply"])
        text = open(os.path.join(d, "events.jsonl")).read()
        for bad in (FAKE, "jo@example.com", "private reply", "secret letter"):
            self.assertNotIn(bad, text)

    def test_a_bad_event_never_fails_the_run(self):
        self.assertEqual(E.main([tempfile.mkdtemp(), "nonsense"]), 0)
        self.assertEqual(E.main([]), 0)
        self.assertEqual(E.main(["/dev/null/nope", "run.start"]), 0)

    def test_titles_come_from_the_plan(self):
        ev = E.build("step.start", ["step=a"], PLAN)
        self.assertEqual((ev["plain"], ev["skill"]), ("Reading your notes", "xlsx"))

    def test_every_field_is_in_the_schema(self):
        schema = json.load(open(os.path.join(ROOT, "autopilots", "event-schema.json")))["properties"]
        self.assertEqual(E.FIELDS - set(schema), set())
        self.assertEqual(E.TYPES, set(schema["type"]["enum"]))


class Server(unittest.TestCase):
    def test_serves_three_things_to_this_computer_only(self):
        d = tempfile.mkdtemp()
        open(os.path.join(d, "events.jsonl"), "w").write("{}\n"); open(os.path.join(d, "private.txt"), "w").write("x")
        srv = V.make_server(d)
        threading.Thread(target=srv.serve_forever, daemon=True).start()
        base = f"http://127.0.0.1:{srv.server_address[1]}"
        def code(path, host=None):
            q = urllib.request.Request(base + path, headers={"Host": host} if host else {})
            try: return urllib.request.urlopen(q, timeout=5).status
            except urllib.error.HTTPError as e: return e.code
        try:
            self.assertEqual(srv.server_address[0], "127.0.0.1")
            self.assertEqual((code("/"), code("/events.jsonl")), (200, 200))
            for p in ("/private.txt", "/../private.txt", "/%2e%2e/etc/passwd", "/autopilot-run.json"):
                self.assertEqual(code(p), 404, p)
            self.assertEqual(code("/events.jsonl", "evil.example"), 403)
        finally:
            srv.shutdown()


class Files(unittest.TestCase):
    def test_every_step_has_a_plain_sentence(self):
        lib = json.load(open(os.path.join(ROOT, "autopilots", "step_library.json")))
        for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json")):
            for s in json.load(open(p, encoding="utf-8"))["steps"]:
                self.assertTrue((s.get("plain") or lib.get(s.get("use"), {}).get("plain")), f"{p}: {s.get('id')}")

    def test_the_viewer_never_builds_html_from_a_log(self):
        t = open(os.path.join(ROOT, "viewer", "index.html"), encoding="utf-8").read()
        self.assertFalse(re.search(r"innerHTML\s*=|insertAdjacentHTML|document\.write|eval\(", t))

    def test_samples_are_valid_logs_and_one_is_not_a_full_pass(self):
        verdicts = []
        for p in glob.glob(os.path.join(ROOT, "viewer", "samples", "*.jsonl")):
            evs = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]
            self.assertEqual(evs[0]["type"], "run.start", p)
            self.assertTrue(all(e["type"] in E.TYPES for e in evs), p)
            verdicts += [e["verdict"] for e in evs if e["type"] == "judge"]
        self.assertGreaterEqual(len(verdicts), 2)
        self.assertTrue(set(verdicts) - {"done"})


if __name__ == "__main__":
    unittest.main()
