#!/usr/bin/env python3
"""Audit every autopilots/<slug>/autopilot.json for mechanical defects. Standard library only, no network, no LLM.

ERROR  schema or done_when invalid; unreadable definition; a skill or fallback that is not a final-set winner, is excluded or has
       risk flags; outputs that differ from what the steps produce; a step taking something nothing provides; next/before/related
       pointing at a missing autopilot; next/before loops; a done_when check naming a file the autopilot never produces;
       examples/input.md missing.
WARN   how-note over 80 words; fallback in use or autopilot dropped by the last build (data/autopilots_review.json); an
       engineer-level skill for a non-developer audience; autopilot in no path (paths.json); a numeric range in done_when with no
       input ask or how-note saying what happens when the person asks for something outside it.

It only reads; it never edits a definition. The report has no timestamps, so an unchanged tree gives a byte-identical report.

Usage: python3 scripts/autopilot_audit.py [--json] [--out data/autopilots_audit.json] [--root DIR]
Exit code: 1 if there is at least one ERROR, otherwise 0 (warnings never fail).
"""
import argparse, json, os, re, sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import autopilots as RC  # noqa: E402  (schema, done_when, handoff and graph rules live there)

ROOT = RC.ROOT
MAX_HOW_WORDS = 80
ERROR, WARN = "ERROR", "WARN"

# A file name inside a done_when check. Only the check text is read: how_to_check may create scratch files (a frame grab).
FILE_RE = re.compile(r"(?<![\w.\-/<>*])([A-Za-z0-9][\w\-]*(?:\.[A-Za-z0-9]+)*\.(?:md|mp4|srt|csv|xlsx|pptx|docx|pdf|html|png|jpg|jpeg|svg|json|txt))(?![\w\-])")
ALWAYS_PRESENT = {"autopilot-run.json", "README.md", "SKILL.md", "package.json"}   # the judge's record and ordinary project files
QUOTED = re.compile(r"(?<![A-Za-z])'.*?'(?![A-Za-z])")   # example text in a check is not a limit; apostrophes are left alone
NUM = r"(\d+(?:\.\d+)?)"
RANGES = [re.compile(r"\bbetween " + NUM + r" and " + NUM), re.compile(r"(?<![\w.#/\-])" + NUM + r"\s*(?:to|-|\u2013)\s*" + NUM + r"(?![\d/:]|\.\d)")]
OUTSIDE = re.compile(
    r"\boutside\b|\bout of range\b"
    r"|\bif (?:they|the person|the user) [^.;]{0,30}?\b(?:asks?|wants?|gives?|requests?)\b"
    r"|\basks? for (?:more|fewer|less|longer|shorter|a different|another)\b"
    r"|\bif (?:it is |there are )?(?:more|fewer|less|longer|shorter) than\b"
    r"|\b(?:longer|shorter|more|fewer) than that\b", re.I)


def load(root, rel, default):
    """(value, error). A missing file gives the default with no error; a broken one gives the default and says why."""
    p = os.path.join(root, rel)
    if not os.path.isfile(p): return default, None
    try:
        with open(p, encoding="utf-8") as f: return json.load(f), None
    except (ValueError, OSError) as e:
        return default, f"{rel}: cannot be read ({e})"


def def_file(root, slug):
    for fn in ("autopilot.json", RC.LEGACY_FILE):
        p = os.path.join(root, "autopilots", slug, fn)
        if os.path.isfile(p): return p
    return None


def skill_problem(name, winners, known):
    """Why this skill must not be used, or None. known = every name in data/skills.json, winners = name -> winning entry."""
    s = winners.get(name)
    if s is None:
        e = known.get(name)
        if e is None: return "is not in data/skills.json"
        if e.get("excluded"): return "is excluded"
        if e.get("risk_flags"): return "has risk flags"
        return "is not a final-set winner"
    if s.get("excluded"): return "is excluded"
    if s.get("risk_flags"): return "has risk flags"
    return None


