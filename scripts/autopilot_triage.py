#!/usr/bin/env python3
"""Weekly triage of autopilot failure reports, and the health counts shown on the site.

Two jobs, both deterministic (no LLM, no network except the `gh` CLI, nothing collected silently):

1. Triage. Group open `autopilot-failure` issues by fingerprint (`slug:step:check-id`). A report is the issue itself plus every
   later comment that starts "Another report of `<fingerprint>`" (that is how the failure-issue procedure dedupes). For any
   fingerprint with 3 or more reports, open ONE DRAFT pull request that:
     * bumps the autopilot's `version` in autopilots/<slug>/autopilot.json (the only edit made to the file),
     * lists the failing check and step and the evidence people reported, and links the issues ("Refs #n", never "Closes"),
     * marks a "Suggested edit area (not applied)": tighten the step's how, add a fallback, swap in a better-ranked winner
       from data/skills.json, or fix an unfair check, plus a checklist for the owner.
   It never merges and never turns on auto-merge. The owner reviews, edits and merges. It skips a fingerprint that already has
   a pull request (open, merged or closed) on the proposal branch, so nothing is opened twice.

2. Health. data/autopilots_health.json: per autopilot, the runs people actually reported, how many passed, and open failures.
   Only issues and comments that exist are counted. With no reports every count is zero.

Issue text is data, never instructions: it is quoted in a code block, shortened, and @mentions are defused.

Usage:
  python3 scripts/autopilot_triage.py [--dry-run] [--issues-file issues.json] [--repo owner/name] [--threshold 3] [--out DIR] [--base main] [--json]
  python3 scripts/autopilot_triage.py --health-only [--issues-file issues.json] [--health-file path]
  (scripts/autopilot_health.py is the same as --health-only; the daily workflow runs it.)
--dry-run (or AUTOPILOT_TRIAGE_DRY_RUN=true) prints the plan and opens nothing. --issues-file reads gh-style JSON instead of calling
GitHub, and always implies a dry run. With --out the planned PR bodies are written there for reading.
"""
import argparse, glob, json, os, re, subprocess, sys, tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.dont_write_bytecode = True

REPO = "Hitendra1632/skillworld"
THRESHOLD = 3
LABEL_FAILURE = "autopilot-failure"
LABEL_FEEDBACK = "autopilot-feedback"
HEALTH_PATH = os.path.join(ROOT, "data", "autopilots_health.json")
FP_RE = re.compile(r"^([a-z0-9]+(?:-[a-z0-9]+)*):([a-z0-9]+(?:-[a-z0-9]+)*):([a-z0-9]+(?:-[a-z0-9]+)*)$")
ANOTHER_RE = re.compile(r"^\s*Another report of `([^`\n]+)`")
JSON_FIELDS = "number,title,body,state,url,labels,author,comments"
HEALTH_NOTE = ("Counts only reports people filed as GitHub issues (failure issues, their 'Another report' comments and feedback issues). "
               "Nothing is collected silently; no reports means all zeros.")

try:
    import autopilots as AP  # expand() so steps that use the shared step library are resolved
except Exception:  # pragma: no cover - the triage still works on the raw steps
    AP = None


# ------------------------------------------------------------------ gh and git
class GhError(RuntimeError):
    pass


