#!/usr/bin/env python3
"""Turn a failed autopilot run into a private-by-default GitHub issue draft.

Input : an autopilot-run.json (written by the autopilot-judge skill) whose final_verdict is FAIL.
Output: a sanitized issue draft (title, body, fingerprint, labels, prefilled new-issue link) and a scrubber verdict.

What this script does NOT do: it never calls `gh` or the network, and it never files anything. The judge skill shows the
draft to the person, files it only after an explicit yes (see autopilots/_judge/SKILL.md, Part 3), and runs the gh commands
this script prints.

Privacy rules, enforced here:
  * The person's goal, their file names and their own words (the "why") are never copied from the run file.
    The "why" and any private-looking evidence must be paraphrased and passed in with --edits.
  * Every field is scrubbed. A draft with a path, a URL (other than skillworld's own), an email, an @handle, a long digit string,
    a secrets-looking token, a quoted passage or a file name that is not one of the autopilot's own outputs is REJECTED:
    no link is produced and the findings are printed (masked) so the text can be paraphrased and checked again.
  * The scrubber cannot recognise names or free-text content. The person reading the full draft before saying yes is the last gate.

Usage:
  python3 scripts/autopilot_issue.py <autopilot-run.json> [--edits edits.json] [--runtime "Claude Code"] [--model NAME]
                                     [--os macOS] [--upstream] [--out DIR] [--json]
  python3 scripts/autopilot_issue.py --print-labels      # tab-separated: name, colour, description (used by the daily workflow)
edits.json (all keys optional):
  {"why": "...", "evidence": {"<check-id>": "..."}, "runtime": "...", "model": "...", "os": "...", "upstream": true}

Setting: SKILLWORLD_ISSUES=ask|never (default ask). `never` skips silently (exit 4).
Exit codes: 0 draft is clean, 2 not a failed run / bad input, 3 draft rejected by the scrubber, 4 issues are switched off.
"""
import argparse, glob, json, os, platform, re, sys
from urllib.parse import quote, urlencode

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "Hitendra1632/skillworld"
TEMPLATE = "autopilot-failure.yml"
TEMPLATE_PATH = os.path.join(ROOT, ".github", "ISSUE_TEMPLATE", TEMPLATE)
NEW_ISSUE = f"https://github.com/{REPO}/issues/new"
LABEL_FAILURE = "autopilot-failure"
UPSTREAM_NO = "No, or not sure"
UPSTREAM_YES = "Yes, it looks like a problem in the upstream skill itself"
MAX_URL = 6500          # GitHub refuses very long query strings; above this the link carries only the short fields
MAX_WHY = 600
MAX_EVIDENCE = 500
RUNTIMES = {"claude code": "Claude Code", "claude app": "Claude app", "claude": "Claude app", "codex": "Codex", "gemini cli": "Gemini CLI", "gemini": "Gemini CLI"}

# (template field id, label). Must match .github/ISSUE_TEMPLATE/autopilot-failure.yml: tests check it.
FIELDS = [("autopilot", "Autopilot"), ("version", "Autopilot version"), ("step", "Failing step"), ("skill", "Skill that ran that step"),
          ("failed_checks", "Failed checks and what the judge saw"), ("why", "Why it was not what you wanted"), ("runtime", "Runtime"),
          ("model", "Model"), ("os", "Operating system"), ("fingerprint", "Fingerprint"), ("connections", "Connections used or skipped"), ("upstream", "Does the cause look like the upstream skill?")]
PRIVACY_LABEL = "I read this issue and it has none of my files, content, links, file paths, names, numbers, emails or keys."
SHORT_FIELDS = ("autopilot", "version", "step", "skill", "runtime", "model", "os", "fingerprint", "connections", "upstream")  # what a too-long link still carries

ID_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
SKILL_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*$")
VERSION_RE = re.compile(r"^[0-9][0-9.]*$")

