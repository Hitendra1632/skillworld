#!/usr/bin/env python3
"""Tests for scripts/autopilot_issue.py: the failure-issue draft, the scrubber, the template and the judge's issue procedure.

No test calls gh or the network. Run: python3 tests/test_autopilot_issue.py
"""
import glob, json, os, re, subprocess, sys, tempfile, unittest
from urllib.parse import parse_qs, urlparse

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
sys.dont_write_bytecode = True
import autopilot_issue as AI  # noqa: E402

DEFS = {p.split(os.sep)[-2]: json.load(open(p)) for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json"))}
SLUG = "pricing-page"

# Everything in here is private on purpose. None of it may reach a draft, a link or a body.
PRIVATE = {
    "company": "Acme Rota Ltd",
    "person": "Jane Doe",
    "email": "jane.doe@acme-rota.co.uk",
    "url": "https://acme-rota.example.com/pricing?ref=secret",
    "path": "/Users/jane/Documents/acme/pricing-plan.md",
    "phone": "+44 7700 900123",
    "account": "4111111111111111",
    "token": "ghp_" + "a1B2c3D4e5F6g7H8i9J0k1L2m3N4o5P6q7R8",
    "sk": "sk-" + "proj-9f8e7d6c5b4a39281706",
    "file": "Q3-acme-board-numbers.xlsx",
    "quote": "'we charge nine ninety nine per seat for the rota app'",
    "why": "It ignored Jane Doe's Acme Rota prices and called the fee 49.50 for the Leeds shop",
}


def private_run(final="FAIL"):
    """A run whose goal, evidence and reason are full of private data."""
    dw = DEFS[SLUG]["done_when"]
    checks = [{"id": c["id"], "check": c["check"], "verdict": "pass", "evidence": "Opened the saved file and saw the check hold in full."} for c in dw]
    checks[1].update(verdict="fail", step="plan", skill="pricing", fix_hint="add a plan row",
                     evidence=f"Ran grep on {PRIVATE['path']}: found only the {PRIVATE['company']} plan listed at {PRIVATE['url']}, owner {PRIVATE['email']}.")
    checks[5].update(verdict="cant_check", step="copy", skill="copywriting",
                     evidence=f"Opened {PRIVATE['file']}, line 12 reads {PRIVATE['quote']}; call {PRIVATE['phone']} or use {PRIVATE['token']} and {PRIVATE['sk']}, account {PRIVATE['account']}.")
    return {"schema_version": "1", "kind": "autopilot", "slug": SLUG, "version": DEFS[SLUG]["version"], "finished_at": "2026-12-22T10:30:00Z",
            "goal": f"Pricing page for {PRIVATE['company']} at {PRIVATE['url']}", "skills_used": ["pricing", "offers", "copywriting", "ab-testing"],
            "output_files": DEFS[SLUG]["outputs"], "judge": {"name": "autopilot-judge", "version": "1.1", "mode": "separate-subagent", "independent": True},
            "checks": checks, "judge_verdict": "FAIL", "retries": 2,
            "retry_log": [{"attempt": 1, "steps_rerun": ["plan"], "failed_checks": [checks[1]["id"]], "notes": "Add a plan row."},
                          {"attempt": 2, "steps_rerun": ["plan"], "failed_checks": [checks[1]["id"]], "notes": "Add a plan row."}],
            "user_answer": {"answer": "no", "why": PRIVATE["why"]}, "final_verdict": final}


CLEAN_EDITS = {
    "why": "It did not use the prices I gave it and the refund sentence did not match.",
    "evidence": {
        "plans-count-and-basis": "Searched the plan file for plan rows and found only one; the check needs two or three.",
        "no-fragments": "Could not open the page copy file, so the sentences could not be read.",
    },
    "runtime": "claude code", "model": "Claude Sonnet",
}


def all_text(res):
    return json.dumps(res) + (res["url"] or "")


class Scrubber(unittest.TestCase):
    def kinds(self, text, **kw): return {k for k, _ in AI.scrub(text, SLUG, **kw)}

    def test_each_private_kind_is_caught(self):
        cases = {"path": ["see /Users/jane/Documents/x.md", "in ~/notes/today", "at ./src/app/main", "C:\\Users\\jane\\file", "docs/plan.md"],
                 "email": ["write jane@acme.co.uk"], "url": ["https://example.org/a", "www.acme.com/page", "acme-rota.io", "ftp://h/x"],
                 "handle": ["thanks @janedoe"], "long-number": ["order 123456789"], "phone-number": ["call +44 7700 900123", "415-555-0132 now"],
                 "secret-assignment": ["password: hunter2hunter2", "api_key=abcd1234", "Authorization: Bearer abcdefgh12345678"],
                 "api-key": ["ghp_" + "a" * 36, "sk-" + "a1b2c3d4e5f6a7b8c9d0", "AKIA" + "ABCDEFGHIJKLMNOP", "eyJhbGciOiJIUzI1.eyJzdWIiOiIxMjM0.abcdEFGH"],
                 "private-key": ["-----BEGIN RSA PRIVATE KEY-----"], "ip-address": ["host 192.168.10.4 down"],
                 "secret-token": ["a1b2c3d4e5f6a7b8c9d0a1b2c3d4e5f6a7b8"], "file-name": ["opened Q3-board.xlsx"],
                 "quoted-passage": ["line 4 reads 'we charge nine ninety per seat'", 'it says "our secret launch plan is on"']}
        for kind, texts in cases.items():
            for t in texts: self.assertIn(kind, self.kinds(t), f"{kind}: {t}")

    def test_plain_judge_evidence_is_clean(self):
        for t in ["Ran wc -c on the four files: 1482, 903, 2210, 774 bytes; all above 200.",
                  "Ran grep -n -E on the copy file and found no line that ends mid-sentence.",
                  "Opened the plan file: two plan rows, each with a price basis. Run on 2026-12-22 at 10:30.",
                  "Ran ffprobe on launch.mp4 and it reported 1080p; version 1.2.3 of the tool.",
                  "Read the file and it was fine and/or short (about 3 of 5 sections)."]:
            self.assertEqual(AI.scrub(t, "launch-video", {"launch.mp4"}), [], t)

    def test_own_links_and_own_files_are_allowed(self):
        t = ("See https://github.com/Hitendra1632/skillworld/issues/12 and https://hitendra1632.github.io/skillworld/autopilots/pricing-page/ "
             f"and ./{SLUG}-output/pricing-plan.md plus autopilot-run.json")
        self.assertEqual(AI.scrub(t, SLUG, {"pricing-plan.md"}), [])
        self.assertIn("path", self.kinds(f"/Users/jane/{SLUG}-output/pricing-plan.md", allowed_files={"pricing-plan.md"}))
        self.assertIn("url", self.kinds("https://github.com/someone-else/their-skills"))
        self.assertIn("file-name", self.kinds("pricing-plan.md", allowed_files=set()))

    def test_findings_are_masked(self):
        for kind, snip in AI.scrub("jane.doe@acme-rota.co.uk and /Users/jane/Documents/acme/pricing-plan.md", SLUG):
            self.assertLessEqual(len(snip), 12, snip)
            self.assertNotIn("acme-rota", snip); self.assertNotIn("Documents", snip)

    def test_every_real_autopilot_check_text_scrubs_clean(self):
        for slug, d in DEFS.items():
            ok = {m.group().lower() for m in AI.FILE_NAME.finditer(" ".join(d["outputs"] + [c["check"] + " " + c["how_to_check"] for c in d["done_when"]]))}
            for c in d["done_when"]: self.assertEqual(AI.scrub(c["check"], slug, ok, trusted=True), [], f"{slug}/{c['id']}")


class Draft(unittest.TestCase):
    def test_private_run_is_rejected_and_nothing_leaks(self):
        res = AI.build_draft(private_run())
        self.assertFalse(res["ok"])
        self.assertIsNone(res["url"]); self.assertIsNone(res["gh"]); self.assertIsNone(res["body"]); self.assertIsNone(res["comment_body"])
        kinds = {f["kind"] for f in res["findings"]}
        for k in ("path", "email", "url", "api-key", "file-name", "quoted-passage", "phone-number", "needs-paraphrase"): self.assertIn(k, kinds, k)
        blob = all_text(res)
        for name, val in PRIVATE.items(): self.assertNotIn(val, blob, f"{name} leaked into the rejected result")
        for part in ("Acme", "Jane", "hunter", "9f8e7d", "acme-rota"): self.assertNotIn(part, blob)

    def test_goal_and_reason_are_never_copied(self):
        run = private_run()
        edits = dict(CLEAN_EDITS)
        res = AI.build_draft(run, edits)
        self.assertTrue(res["ok"], res["findings"])
        blob = all_text(res)
        for name, val in PRIVATE.items(): self.assertNotIn(val, blob, name)
        self.assertNotIn("Acme", blob); self.assertNotIn("Jane", blob); self.assertNotIn("Leeds", blob)
        self.assertEqual(res["fields"]["why"], CLEAN_EDITS["why"])

    def test_paraphrased_draft_is_clean_complete_and_fingerprinted(self):
        res = AI.build_draft(private_run(), CLEAN_EDITS, os_name="macOS")
        self.assertTrue(res["ok"], res["findings"])
        f = res["fields"]
        self.assertEqual(f["autopilot"], SLUG); self.assertEqual(f["version"], DEFS[SLUG]["version"])
        self.assertEqual((f["step"], f["skill"]), ("plan", "pricing"))
        self.assertEqual(f["fingerprint"], f"{SLUG}:plan:plans-count-and-basis")
        self.assertEqual(res["fingerprints"], [f"{SLUG}:plan:plans-count-and-basis", f"{SLUG}:copy:no-fragments"])
        self.assertEqual((f["runtime"], f["model"], f["os"]), ("Claude Code", "Claude Sonnet", "macOS"))
        self.assertEqual(f["upstream"], AI.UPSTREAM_NO)
        self.assertEqual(res["labels"], ["autopilot-failure", f"autopilot:{SLUG}"])
        self.assertTrue(res["title"].startswith(f"Autopilot failure: {SLUG} / plan / "))
        for fid, label in AI.FIELDS: self.assertIn(f"### {label}", res["body"])
        self.assertIn("could not be checked", res["body"])
        self.assertIn(f"Another report of `{f['fingerprint']}`", res["comment_body"])
        self.assertEqual(AI.scrub(res["body"], SLUG, AI.allowed_files_for(DEFS[SLUG], None), trusted=True), [])
        self.assertIn("-R", res["gh"]["create"]); self.assertIn(AI.REPO, res["gh"]["create"])
        for cmd in res["gh"].values(): self.assertEqual(cmd[:2], ["gh", "issue"]); self.assertIn(AI.REPO, cmd)

    def test_upstream_flag(self):
        res = AI.build_draft(private_run(), dict(CLEAN_EDITS, upstream=True))
        self.assertEqual(res["fields"]["upstream"], AI.UPSTREAM_YES)

    def test_prefilled_link_has_only_template_fields_and_nothing_private(self):
        res = AI.build_draft(private_run(), CLEAN_EDITS, os_name="Linux")
        u = urlparse(res["url"])
        self.assertEqual((u.scheme, u.netloc, u.path), ("https", "github.com", f"/{AI.REPO}/issues/new"))
        q = parse_qs(u.query)
        ids = set(re.findall(r"^    id: (\w+)$", open(AI.TEMPLATE_PATH).read(), re.M))
        self.assertEqual(q["template"], [AI.TEMPLATE])
        self.assertTrue(set(q) - {"template", "title"} <= ids, set(q) - ids)
        for k, v in q.items():
            if k not in ("template", "title"): self.assertEqual(v[0], res["fields"][k], k)
        own = AI.allowed_files_for(DEFS[SLUG], None)
        self.assertEqual(AI.scrub(" ".join(v[0] for k, v in q.items() if k != "template"), SLUG, own, trusted=True), [])
        for val in PRIVATE.values(): self.assertNotIn(val, res["url"])
        self.assertNotIn("%2FUsers", res["url"])

    def test_long_draft_link_falls_back_to_short_fields(self):
        long_ev = " ".join(["The plan file had one row only."] * 15)[:AI.MAX_EVIDENCE]
        fields = {fid: "x" * 4000 for fid, _ in AI.FIELDS}; fields.update(autopilot=SLUG, version="1.0", step="plan", skill="pricing", fingerprint=f"{SLUG}:plan:c", upstream=AI.UPSTREAM_NO, runtime="Codex", model="m", os="macOS")
        url, note = AI.prefilled_url("t", fields)
        self.assertLessEqual(len(url), AI.MAX_URL); self.assertIn("too long", note)
        self.assertNotIn("failed_checks", url); self.assertIn("fingerprint=", url)
        self.assertTrue(long_ev)

    def test_only_failed_runs_get_a_draft(self):
        res = AI.build_draft(private_run(final="PASS"))
        self.assertFalse(res["ok"]); self.assertIn("did not fail", res["error"])

    def test_person_said_no_after_a_judge_pass(self):
        run = private_run()
        for c in run["checks"]: c.update(verdict="pass", evidence="Opened the saved file and saw the check hold in full.")
        run["judge_verdict"] = "PASS"
        res = AI.build_draft(run, {"why": "The tone was too formal for my customers."})
        self.assertTrue(res["ok"], res["findings"])
        self.assertEqual(res["fields"]["fingerprint"], f"{SLUG}:unknown:person-said-no")

    def test_bad_ids_are_refused(self):
        run = private_run(); run["checks"][1]["step"] = "Acme Rota plan"
        res = AI.build_draft(run, CLEAN_EDITS)
        self.assertFalse(res["ok"]); self.assertIn("bad-id", {f["kind"] for f in res["findings"]})

    def test_too_long_text_is_refused(self):
        res = AI.build_draft(private_run(), dict(CLEAN_EDITS, why="Word " * 200))
        self.assertIn("too-long", {f["kind"] for f in res["findings"]})

    def test_every_autopilot_can_draft_a_clean_failure(self):
        for slug, d in DEFS.items():
            c0 = d["done_when"][0]
            run = {"slug": slug, "version": d["version"], "final_verdict": "FAIL", "user_answer": {"answer": "yes"},
                   "checks": [{"id": c0["id"], "verdict": "fail", "evidence": "Opened the output folder and the first file was missing.", "step": d["steps"][0]["id"], "skill": d["steps"][0]["skill"]}]}
            res = AI.build_draft(run)
            self.assertTrue(res["ok"], f"{slug}: {res['findings']}")
            self.assertLessEqual(len(f"autopilot:{slug}"), 50)


class Setting(unittest.TestCase):
    def test_default_is_ask_and_never_is_never(self):
        self.assertEqual(AI.issues_setting({}), "ask")
        self.assertEqual(AI.issues_setting({"SKILLWORLD_ISSUES": "ask"}), "ask")
        self.assertEqual(AI.issues_setting({"SKILLWORLD_ISSUES": " Never "}), "never")
        self.assertEqual(AI.issues_setting({"SKILLWORLD_ISSUES": "always"}), "ask")  # never "file without asking"

    def run_cli(self, *args, env=None):
        e = dict(os.environ); e.pop("SKILLWORLD_ISSUES", None); e.update(env or {})
        return subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "autopilot_issue.py"), *args], capture_output=True, text=True, env=e, timeout=60)

    def test_cli_exit_codes_and_files(self):
        with tempfile.TemporaryDirectory() as d:
            rp = os.path.join(d, "autopilot-run.json"); json.dump(private_run(), open(rp, "w"))
            ep = os.path.join(d, "edits.json"); json.dump(CLEAN_EDITS, open(ep, "w"))
            r = self.run_cli(rp, "--out", os.path.join(d, "out"))
            self.assertEqual(r.returncode, 3, r.stderr); self.assertIn("REJECTED", r.stdout)
            self.assertFalse(os.path.exists(os.path.join(d, "out")))
            for val in PRIVATE.values(): self.assertNotIn(val, r.stdout)
            r = self.run_cli(rp, "--edits", ep, "--out", os.path.join(d, "out"))
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr); self.assertIn("issues/new?template=autopilot-failure.yml", r.stdout)
            for fn in ("issue-body.md", "issue-comment.md", "issue-draft.json"): self.assertTrue(os.path.isfile(os.path.join(d, "out", fn)), fn)
            r = self.run_cli(rp, "--edits", ep, env={"SKILLWORLD_ISSUES": "never"})
            self.assertEqual(r.returncode, 4); self.assertIn("never", r.stdout)
            json.dump(private_run(final="PASS"), open(rp, "w"))
            self.assertEqual(self.run_cli(rp, "--edits", ep).returncode, 2)
            self.assertEqual(self.run_cli(os.path.join(d, "missing.json")).returncode, 2)

    def test_script_does_not_touch_gh_or_the_network(self):
        src = open(os.path.join(ROOT, "scripts", "autopilot_issue.py")).read()
        for banned in ("import subprocess", "subprocess.", "urllib.request", "import socket", "import requests", "http.client", "os.system"):
            self.assertNotIn(banned, src, banned)