def never_produced(r):
    """[(check id, file)] for files a done_when check names that nothing in the autopilot makes. Allowed: outputs, another format of an
    output (same stem: the stated fallback), files inside an output folder, files a step or input ask names, and the judge's record."""
    outs = [o for o in r.get("outputs", []) if isinstance(o, str)]
    stems = {o.split(".")[0] for o in outs if not o.endswith("/")}
    folders = [o for o in outs if o.endswith("/")]
    said = " ".join([str(s.get(k, "")) for s in r.get("steps", []) for k in ("goal", "how", "produces")] +
                    [str(i.get(k, "")) for i in r.get("inputs", []) for k in ("name", "ask")])
    named = set(FILE_RE.findall(said))
    bad = []
    for c in r.get("done_when") or []:
        text = c.get("check") if isinstance(c, dict) else None
        if not isinstance(text, str): continue
        in_folder = any(d in text for d in folders)
        for f in dict.fromkeys(FILE_RE.findall(text)):
            if f in outs or f in ALWAYS_PRESENT or f in named or f.split(".")[0] in stems or in_folder: continue
            bad.append((c.get("id"), f))
    return bad


def ranges_in(text):
    """Numeric ranges (low, high) as written, ignoring quoted example text and counts that start at zero."""
    text = QUOTED.sub(" ", text)
    found = []
    for rx in RANGES:
        for lo, hi in rx.findall(text):
            if 0 < float(lo) < float(hi) and (lo, hi) not in found: found.append((lo, hi))
    return found


def range_is_covered(lo, hi, r):
    """True when an input ask or a step note says what happens for a request outside lo..hi."""
    has = lambda n, t: re.search(r"(?<![\d.])" + re.escape(n) + r"(?![\d]|\.\d)", t) is not None
    texts = [i.get("ask", "") for i in r.get("inputs", [])] + [s.get(k, "") for s in r.get("steps", []) for k in ("goal", "how")]
    for t in texts:
        if not isinstance(t, str) or not OUTSIDE.search(t): continue
        if has(lo, t) and has(hi, t): return True
        if any(OUTSIDE.search(x) and (has(lo, x) or has(hi, x)) for x in re.split(r"(?<=[.!?;])\s+", t)): return True
    return False