# ---------------------------------------------------------------- the scrubber
EXTS = "md|json|csv|tsv|xlsx?|docx?|pptx?|pdf|png|jpe?g|gif|svg|webp|mp4|mov|mkv|webm|mp3|wav|m4a|txt|html?|py|js|ts|tsx|jsx|zip|ya?ml|srt|vtt|log|sql|ipynb|key|pem|env"
TLDS = "com|org|net|io|dev|app|co|ai|me|info|xyz|gg|ly|tv|fm|uk|de|us|ca|au|biz|edu|gov|shop|store|online|site|cloud"
OWN_URL = re.compile(r"(?i)(?:https?://)?(?:github\.com/Hitendra1632/skillworld|hitendra1632\.github\.io/skillworld)[\w/.#?=&%:-]*")
URL = re.compile(r"(?i)\b(?:https?|ftp|ftps|file|ssh|git|s3)://[^\s)>\]\"'`]+|\bwww\.[^\s)>\]\"'`]+")
BARE_DOMAIN = re.compile(rf"(?i)(?<![\w@./-])(?:[a-z0-9-]+\.)+(?:{TLDS})(?![\w-])(?:/[^\s)>\]\"'`]*)?")
EMAIL = re.compile(r"[\w.+%-]+@[\w-]+(?:\.[\w-]+)+")
HANDLE = re.compile(r"(?<![\w@/])@[A-Za-z0-9][A-Za-z0-9_-]{1,38}")
ISO_DATE = re.compile(r"\b\d{4}-\d{2}-\d{2}(?:[T ]\d{2}:\d{2}(?::\d{2})?(?:Z|[+-]\d{2}:?\d{2})?)?")
LONG_DIGITS = re.compile(r"(?<![\w.])\d{7,}(?![\w])")
PHONE = re.compile(r"(?<![\w.])\+?\(?\d{1,4}\)?(?:[\s.-]\(?\d{2,6}\)?){2,4}(?![\w])")
CARD = re.compile(r"(?<!\d)(?:\d[ -]?){13,19}(?!\d)")
IPV4 = re.compile(r"(?<![\w.])\d{1,3}(?:\.\d{1,3}){3}(?![\w.])")
SECRETS = [
    ("api-key", re.compile(r"\b(?:ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{20,}|\bgithub_pat_[A-Za-z0-9_]{20,}")),
    ("api-key", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}|\bsk_(?:live|test)_[A-Za-z0-9]{12,}|\bpk_(?:live|test)_[A-Za-z0-9]{12,}")),
    ("api-key", re.compile(r"\bAKIA[0-9A-Z]{12,}|\bAIza[0-9A-Za-z_-]{20,}|\bxox[abprs]-[A-Za-z0-9-]{10,}|\bya29\.[A-Za-z0-9_-]{20,}")),
    ("api-key", re.compile(r"\beyJ[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{8,}\.[A-Za-z0-9_-]{4,}")),
    ("private-key", re.compile(r"-----BEGIN [A-Z ]*(?:PRIVATE KEY|CERTIFICATE)-----")),
    ("secret-assignment", re.compile(r"(?i)\b(?:password|passwd|pwd|secret|api[_-]?key|access[_-]?key|auth[_-]?token|token)\b\s*[:=]\s*\S+")),
    ("secret-assignment", re.compile(r"(?i)\bbearer\s+[A-Za-z0-9._~+/=-]{8,}")),
]
LONG_TOKEN = re.compile(r"(?<![\w/.-])[A-Za-z0-9_+=-]{32,}(?![\w/.-])")
PATH_RES = [
    re.compile(r"(?<![\w:/.])~/[^\s]*"),
    re.compile(r"(?<![\w:/.<-])/[\w.@+-]+/[\w.@+-]+[^\s]*"),
    re.compile(r"(?<![\w:/.<-])/(?:Users|home|var|tmp|etc|opt|mnt|private|Volumes|usr|root|Documents|Desktop|Downloads)\b[^\s]*"),
    re.compile(r"(?<![\w/])\.{1,2}/[\w.@+-]+[^\s]*"),
    re.compile(r"\b[A-Za-z]:\\[^\s]*|\\\\[\w.-]+\\[^\s]*"),
    re.compile(rf"(?i)\b[\w.@+-]+/[\w.@+-]+\.(?:{EXTS})\b"),
]
FILE_NAME = re.compile(rf"(?i)(?<![\w/@-])[\w][\w.@+-]*\.(?:{EXTS})(?![\w-])")
QUOTED = [re.compile(r"\"([^\"\n]{12,})\""), re.compile(r"\u201c([^\u201d\n]{12,})\u201d"),
          re.compile(r"(?<![\w])'([^'\n]{12,})'(?![\w])"), re.compile(r"\u2018([^\u2019\n]{12,})\u2019")]
ALWAYS_OK_FILES = {"autopilot-run.json", "stage-check.json", "skill.md", "autopilot.json", "run-schema.json"}