class Template(unittest.TestCase):
    def setUp(self): self.t = open(AI.TEMPLATE_PATH).read()

    def test_template_fields_match_the_script(self):
        pairs = re.findall(r"    id: (\w+)\n    attributes:\n      label: (.+)", self.t)
        self.assertEqual([(i, l.strip()) for i, l in pairs if i != "privacy"], AI.FIELDS)
        self.assertIn(f"label: {AI.PRIVACY_LABEL}", self.t)
        for opt in (AI.UPSTREAM_NO, AI.UPSTREAM_YES): self.assertIn(f"- {opt}", self.t)

    def test_template_labels_and_basics(self):
        self.assertIn('labels: ["autopilot-failure"]', self.t)
        self.assertIn("name:", self.t); self.assertIn("description:", self.t)
        for need in ("fingerprint", "upstream", "privacy"): self.assertIn(f"id: {need}", self.t)
        self.assertIn("required: true", self.t)

    def test_labels_are_listed_for_the_workflow(self):
        names = [n for n, _, _ in AI.label_lines()]
        for n in ("autopilot-failure", "autopilot-feedback", "autopilot-review", "workflow-feedback", f"autopilot:{SLUG}"): self.assertIn(n, names)
        for slug in DEFS: self.assertIn(f"autopilot:{slug}", names)
        self.assertNotIn("autopilot:_judge", names)
        for n, c, d in AI.label_lines(): self.assertRegex(c, r"^[0-9a-f]{6}$"); self.assertLessEqual(len(n), 50); self.assertTrue(d)
        r = subprocess.run([sys.executable, os.path.join(ROOT, "scripts", "autopilot_issue.py"), "--print-labels"], capture_output=True, text=True, timeout=60)
        self.assertEqual(r.returncode, 0); self.assertEqual(len(r.stdout.strip().splitlines()), len(names))
        wf = open(os.path.join(ROOT, ".github", "workflows", "daily-update.yml")).read()
        self.assertIn("autopilot_issue.py --print-labels", wf)

    def test_every_issue_template_label_is_created_by_the_workflow(self):
        names = {n for n, _, _ in AI.label_lines()}
        for p in glob.glob(os.path.join(ROOT, ".github", "ISSUE_TEMPLATE", "*.yml")):
            for lab in re.findall(r"^labels:\s*(.*)$", open(p).read(), re.M):
                for x in re.findall(r'"([^"]+)"', lab) or [lab.strip()]: self.assertIn(x, names, f"{os.path.basename(p)} uses label {x}")