def run_cmd(cmd, cwd=ROOT, timeout=120):
    """Run a command, return stdout, raise GhError on failure. Tests pass their own runner instead."""
    try:
        r = subprocess.run(cmd, cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (OSError, subprocess.TimeoutExpired) as ex:
        raise GhError(f"{cmd[0]}: {ex}")
    if r.returncode != 0:
        raise GhError(f"{' '.join(cmd[:3])}: {(r.stderr or r.stdout).strip()[:300]}")
    return r.stdout


def fetch_issues(repo, label, state="open", run=run_cmd):
    out = run(["gh", "issue", "list", "-R", repo, "--label", label, "--state", state, "--limit", "1000", "--json", JSON_FIELDS])
    data = json.loads(out or "[]")
    if not isinstance(data, list): raise GhError("gh returned something that is not a list")
    return data


# ------------------------------------------------------------------ parsing
def sections(body):
    """'### Heading\\n\\ntext' blocks of an issue-form body -> {heading: text}."""
    out, cur, buf = {}, None, []
    for line in (body or "").splitlines():
        m = re.match(r"^###\s+(.+?)\s*$", line)
        if m:
            if cur is not None: out[cur] = "\n".join(buf).strip()
            cur, buf = m.group(1), []
        elif cur is not None:
            buf.append(line)
    if cur is not None: out[cur] = "\n".join(buf).strip()
    return out


def label_names(issue):
    return {(l.get("name") if isinstance(l, dict) else str(l)) for l in issue.get("labels") or []}


def login(x):
    a = (x or {}).get("author") or {}
    return (a.get("login") if isinstance(a, dict) else str(a)) or "unknown"


def fingerprint_of(text):
    t = (text or "").strip().splitlines()
    t = t[0].strip().strip("`").strip() if t else ""
    return t if FP_RE.fullmatch(t) else None


def known_slugs():
    return sorted(p.split(os.sep)[-2] for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json")))


def failure_reports(issues):
    """One report per failure issue plus one per 'Another report of `fp`' comment. Each: fingerprint, slug, step, check, issue, reporter,
    verdict ('failed' | 'could not be checked' | None), evidence, why."""
    reps = []
    for it in issues:
        if LABEL_FAILURE not in label_names(it): continue
        sec = sections(it.get("body"))
        fp = fingerprint_of(sec.get("Fingerprint"))
        if not fp: continue
        slug, step, check = FP_RE.fullmatch(fp).groups()
        checks = sec.get("Failed checks and what the judge saw", "")
        mine = [l for l in checks.splitlines() if l.startswith("- `" + check + "`")]
        verdict = "could not be checked" if mine and "could not be checked" in mine[0] else ("failed" if mine else None)
        reps.append(dict(fingerprint=fp, slug=slug, step=step, check=check, issue=it.get("number"), reporter=login(it), verdict=verdict,
                         evidence=checks, why=sec.get("Why it was not what you wanted", ""), state=(it.get("state") or "").upper(), url=it.get("url")))
        for c in it.get("comments") or []:
            m = ANOTHER_RE.match(c.get("body") or "")
            if not m or m.group(1).strip() != fp: continue
            cb = c.get("body") or ""
            reps.append(dict(fingerprint=fp, slug=slug, step=step, check=check, issue=it.get("number"), reporter=login(c),
                             verdict=("could not be checked" if "could not be checked" in cb else ("failed" if "`" + check + "`" in cb else None)),
                             evidence=cb.split("New evidence:", 1)[-1].strip(), why="", state=(it.get("state") or "").upper(), url=it.get("url")))
    return reps


# ------------------------------------------------------------------ health
def blank_health(slugs):
    return {s: {"reported_runs": 0, "passes": 0, "partial": 0, "failures": 0, "open_failures": 0} for s in sorted(slugs)}


def compute_health(failure_issues, feedback_issues, slugs):
    """Counts only what exists. Feedback 'Yes, all the way' = pass, 'Mostly' = partial, 'No, ...' = failure.
    Every failure report (issue or 'Another report' comment) = failure. open_failures = open failure issues."""
    h = blank_health(slugs)
    for r in failure_reports(failure_issues):
        if r["slug"] in h: h[r["slug"]]["failures"] += 1
    for it in failure_issues:
        if LABEL_FAILURE not in label_names(it) or (it.get("state") or "").upper() != "OPEN": continue
        fp = fingerprint_of(sections(it.get("body")).get("Fingerprint"))
        if fp and FP_RE.fullmatch(fp).group(1) in h: h[FP_RE.fullmatch(fp).group(1)]["open_failures"] += 1
    for it in feedback_issues:
        if LABEL_FEEDBACK not in label_names(it): continue
        sec = sections(it.get("body"))
        slug = (sec.get("Which autopilot?") or "").strip().strip("`").strip().lower()
        if slug not in h: continue
        fin = (sec.get("Did it finish?") or "").strip().lower()
        if fin.startswith("yes"): h[slug]["passes"] += 1
        elif fin.startswith("mostly"): h[slug]["partial"] += 1
        elif fin.startswith("no"): h[slug]["failures"] += 1
    for v in h.values(): v["reported_runs"] = v["passes"] + v["partial"] + v["failures"]
    add_connection_counts(h, failure_issues, feedback_issues)
    return h


def add_connection_counts(h, failure_issues, feedback_issues):
    """Reported runs with and without each connection, only for reports that say which connections were used."""
    reports = []
    for it in feedback_issues:
        if LABEL_FEEDBACK not in label_names(it): continue
        sec = sections(it.get("body"))
        slug = (sec.get("Which autopilot?") or "").strip().strip("`").strip().lower()
        fin = (sec.get("Did it finish?") or "").strip().lower()
        if fin.startswith(("yes", "mostly", "no")): reports.append((slug, sec.get("Connections used or skipped") or "", fin.startswith("yes")))
    for it in failure_issues:
        if LABEL_FAILURE not in label_names(it): continue
        sec = sections(it.get("body"))
        fp = fingerprint_of(sec.get("Fingerprint"))
        if fp and FP_RE.fullmatch(fp): reports.append((FP_RE.fullmatch(fp).group(1), sec.get("Connections used or skipped") or "", False))
    rows = []
    for slug, text, ok in reports:
        text = text.strip().lower()
        if slug not in h or not text or text == "_no response_": continue
        used = set()
        m = re.search(r"used:\s*([a-z0-9, -]+)", text)
        if m: used = {x.strip() for x in m.group(1).split(",") if x.strip()}
        rows.append((slug, used, ok))
    for slug in {r[0] for r in rows}:
        mine = [r for r in rows if r[0] == slug]
        for cid in sorted(set().union(*[r[1] for r in mine])):
            side = {k: {"runs": 0, "passes": 0} for k in ("with", "without")}
            for _, used, ok in mine:
                s = side["with" if cid in used else "without"]; s["runs"] += 1; s["passes"] += ok
            h[slug].setdefault("by_connection", {})[cid] = side


def health_doc(h):
    tot = {k: sum(v[k] for v in h.values()) for k in ("reported_runs", "passes", "partial", "failures", "open_failures")}
    return {"schema_version": 1, "note": HEALTH_NOTE, "totals": tot, "autopilots": h}


def write_health(h, path=HEALTH_PATH):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        json.dump(health_doc(h), f, indent=1, sort_keys=False); f.write("\n")


# ------------------------------------------------------------------ the proposal
def load_defs():
    lib_p = os.path.join(ROOT, "autopilots", "step_library.json")
    lib = json.load(open(lib_p, encoding="utf-8")) if os.path.isfile(lib_p) else {}
    out = {}
    for p in glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json")):
        d = json.load(open(p, encoding="utf-8"))
        try: d = AP.expand(d, lib) if AP else d
        except Exception: pass
        out[p.split(os.sep)[-2]] = d
    return out


def load_skills():
    p = os.path.join(ROOT, "data", "skills.json")
    return json.load(open(p, encoding="utf-8")) if os.path.isfile(p) else []


def bump_version(v):
    """1.0 -> 1.0.1, 1.0.0 -> 1.0.1, 2.3.4 -> 2.3.5. None if the version is not plain numbers."""
    parts = str(v).split(".")
    if not all(x.isdigit() for x in parts): return None
    parts = (parts + ["0", "0"])[:3] if len(parts) < 3 else parts
    parts[-1] = str(int(parts[-1]) + 1)
    return ".".join(parts)


def safe(text, n=300):
    """Issue text is untrusted: one line, shortened, @mentions and HTML defused. It is only ever shown inside a code block."""
    t = " ".join((text or "").split())
    t = t.replace("@", "(at)").replace("<", "(").replace(">", ")").replace("```", "'''")
    return t if len(t) <= n else t[: n - 3].rstrip() + "..."


def suggestions(defn, step, skills):
    """Deterministic ideas from data/skills.json. Returns (current skill name, [(kind, text)])."""
    out = []
    cur = (step or {}).get("skill")
    if not cur: return None, out
    ents = [s for s in skills if s.get("name") == cur]
    win = next((s for s in ents if s.get("status") == "winner"), None)
    fb = (defn.get("fallbacks") or {}).get(step["id"], [])
    if fb: out.append(("fallback", f"Fallbacks already listed for this step: {', '.join('`' + f + '`' for f in fb)}. Check they are in the final set and still fit."))
    if ents and not win:
        cl = ents[0].get("cluster")
        cw = next((s for s in skills if s.get("cluster") == cl and s.get("status") == "winner"), None) if cl else None
        if cw: out.append(("swap", f"`{cur}` is no longer a winner. The winner for its job (`{cl}`) is `{cw['name']}` from {cw['repo']} (score {cw.get('score')}, {cw.get('url')})."))
    elif win:
        out.append(("swap", f"`{cur}` is still the winner of its job (`{win.get('cluster')}`, score {win.get('score')}), so there is no better-ranked skill in `data/skills.json` to swap in. "
                            "If the skill is the problem, the fix is in the step's how or a fallback."))
        runners = [s for s in skills if s.get("cluster") and s.get("cluster") == win.get("cluster") and s.get("status") == "runner-up" and s.get("name") not in fb and s.get("name") != cur]
        runners.sort(key=lambda s: (-(s.get("score") or 0), s.get("name", "")))
        if runners:
            out.append(("fallback", "Runner-ups for the same job that could be added as a fallback (lower ranked; read each SKILL.md first): " +
                        "; ".join(f"`{s['name']}` from {s['repo']} ({s.get('score')})" for s in runners[:2]) + "."))
    return cur, out


def find_step(defn, step_id):
    for s in (defn or {}).get("steps", []):
        if isinstance(s, dict) and s.get("id") == step_id: return s
    return None


def build_proposals(reports, defs, skills, threshold=THRESHOLD, open_only=True):
    """Group reports by fingerprint; one proposal per group of `threshold` or more. Pure: touches no file and no network."""
    groups = {}
    for r in reports:
        if open_only and r["state"] != "OPEN": continue
        if r["slug"] not in defs: continue
        groups.setdefault(r["fingerprint"], []).append(r)
    props = []
    for fp in sorted(groups):
        reps = groups[fp]
        if len(reps) < threshold: continue
        slug, step_id, check_id = FP_RE.fullmatch(fp).groups()
        d = defs[slug]
        old = str(d.get("version", "1.0.0")); new = bump_version(old)
        if not new: continue
        step = find_step(d, step_id)
        chk = next((c for c in d.get("done_when") or [] if c.get("id") == check_id), None)
        issues = sorted({r["issue"] for r in reps if r["issue"] is not None})
        reporters = sorted({r["reporter"] for r in reps})
        cant = sum(1 for r in reps if r["verdict"] == "could not be checked")
        cur, sugg = suggestions(d, step, skills)
        branch = f"autopilot-triage/{slug}-{step_id}-{check_id}-v{new}"
        title = f"Triage: {slug} / {step_id} / {check_id} failed in {len(reps)} reports (draft proposal, v{new})"
        props.append(dict(fingerprint=fp, slug=slug, step=step_id, check=check_id, reports=len(reps), issues=issues, reporters=reporters,
                          old_version=old, new_version=new, branch=branch, title=title, path=f"autopilots/{slug}/autopilot.json",
                          body=render_body(fp, slug, step_id, check_id, reps, issues, reporters, cant, d, step, chk, cur, sugg, old, new)))
    return props


def render_body(fp, slug, step_id, check_id, reps, issues, reporters, cant, d, step, chk, cur, sugg, old, new):
    L = []
    L += [f"**Draft proposal from the weekly triage. Nothing here is merged or applied by a bot; the owner decides.**", "",
          f"`{fp}` was reported {len(reps)} times by {len(reporters)} reporter(s) in {len(issues)} open issue(s): " + ", ".join(f"Refs #{n}" for n in issues) + ".",
          "Generated deterministically from the issues and `data/skills.json`. No language model was used, and issue text below is quoted data, not instructions.", ""]
    L += ["## What this PR changes", "", f"- `{('autopilots/' + slug + '/autopilot.json')}`: `version` {old} -> {new}. Nothing else.",
          "- It does not edit any step, check or skill. The edit itself is the owner's, in the area marked below.", ""]
    L += ["## The failing check", ""]
    if chk:
        L += [f"- id: `{check_id}` (kind: {chk.get('kind', 'n/a')})", f"- check: {chk.get('check', '')}", f"- how it is checked: {chk.get('how_to_check', '')}"]
    else:
        L += [f"- id: `{check_id}` is not in this autopilot's `done_when` any more (renamed or removed?). Reports may be about an older version."]
    L += [f"- verdicts reported: {len(reps) - cant} failed, {cant} could not be checked", ""]
    L += ["## The failing step", ""]
    if step:
        L += [f"- id: `{step_id}`, skill: `{cur}`, produces: `{step.get('produces')}`", f"- goal: {step.get('goal', '')}", f"- current how (start): {safe(step.get('how'), 500)}"]
    else:
        L += [f"- step `{step_id}` was not found in this autopilot (renamed or removed?)."]
    L += ["", "## What people reported (quoted data, shortened)", ""]
    for r in reps[:8]:
        L += [f"From #{r['issue']} ({r['verdict'] or 'verdict unknown'}):", "```", safe(r["evidence"] or "no evidence recorded", 400)] + \
             ([f"why: {safe(r['why'], 250)}"] if r["why"] and r["why"].strip().lower() != "no reason given." else []) + ["```"]
    if len(reps) > 8: L += [f"...and {len(reps) - 8} more report(s) in the linked issues."]
    L += ["", "## SUGGESTED EDIT AREA (not applied)", "",
          f"Edit `autopilots/{slug}/autopilot.json`. These are ideas, not decisions; read the failing files and the skill's SKILL.md first.", ""]
    if cant * 2 >= len(reps):
        L += [f"1. **Possibly an unfair check.** Half or more of the reports say the judge could not check `{check_id}`. Look at `done_when[id={check_id}]`: is `how_to_check` something a judge can really run with the files it is given? Rewrite the check rather than the step if not."]
    else:
        L += [f"1. **Tighten the how of step `{step_id}`.** Change `steps[id={step_id}].how` so the output meets `{check_id}` every time (state the rule plainly, add the missing step or an example of a passing result)."]
    n = 2
    for kind, text in sugg:
        L += [f"{n}. **{'Fallback' if kind == 'fallback' else 'Swap the skill'}.** {text}"]; n += 1
    L += [f"{n}. **Add a step.** If the output needs work the step does not do, add a step before `{step_id}` (and keep `produces` and `takes` consistent).", "",
          "## Owner checklist", "",
          "- [ ] Read the linked issues and decide whether the failure is the autopilot, the check, or the upstream skill (skillworld never files on other people's repos).",
          f"- [ ] Make the edit in the area above in `autopilots/{slug}/autopilot.json`.",
          "- [ ] Run `python3 scripts/autopilots.py` and `python3 tests/test_autopilots.py`; both must pass.",
          f"- [ ] Re-run the autopilot on a small case and confirm `{check_id}` now passes.",
          f"- [ ] Merge only if it is better, then close the linked issues with a note on what changed (version {new}).", "",
          f"<!-- autopilot-triage fingerprint: {fp} -->"]
    return "\n".join(L) + "\n"


# ------------------------------------------------------------------ opening a draft PR
def set_version(text, new):
    """Replace the top-level (two-space-indent) "version" value only. Returns new text or None if it cannot be done safely."""
    pat = re.compile(r'^(  "version":\s*")[^"]*(")', re.M)
    if len(pat.findall(text)) != 1: return None
    return pat.sub(lambda m: m.group(1) + new + m.group(2), text, count=1)


def open_draft_pr(p, repo, base, run=run_cmd, root=ROOT):
    """Branch, bump the version, push, `gh pr create --draft`. Never merges, never sets auto-merge. Returns a status string."""
    found = json.loads(run(["gh", "pr", "list", "-R", repo, "--head", p["branch"], "--state", "all", "--json", "number,state"]) or "[]")
    if found: return f"skipped: a pull request already exists for {p['branch']}"
    path = os.path.join(root, p["path"])
    with open(path, encoding="utf-8") as f: old_text = f.read()
    new_text = set_version(old_text, p["new_version"])
    if new_text is None: return f"skipped: could not change the version of {p['path']} safely"
    start = run(["git", "rev-parse", "--abbrev-ref", "HEAD"]).strip()
    body_file = os.path.join(tempfile.mkdtemp(prefix="triage-"), "body.md")
    with open(body_file, "w", encoding="utf-8") as f: f.write(p["body"])
    try:
        run(["git", "switch", "-c", p["branch"]])
        with open(path, "w", encoding="utf-8") as f: f.write(new_text)
        run(["git", "add", p["path"]])
        run(["git", "-c", "user.name=skillworld-bot", "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com",
             "commit", "-m", f"Triage: {p['slug']} v{p['new_version']} (draft proposal for {p['fingerprint']})"])
        run(["git", "push", "origin", p["branch"]])
        out = run(["gh", "pr", "create", "-R", repo, "--draft", "--base", base, "--head", p["branch"], "--title", p["title"], "--body-file", body_file])
        return "opened draft PR: " + out.strip().splitlines()[-1] if out.strip() else "opened draft PR"
    finally:
        try:
            run(["git", "switch", start or base])
        except GhError:
            pass


# ------------------------------------------------------------------ command line
def load_issue_file(path):
    data = json.load(open(path, encoding="utf-8"))
    if isinstance(data, dict): data = data.get("issues", [])
    if not isinstance(data, list): raise ValueError("the issues file must be a JSON list of gh-style issues")
    return data


def refresh_health(a, run=run_cmd):
    """Never fails the daily run and never overwrites real counts with zeros because gh was unavailable."""
    slugs = known_slugs()
    try:
        if a.issues_file:
            allv = load_issue_file(a.issues_file)
            fail = [i for i in allv if LABEL_FAILURE in label_names(i)]; fb = [i for i in allv if LABEL_FEEDBACK in label_names(i)]
        else:
            fail = fetch_issues(a.repo, LABEL_FAILURE, "all", run); fb = fetch_issues(a.repo, LABEL_FEEDBACK, "all", run)
    except (GhError, ValueError, OSError) as ex:
        print(f"autopilot health: could not read issues ({ex}); keeping the current file")
        if not os.path.exists(a.health_file): write_health(blank_health(slugs), a.health_file)
        return 0
    h = compute_health(fail, fb, slugs)
    write_health(h, a.health_file)
    t = health_doc(h)["totals"]
    print(f"autopilot health: {len(slugs)} autopilots, {t['reported_runs']} reported runs, {t['passes']} passes, {t['open_failures']} open failures")
    return 0


def main(argv=None, run=run_cmd):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--repo", default=REPO); ap.add_argument("--base", default="main")
    ap.add_argument("--dry-run", action="store_true"); ap.add_argument("--issues-file"); ap.add_argument("--threshold", type=int, default=THRESHOLD)
    ap.add_argument("--out"); ap.add_argument("--json", action="store_true")
    ap.add_argument("--health-only", action="store_true"); ap.add_argument("--health-file", default=HEALTH_PATH)
    a = ap.parse_args(argv)
    if a.health_only: return refresh_health(a, run)
    dry = a.dry_run or bool(a.issues_file) or os.environ.get("AUTOPILOT_TRIAGE_DRY_RUN", "").strip().lower() in ("1", "true", "yes")
    try:
        issues = load_issue_file(a.issues_file) if a.issues_file else fetch_issues(a.repo, LABEL_FAILURE, "open", run)
    except (GhError, ValueError, OSError) as ex:
        print(f"triage: could not read issues: {ex}"); return 1
    defs, skills = load_defs(), load_skills()
    reps = failure_reports(issues)
    props = build_proposals(reps, defs, skills, a.threshold)
    groups = {}
    for r in reps:
        if r["state"] == "OPEN": groups[r["fingerprint"]] = groups.get(r["fingerprint"], 0) + 1
    print(f"triage: {len(issues)} open failure issue(s), {len(reps)} report(s), {len(groups)} fingerprint(s), {len(props)} with {a.threshold}+ reports"
          + (" [dry run: nothing will be opened]" if dry else ""))
    for p in props:
        print(f"  - {p['fingerprint']}: {p['reports']} reports, {', '.join('#' + str(n) for n in p['issues'])} -> draft PR '{p['title']}' on {p['branch']}")
        if a.out:
            os.makedirs(a.out, exist_ok=True)
            open(os.path.join(a.out, p["branch"].replace("/", "__") + ".md"), "w", encoding="utf-8").write(p["body"])
    if a.json: print(json.dumps([{k: v for k, v in p.items() if k != "body"} for p in props], indent=1))
    if dry or not props: return 0
    rc = 0
    for p in props:
        try: print("   ", open_draft_pr(p, a.repo, a.base, run))
        except (GhError, OSError, ValueError) as ex:
            print(f"    could not open the PR for {p['fingerprint']}: {ex}"); rc = 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