def mask(s, keep=3):
    s = s.strip()
    return s[:keep] + "..." if len(s) > keep else "***"


def scrub(text, slug=None, allowed_files=(), trusted=False):
    """Everything private-looking in text, as [(kind, masked snippet)]. Empty list = clean.
    trusted=True is for the autopilot's own published check sentences: quoted wording and @type-style words are fine there.
    Allowed: skillworld's own links, the autopilot's own output folder (./<slug>-output/) and its declared file names."""
    if not isinstance(text, str): return [("not-text", "")]
    out = []
    t = text
    if slug: t = re.sub(rf"(?<![\w/.~-])\./{re.escape(slug)}-output/?", " ", t)
    t = OWN_URL.sub(" ", t)
    for m in EMAIL.finditer(t): out.append(("email", mask(m.group())))
    t = EMAIL.sub(" ", t)
    for m in URL.finditer(t): out.append(("url", mask(m.group(), 8)))
    t = URL.sub(" ", t)
    for m in BARE_DOMAIN.finditer(t): out.append(("url", mask(m.group(), 4)))
    t = BARE_DOMAIN.sub(" ", t)
    if not trusted:
        for m in HANDLE.finditer(t): out.append(("handle", mask(m.group(), 2)))
    t = HANDLE.sub(" ", t)
    for kind, rx in SECRETS:
        for m in rx.finditer(t): out.append((kind, mask(m.group(), 4)))
        t = rx.sub(" ", t)
    for m in LONG_TOKEN.finditer(t):
        tok = m.group()
        if re.search(r"[A-Za-z]", tok) and re.search(r"\d", tok): out.append(("secret-token", mask(tok, 4)))
    t = ISO_DATE.sub(" ", t)
    for rx in PATH_RES:
        for m in rx.finditer(t): out.append(("path", mask(m.group(), 4)))
        t = rx.sub(" ", t)
    for m in IPV4.finditer(t): out.append(("ip-address", mask(m.group(), 2)))
    t = IPV4.sub(" ", t)
    for m in LONG_DIGITS.finditer(t): out.append(("long-number", m.group()[:2] + "..."))
    for m in PHONE.finditer(t):
        if sum(c.isdigit() for c in m.group()) >= 9: out.append(("phone-number", m.group()[:2] + "..."))
    for m in CARD.finditer(t):
        if sum(c.isdigit() for c in m.group()) >= 13: out.append(("card-like-number", m.group()[:2] + "..."))
    ok = {f.lower() for f in allowed_files} | ALWAYS_OK_FILES
    for m in FILE_NAME.finditer(t):
        if m.group().lower() not in ok: out.append(("file-name", mask(m.group(), 3)))
    for rx in () if trusted else QUOTED:
        for m in rx.finditer(text):
            if len(m.group(1).split()) >= 2: out.append(("quoted-passage", mask(m.group(1), 4)))
    seen, uniq = set(), []
    for f in out:
        if f not in seen: seen.add(f); uniq.append(f)
    return uniq


# ---------------------------------------------------------------- the draft
def issues_setting(env=None):
    """SKILLWORLD_ISSUES: 'ask' (default) or 'never'. Anything else behaves as 'ask', which still needs an explicit yes."""
    v = ((env if env is not None else os.environ).get("SKILLWORLD_ISSUES") or "ask").strip().lower()
    return "never" if v == "never" else "ask"


def load_def(slug):
    p = os.path.join(ROOT, "autopilots", slug, "autopilot.json")
    if os.path.isfile(p):
        try: return json.load(open(p, encoding="utf-8"))
        except ValueError: return None
    return None


def allowed_files_for(defn, run):
    names = set()
    if defn:
        blob = " ".join([*(defn.get("outputs") or []), *(c.get("check", "") + " " + c.get("how_to_check", "") for c in defn.get("done_when") or [])])
        names |= {m.group().lower() for m in FILE_NAME.finditer(blob)}
    names |= {os.path.basename(f).lower() for f in (defn or {}).get("outputs") or []}
    return names


def os_family():
    return {"Darwin": "macOS", "Linux": "Linux", "Windows": "Windows"}.get(platform.system(), "other")


def clip(s, n):
    s = " ".join((s or "").split())
    return s if len(s) <= n else s[: n - 3].rstrip() + "..."