class JudgeProcedure(unittest.TestCase):
    """The installed judge skill carries the whole procedure by itself (the script is not shipped with it)."""

    def setUp(self): self.t = open(os.path.join(ROOT, "autopilots", "_judge", "SKILL.md")).read()

    def test_procedure_says_the_important_things(self):
        for must in ("SKILLWORLD_ISSUES", "ask", "never", "gh issue create -R Hitendra1632/skillworld", "autopilot-failure", "autopilot:<slug>",
                     "explicit yes", "fingerprint", "<slug>:<step>:<check-id>", "gh issue list -R Hitendra1632/skillworld", "gh issue comment",
                     "third-party", "upstream", "paraphrase", "https://github.com/Hitendra1632/skillworld/issues/new?template=autopilot-failure.yml",
                     "scripts/autopilot_issue.py", "never include", "nothing private in the link"):
            self.assertIn(must, self.t, must)

    def test_autopilots_point_at_the_procedure(self):
        for slug in DEFS:
            t = open(os.path.join(ROOT, "autopilots", slug, "SKILL.md")).read()
            self.assertIn("SKILLWORLD_ISSUES", t, slug)

    def test_judge_passes_package_checks(self):
        import package as PK
        self.assertEqual(PK.judge_errors(self.t), [])


if __name__ == "__main__":
    unittest.main(verbosity=1)