def audit(root=ROOT):
    """The whole report as a dict: errors, warnings (counts) and findings (sorted, so it is deterministic)."""
    found = []
    def add(level, slug, code, message): found.append({"level": level, "autopilot": slug, "code": code, "message": message})
    def read(rel, default, level=ERROR):
        v, err = load(root, rel, default)
        if err: add(level, "(repo)", "unreadable", err)
        return v

    schema = read("autopilots/schema.json", None) or RC.J("autopilots/schema.json")
    lib = read("autopilots/step_library.json", {})
    skills = read("data/skills.json", [])
    if not skills: add(ERROR, "(repo)", "no-skills", "data/skills.json is missing or empty; run scripts/evaluate.py")
    winners = {s["name"]: s for s in skills if s.get("status") == "winner"}
    known = {s["name"]: s for s in skills}
    cards = {c["name"]: c for c in read("data/cards.json", [])}
    paths = read("paths.json", [])
    review = read("data/autopilots_review.json", [], WARN)
    in_path = {x for p in paths for x in (p.get("autopilots") or p.get("recipes") or [])}

    top = os.path.join(root, "autopilots")
    slugs = sorted(d for d in os.listdir(top) if def_file(root, d)) if os.path.isdir(top) else []
    defs, sound = {}, {}
    for slug in slugs:
        try:
            with open(def_file(root, slug), encoding="utf-8") as f: r = RC.expand(json.load(f), lib)
            if not isinstance(r, dict): raise ValueError("not a JSON object")
        except (ValueError, OSError, TypeError, AttributeError) as e:
            add(ERROR, slug, "schema", f"definition cannot be read: {e}"); continue
        defs[slug] = r

    for slug, r in defs.items():
        errs = [f"unknown step library id '{x['__missing__']}'" for x in r["steps"] if isinstance(x, dict) and "__missing__" in x]
        if not errs:
            errs = [e for e in RC.validate(r, schema) if e != "autopilot: missing 'done_when'"]
        for e in errs: add(ERROR, slug, "schema", e)
        dw = RC.done_when_errors(r, "autopilot")
        for e in dw: add(ERROR, slug, "done-when", e)
        if r.get("slug") != slug: add(ERROR, slug, "schema", "slug does not match folder")
        if not os.path.isfile(os.path.join(root, "autopilots", slug, "examples", "input.md")):
            add(ERROR, slug, "no-example", "examples/input.md is missing")
        if slug not in in_path: add(WARN, slug, "no-path", "in no path in paths.json")
        if errs: continue   # the rules below need a well-formed definition
        sound[slug] = r

        for e in RC.handoffs(r):
            if not e.startswith("output "): add(ERROR, slug, "handoff", e)
        outs, made = r["outputs"], [s["produces"] for s in r["steps"]]
        extra, unlisted = [o for o in outs if o not in made], [m for m in made if m not in outs]
        if extra: add(ERROR, slug, "outputs", "outputs no step produces: " + ", ".join(extra))
        if unlisted: add(ERROR, slug, "outputs", "step results missing from outputs: " + ", ".join(dict.fromkeys(unlisted)))
        for cid, f in never_produced(r): add(ERROR, slug, "done-when-file", f"done_when '{cid}' names {f}, which the autopilot never produces")

        dev = r["audience"] == "developer"
        uses = [(s["id"], s["skill"], "skill") for s in r["steps"]]
        for step, alts in r["fallbacks"].items():
            if not isinstance(alts, list): add(ERROR, slug, "schema", f"fallbacks.{step}: expected a list of skill names"); continue
            uses += [(step, a, "fallback") for a in alts]
        for step, name, kind in uses:
            why = skill_problem(name, winners, known)
            if why: add(ERROR, slug, "skill", f"step {step}: {kind} '{name}' {why}")
            if not dev and cards.get(name, {}).get("level") == "engineer":
                add(WARN, slug, "needs-terminal", f"step {step}: {kind} '{name}' is engineer-level but the audience is {r['audience']}")

        for s in r["steps"]:
            n = len(str(s.get("how") or "").split())
            if n > MAX_HOW_WORDS: add(WARN, slug, "long-how", f"step {s['id']}: how-note is {n} words (over {MAX_HOW_WORDS})")
        for c in r.get("done_when") or []:
            if not isinstance(c, dict) or not isinstance(c.get("check"), str): continue
            for lo, hi in ranges_in(c["check"]):
                if not range_is_covered(lo, hi, r):
                    add(WARN, slug, "range", f"done_when '{c.get('id')}' requires {lo} to {hi}; no input ask or how-note says what happens outside it")

    # next/before/related. Unsound definitions stay in the graph as bare names so that links to them are not reported as missing.
    graph = {k: (sound[k] if k in sound else {}) for k in slugs}
    for k, r in sound.items():   # feeds into an unsound target cannot be judged
        graph[k] = dict(r, next=[dict(n, feeds={}) if isinstance(n, dict) and n.get("autopilot") not in sound else n for n in r.get("next", [])])
    try:
        for e in RC.graph_errors(graph):
            head = e.split(":", 1)[0]
            add(ERROR, head if head in graph else "(graph)", "links", e.split(": ", 1)[1] if head in graph else e)
    except (KeyError, TypeError, AttributeError) as e:
        add(ERROR, "(graph)", "links", f"next/before/related is malformed: {e!r}")

    for x in review:
        if x.get("kind") == "fallback": add(WARN, x["slug"], "fallback-in-use", f"step {x.get('step')}: '{x.get('was')}' replaced by '{x.get('now')}'")
        elif x.get("kind") == "dropped": add(WARN, x["slug"], "dropped", f"dropped by the last build: {x.get('reason')}")

    found.sort(key=lambda f: (f["level"], f["autopilot"], f["code"], f["message"]))
    return {"autopilots": len(slugs), "errors": sum(f["level"] == ERROR for f in found), "warnings": sum(f["level"] == WARN for f in found),
            "findings": found}


def text_report(rep):
    out = [f"Autopilot audit: {rep['autopilots']} autopilots, {rep['errors']} ERRORs, {rep['warnings']} WARNs"]
    out += [f"ERROR {f['autopilot']} [{f['code']}] {f['message']}" for f in rep["findings"] if f["level"] == ERROR]
    warns = [f for f in rep["findings"] if f["level"] == WARN]
    for code in sorted({f["code"] for f in warns}):
        group = [f for f in warns if f["code"] == code]
        out.append(f"\nWARN {code} ({len(group)})")
        out += [f"  {f['autopilot']}: {f['message']}" for f in group]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description="Audit autopilot definitions for mechanical defects.")
    ap.add_argument("--json", action="store_true", help="print the report as JSON")
    ap.add_argument("--out", help="also write the JSON report to this file")
    ap.add_argument("--root", default=ROOT, help="repository root (default: this repo)")
    a = ap.parse_args(argv)
    rep = audit(a.root)
    body = json.dumps(rep, indent=1) + "\n"
    if a.out:
        with open(a.out, "w", encoding="utf-8") as f: f.write(body)
    sys.stdout.write(body if a.json else text_report(rep) + "\n")
    return 1 if rep["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