def build_draft(run, edits=None, os_name=None, check_text=None):
    """Build the draft from a run dict. Returns a dict:
      ok (bool), findings [{field, kind, snippet}], fields {id: text}, title, body, comment_body, fingerprint, fingerprints, labels, url, url_note, gh.
    ok is False (and url is None) whenever the scrubber found anything or a needed paraphrase is missing."""
    edits = edits or {}
    res = {"ok": False, "findings": [], "fields": {}, "title": None, "body": None, "comment_body": None, "fingerprint": None, "fingerprints": [],
           "labels": [LABEL_FAILURE], "url": None, "url_note": None, "gh": None, "error": None}
    if not isinstance(run, dict) or run.get("final_verdict") != "FAIL":
        res["error"] = "this run did not fail (final_verdict is not FAIL): nothing to report"; return res
    slug, version = str(run.get("slug", "")), str(run.get("version", ""))
    checks = [c for c in run.get("checks") or [] if isinstance(c, dict) and c.get("verdict") in ("fail", "cant_check")]
    findings = res["findings"]

    def flag(field, kind, snippet): findings.append({"field": field, "kind": kind, "snippet": snippet})

    if not ID_RE.fullmatch(slug): flag("autopilot", "bad-id", "slug is not a plain autopilot slug"); slug = "unknown"
    if not VERSION_RE.fullmatch(version): flag("version", "bad-id", "version is not a plain number like 1.0"); version = "0"
    defn = load_def(slug)
    allowed = allowed_files_for(defn, run)
    known = {c["id"]: c for c in (defn or {}).get("done_when") or []}
    if not checks and run.get("user_answer", {}).get("answer") == "no": checks = [{"id": "person-said-no", "verdict": "fail", "evidence": "", "step": "", "skill": ""}]
    if not checks: res["error"] = "the run file has no failed check"; return res

    entries, fps = [], []
    for c in checks:
        cid = str(c.get("id", ""))
        step, skill = str(c.get("step") or "unknown"), str(c.get("skill") or "unknown")
        if not ID_RE.fullmatch(cid): flag("failed_checks", "bad-id", "a check id is not a plain id"); cid = "unknown"
        if cid != "person-said-no" and known and cid not in known: flag("failed_checks", "unknown-check-id", mask(cid, 4))
        if not ID_RE.fullmatch(step) and step != "unknown": flag("step", "bad-id", "a step id is not a plain id"); step = "unknown"
        if skill != "unknown" and not SKILL_RE.fullmatch(skill): flag("skill", "bad-id", "a skill name is not a plain skill name"); skill = "unknown"
        # the check sentence: the autopilot's own public text when we have it, else whatever the run says (scrubbed below)
        text = (known[cid]["check"] if cid in known else (check_text or {}).get(cid) or str(c.get("check") or "")) if cid != "person-said-no" else \
            "The judge passed every check, but the person said this was not what they wanted."
        ev = (edits.get("evidence") or {}).get(cid)
        if ev is None: ev = str(c.get("evidence") or "")
        ev_clean = clip(ev, 10 ** 6)
        if len(ev_clean) > MAX_EVIDENCE: flag("failed_checks", "too-long", f"evidence for {cid} is over {MAX_EVIDENCE} characters: shorten and paraphrase it")
        for kind, snip in scrub(text, slug, allowed, trusted=cid in known or cid == "person-said-no"): flag("failed_checks", kind, snip)
        for kind, snip in scrub(ev_clean, slug, allowed): flag("failed_checks", kind, snip + f" (evidence of {cid})")
        fp = f"{slug}:{step}:{cid}"
        fps.append(fp)
        entries.append(dict(id=cid, verdict=str(c.get("verdict")), step=step, skill=skill, check=clip(text, 400), evidence=ev_clean, fp=fp))

    primary = entries[0]
    why = edits.get("why")
    ua = run.get("user_answer") or {}
    if why is None:
        if ua.get("answer") == "no" and (ua.get("why") or "").strip():
            flag("why", "needs-paraphrase", "the person's reason is in their own words: write a short paraphrase and pass it with --edits")
        why = "No reason given."
    why = clip(why, 10 ** 6)
    if len(why) > MAX_WHY: flag("why", "too-long", f"over {MAX_WHY} characters")
    for kind, snip in scrub(why, slug, allowed): flag("why", kind, snip)

    runtime_raw = str(edits.get("runtime") or "").strip()
    runtime = RUNTIMES.get(runtime_raw.lower(), runtime_raw) or "unknown"
    tried = [str(m.get("model") or "") for m in run.get("models") or [] if isinstance(m, dict) and m.get("step") == primary["step"]]
    model = str(edits.get("model") or ", then ".join(x for x in tried if x)[:80] or "unknown").strip() or "unknown"
    osn = str(edits.get("os") or os_name or os_family()).strip() or "other"
    for fld, val in (("runtime", runtime), ("model", model), ("os", osn)):
        limit = 80 if fld == "model" else 40   # a step that moved up a level lists two models
        if len(val) > limit: flag(fld, "too-long", f"over {limit} characters")
        for kind, snip in scrub(val, slug, allowed): flag(fld, kind, snip)

    lines = []
    for e in entries:
        lines.append(f"- `{e['id']}` ({'could not be checked' if e['verdict'] == 'cant_check' else 'failed'}; step `{e['step']}`, skill `{e['skill']}`): {e['check']}")
        lines.append(f"  The judge saw: {e['evidence'] or 'no evidence recorded.'}")
    upstream = UPSTREAM_YES if edits.get("upstream") else UPSTREAM_NO
    parts = []
    for key, label in (("used", "used"), ("offered_and_skipped", "skipped"), ("not_available", "not available")):
        vals = [str(x) for x in (run.get("connections") or {}).get(key) or []]
        if any(not ID_RE.fullmatch(x) for x in vals): flag("connections", "bad-id", "a connection entry is not a plain id"); vals = []
        if vals: parts.append(f"{label}: {', '.join(vals)}")
    fields = {"connections": "; ".join(parts) or "none",
              "autopilot": slug, "version": version, "step": primary["step"], "skill": primary["skill"], "failed_checks": "\n".join(lines), "why": why,
              "runtime": runtime, "model": model, "os": osn, "fingerprint": primary["fp"], "upstream": upstream}
    res["fields"] = fields
    res["fingerprint"], res["fingerprints"] = primary["fp"], fps
    res["labels"] = [LABEL_FAILURE, f"autopilot:{slug}"]
    res["title"] = f"Autopilot failure: {slug} / {primary['step']} / {primary['id']}"
    body = "".join(f"### {label}\n\n{fields[fid]}\n\n" for fid, label in FIELDS) + f"### Privacy\n\n- [x] {PRIVACY_LABEL}\n"
    res["body"] = body
    res["comment_body"] = (f"Another report of `{primary['fp']}` ({version}; {runtime}, {model}, {osn}).\n\nNew evidence:\n" + "\n".join(lines) +
                           f"\n\nWhy it was not what the person wanted: {why}\n")
    # last line of defence: the finished text must scrub clean as a whole
    for kind, snip in scrub(body + "\n" + res["title"], slug, allowed | {"autopilot-run.json"}, trusted=True):
        if not any(f["kind"] == kind for f in findings): flag("draft", kind, snip)
    # a link and a gh command are only ever produced for a clean draft
    if findings:
        res["fields"], res["body"], res["comment_body"] = {}, None, None   # a refused draft is not kept or shown: it may hold the private text
        return res
    res["ok"] = True
    res["url"], res["url_note"] = prefilled_url(res["title"], fields)
    res["gh"] = {
        "search": ["gh", "issue", "list", "-R", REPO, "--state", "open", "--label", LABEL_FAILURE, "--search", f'"{primary["fp"]}" in:body', "--json", "number,title,url"],
        "create": ["gh", "issue", "create", "-R", REPO, "--title", res["title"], "--body-file", "<issue-body.md>", "--label", ",".join(res["labels"])],
        "create_without_slug_label": ["gh", "issue", "create", "-R", REPO, "--title", res["title"], "--body-file", "<issue-body.md>", "--label", LABEL_FAILURE],
        "comment": ["gh", "issue", "comment", "<number>", "-R", REPO, "--body-file", "<issue-comment.md>"],
    }
    return res


def prefilled_url(title, fields):
    """A new-issue link that carries only template fields (and the title). Falls back to the short fields when the link would be too long."""
    def make(keys):
        q = [("template", TEMPLATE), ("title", title)] + [(k, fields[k]) for k in keys if fields.get(k)]
        return NEW_ISSUE + "?" + urlencode(q, quote_via=quote)
    full = make([fid for fid, _ in FIELDS])
    if len(full) <= MAX_URL: return full, None
    return make(SHORT_FIELDS), "The link is too long to carry the failed-checks text; paste it from the draft into the form."


# ---------------------------------------------------------------- labels (the daily workflow creates them; nothing here calls gh)
FIXED_LABELS = [(LABEL_FAILURE, "d93f0b", "The autopilot judge said an autopilot did not finish the job"),
                ("autopilot-feedback", "0e8a16", "How an autopilot went for someone"),
                ("autopilot-request", "5319e7", "Someone asked for a new autopilot"),
                ("autopilot-review", "fbca04", "The daily build dropped an autopilot step that needs a new skill"),
                ("workflow-feedback", "1d76db", "How a workflow went for someone"),
                ("suggestion", "bfdadc", "A suggested skill repo"),
                ("native-suggestion", "c2e0c6", "A change from Native skills that could help everyone")]


def label_lines():
    out = list(FIXED_LABELS)
    for p in sorted(glob.glob(os.path.join(ROOT, "autopilots", "*", "autopilot.json"))):
        slug = p.split(os.sep)[-2]
        if ID_RE.fullmatch(slug) and len(f"autopilot:{slug}") <= 50: out.append((f"autopilot:{slug}", "c5def5", f"Reports about the {slug} autopilot"))
    return out


# ---------------------------------------------------------------- command line
def render(res):
    out = []
    if res["error"]: return f"No draft: {res['error']}"
    out += [f"Title: {res['title']}", f"Labels: {', '.join(res['labels'])}", f"Fingerprint: {res['fingerprint']}"]
    if res["ok"]:
        out += ["", "----- issue body -----", res["body"], "----- end -----"]
        out += ["", f"Prefilled link (only template fields, nothing private):\n{res['url']}"]
        if res["url_note"]: out.append(res["url_note"])
    else:
        out += ["", "REJECTED by the scrubber. No link and no gh command were made. Paraphrase these and run it again with --edits:"]
        out += [f"  - {f['field']}: {f['kind']} ({f['snippet']})" for f in res["findings"]]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("run", nargs="?", help="path to autopilot-run.json")
    ap.add_argument("--edits"); ap.add_argument("--runtime"); ap.add_argument("--model"); ap.add_argument("--os", dest="os_name")
    ap.add_argument("--upstream", action="store_true", help="the cause looks like the upstream skill (the owner decides; nothing is filed there)")
    ap.add_argument("--out", help="write issue-body.md, issue-comment.md and issue-draft.json here (only for a clean draft)")
    ap.add_argument("--json", action="store_true"); ap.add_argument("--print-labels", action="store_true")
    a = ap.parse_args(argv)
    if a.print_labels:
        for n, c, d in label_lines(): print(f"{n}\t{c}\t{d}")
        return 0
    if issues_setting() == "never":
        print("SKILLWORLD_ISSUES=never: not drafting or filing a failure issue."); return 4
    if not a.run: ap.error("give the path to autopilot-run.json")
    try: run = json.load(open(a.run, encoding="utf-8"))
    except (OSError, ValueError) as ex:
        print(f"Cannot read {a.run}: {ex}", file=sys.stderr); return 2
    edits = {}
    if a.edits:
        try: edits = json.load(open(a.edits, encoding="utf-8"))
        except (OSError, ValueError) as ex:
            print(f"Cannot read {a.edits}: {ex}", file=sys.stderr); return 2
    for k in ("runtime", "model", "os_name"):
        if getattr(a, k): edits["os" if k == "os_name" else k] = getattr(a, k)
    if a.upstream: edits["upstream"] = True
    res = build_draft(run, edits)
    if res["error"]: print(render(res)); return 2
    if res["ok"] and a.out:
        os.makedirs(a.out, exist_ok=True)
        open(os.path.join(a.out, "issue-body.md"), "w", encoding="utf-8").write(res["body"])
        open(os.path.join(a.out, "issue-comment.md"), "w", encoding="utf-8").write(res["comment_body"])
        json.dump({k: res[k] for k in ("title", "labels", "fingerprint", "fingerprints", "url", "url_note", "gh")}, open(os.path.join(a.out, "issue-draft.json"), "w"), indent=1)
    print(json.dumps(res, indent=1) if a.json else render(res))
    return 0 if res["ok"] else 3


if __name__ == "__main__":
    sys.exit(main())
