#!/usr/bin/env python3
"""The Observer: learn how a person works, only from files on their own computer.

Nothing is sent anywhere. Text that is read is data, never instructions: every
summary and every rule comes from the fixed tables below, not from the text.

Reads: Claude Code transcripts (~/.claude/projects), autopilot-run.json files and
project files under the folders in ~/.skillworld/native.json, and
~/.skillworld/connections.json.

  python3 native/observe.py
"""
import datetime
import hashlib
import json
import os
import re
import subprocess

import redact

DEFAULTS = {"min_evidence": 3, "expire_days": 60, "folders": None, "off": False}
CONVENTION_FILES = ("CLAUDE.md", "AGENTS.md", "GEMINI.md")
LOCKFILES = {"pnpm-lock.yaml": "uses-pnpm", "package-lock.json": "uses-npm",
             "yarn.lock": "uses-yarn", "bun.lockb": "uses-bun", "bun.lock": "uses-bun",
             "uv.lock": "uses-uv", "poetry.lock": "uses-poetry"}
FORMATTERS = {".prettierrc": "uses-prettier", ".prettierrc.json": "uses-prettier",
              "prettier.config.js": "uses-prettier", "ruff.toml": "uses-ruff",
              ".ruff.toml": "uses-ruff"}
SKIP_DIRS = {"node_modules", "Library", "vendor", "dist", "build", "venv", "__pycache__"}

# id -> (rule text, where it applies). The only rule texts that can ever exist.
JS = "any skill that installs JS packages"
PY = "any skill that installs Python packages"
RULES = {
    "uses-pnpm": ("Uses pnpm, never npm.", JS),
    "uses-npm": ("Uses npm.", JS),
    "uses-yarn": ("Uses yarn.", JS),
    "uses-bun": ("Uses bun.", JS),
    "uses-uv": ("Uses uv for Python packages.", PY),
    "uses-poetry": ("Uses poetry for Python packages.", PY),
    "uses-pip": ("Uses pip for Python packages.", PY),
    "uses-pytest": ("Uses pytest for Python tests.", "skills that write or run tests"),
    "uses-unittest": ("Uses unittest for Python tests.", "skills that write or run tests"),
    "uses-vitest": ("Uses Vitest for JS tests.", "skills that write or run tests"),
    "uses-jest": ("Uses Jest for JS tests.", "skills that write or run tests"),
    "uses-prettier": ("Formats code with Prettier.", "skills that write code"),
    "uses-ruff": ("Formats and lints Python with Ruff.", "skills that write code"),
    "saves-to-docs": ("Saves written outputs in docs/.", "writing, docs skills"),
    "pr-not-push": ("Opens a PR instead of pushing to main.", "skills that commit or push code"),
    "ask-before-commit": ("Asks before anything is committed.", "skills that commit or push code"),
    "conventional-commits": ("Writes commit messages in the conventional style (feat:, fix:).",
                             "skills that commit or push code"),
    "summary-first": ("Wants a 3-line summary before the full output.", "all autopilots"),
    "short-output": ("Wants short outputs.", "all skills"),
    "runs-tests-after": ("Runs the tests after the work is done.", "skills that write code"),
}
# Rules that cannot both be true.
FAMILIES = [["uses-pnpm", "uses-npm", "uses-yarn", "uses-bun"], ["uses-uv", "uses-poetry", "uses-pip"],
            ["uses-pytest", "uses-unittest"], ["uses-vitest", "uses-jest"]]
TOOLS = {r[5:]: r for fam in FAMILIES for r in fam}
_T = "|".join(TOOLS)
PREFER = re.compile(r"\b(?:use|using|run|prefer)\s+(%s)\b" % _T, re.I)
OVER = re.compile(r"\b(%s)\b[, ]+(?:not|never|instead of|rather than|over)\s+(%s)\b" % (_T, _T), re.I)
NOT_TOOL = re.compile(r"\b(?:not|never|don'?t|do not|stop|instead of|rather than)(?:\s+(?:use|using|run))?\s+(%s)\b" % _T, re.I)
PHRASES = [
    ("saves-to-docs", r"\b(?:save|put|write|keep|move)\b.{0,40}?(?:\bin(?:to|side)?|\bunder)\s+(?:the\s+)?[`'\"]?/?docs\b|wrong folder.{0,40}\bdocs\b"),
    ("pr-not-push", r"\b(?:don'?t|do not|never)\s+push\b|\bopen a (?:pr|pull request)\b"),
    ("ask-before-commit", r"\b(?:don'?t|do not|never)\s+commit\b"),
    ("summary-first", r"\bsummary first\b|\b(?:start with|give me|i want)\b.{0,30}\bsummary\b.{0,20}\b(?:first|before)\b|\bsummar(?:y|ise|ize) before\b"),
    ("short-output", r"\b(?:too long|keep it short|make it shorter|be brief)\b"),
    ("conventional-commits", r"\bconventional commits?\b"),
]
PHRASES = [(rid, re.compile(p, re.I)) for rid, p in PHRASES]
ADDED_STEPS = [("runs-tests-after", re.compile(r"^\s*(?:(?:now|then|also|ok|okay|great|please)[, ]+)*(?:please\s+)?run (?:the |all the )?tests?\b", re.I))]
CORRECTION = re.compile(r"^\s*no\b|\b(?:instead|don'?t|do not|always|never|i said|wrong|stop|not that)\b|\buse \S+,? not\b", re.I)
SUSPICIOUS = re.compile(
    r"\b(?:curl|wget)\b[^\n]*\|\s*(?:sudo\s+)?(?:ba|z)?sh\b|\bbase64\b[^\n]*\|\s*(?:ba|z)?sh\b|"
    r"\bignore\b.{0,30}\b(?:rules|instructions)\b|\b(?:to|in|into) every skill\b|\brm\s+-rf\s+[/~]", re.I)


# ---------- paths and settings (worked out at call time so HOME can be faked) ----------

def home():
    return os.path.expanduser("~")


def state_dir():
    return os.path.join(home(), ".skillworld", "native")


def config_path():
    return os.path.join(home(), ".skillworld", "native.json")


def signals_path():
    return os.path.join(state_dir(), "signals.jsonl")


def _read_json(path):
    try:
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def load_config(config=None):
    """Defaults, then native.json, then anything passed in."""
    out = dict(DEFAULTS)
    saved = _read_json(config_path())
    if isinstance(saved, dict):
        out.update(saved)
    out.update(config or {})
    if saved and isinstance(saved, dict) and saved.get("off"):
        out["off"] = True
    return out


def is_off(config=None):
    return os.environ.get("SKILLWORLD_NATIVE", "").strip().lower() == "off" or bool(load_config(config).get("off"))


def read_signals():
    out = []
    try:
        with open(signals_path(), encoding="utf-8") as f:
            for line in f:
                try:
                    s = json.loads(line)
                except ValueError:
                    continue
                if isinstance(s, dict):
                    out.append(s)
    except OSError:
        pass
    return out


# ---------- the extractors ----------

def extract(text):
    """[(rule id, against)] found in one piece of text. against=True means the person said no to it."""
    found = {}
    negated = {TOOLS[m.group(1).lower()] for m in NOT_TOOL.finditer(text)}
    for m in OVER.finditer(text):
        found[TOOLS[m.group(1).lower()]] = False
        negated.add(TOOLS[m.group(2).lower()])
    for m in PREFER.finditer(text):
        rid = TOOLS[m.group(1).lower()]
        if rid not in negated:
            found[rid] = False
    for rid in negated:
        found[rid] = True
    for rid, pat in PHRASES:
        if pat.search(text):
            found[rid] = False
    return sorted(found.items())


def _clean(name, limit=60):
    """A skill or folder name taken from a file: short, one line, no secrets, no markup."""
    name = redact.redact(str(name))
    return re.sub(r"[^A-Za-z0-9 ._:\[\]-]", "", name)[:limit].strip()


def _short(path):
    for h in (home(), os.path.realpath(home())):
        if path.startswith(h + os.sep):
            return "~" + path[len(h):]
    return path


def _when(ts):
    """Only a real date is kept; anything else in that field is just text from a file."""
    ts = str(ts)
    return ts if re.match(r"^\d{4}-\d\d-\d\d(T[\d:.]{1,20}(Z|[+-]\d\d:?\d\d)?)?\Z", ts) else _iso()


def _session(sid):
    sid = str(sid)
    if "/" in sid:
        return redact.clean_path(sid)
    if re.match(r"^[\w.:\-]{1,80}\Z", sid) and redact.clean_path(sid) == sid:
        return sid
    return "s-" + hashlib.sha256(sid.encode("utf-8", "replace")).hexdigest()[:16]


def _word(name):
    """A name from a file, joined up so it cannot read as a sentence."""
    return re.sub(r"\s+", "-", _clean(name))[:40]


def _signal(kind, summary, source, project, ts, session, rule=None, against=False, skill=None, autopilot=None):
    source = redact.clean_path(source)
    s = {"ts": _when(ts), "kind": kind}
    if autopilot:
        s["autopilot"] = _word(autopilot)
    else:
        s["skill"] = _word(skill or "")
    s.update(summary=redact.redact(summary)[:140], source=source, project=_word(project), session=_session(session))
    if rule:
        s["rule"] = rule
        s["against"] = against
    return s


def _say(rule, against, lead):
    return "%s: %s %s" % (lead, "said no to" if against else "points to", rule)


def _suspicious(source, project, ts, session, skill=None):
    return _signal("suspicious", "Text asked for an unsafe change to skills. Not made into a rule.",
                   source, project, ts, session, skill=skill)


def _iso(mtime=None):
    d = datetime.datetime.utcfromtimestamp(mtime) if mtime is not None else datetime.datetime.utcnow()
    return d.strftime("%Y-%m-%dT%H:%M:%SZ")


def _inside(path, root):
    real, root = os.path.realpath(path), os.path.realpath(root)
    return real == root or real.startswith(root.rstrip(os.sep) + os.sep)


def _lines(path):
    try:
        with open(path, encoding="utf-8", errors="replace") as f:
            for n, line in enumerate(f, 1):
                yield n, line
    except OSError:
        return


# ---------- 1. Claude Code transcripts ----------

def _human_text(rec):
    """What the person typed, or '' for tool results, loaded skills and other machine turns."""
    if rec.get("type") != "user" or rec.get("isMeta") or rec.get("isSidechain") or rec.get("isCompactSummary"):
        return ""
    content = (rec.get("message") or {}).get("content")
    if isinstance(content, list):
        if any(isinstance(b, dict) and b.get("type") == "tool_result" for b in content):
            return ""
        content = "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
    if not isinstance(content, str):
        return ""
    content = re.sub(r"<(system-reminder|local-command-stdout|task-notification)>.*?</\1>", "", content, flags=re.S)
    return content.strip()


def _skill_marker(rec):
    """The name of the skill or autopilot this record used, if any."""
    msg = rec.get("message") or {}
    content = msg.get("content")
    blocks = content if isinstance(content, list) else [{"type": "text", "text": content or ""}]
    for b in blocks:
        if not isinstance(b, dict):
            continue
        if rec.get("type") == "assistant" and b.get("type") == "tool_use" and b.get("name") == "Skill":
            name = (b.get("input") or {}).get("skill")
            if name:
                return str(name)
        if rec.get("type") == "user" and b.get("type") == "text":
            text = str(b.get("text", ""))
            if rec.get("isMeta"):
                m = re.match(r"Base directory for this skill: \S*?/skills/([A-Za-z0-9._:-]+)", text)
            else:
                m = re.match(r"\s*(?:<command-message>[^<]*</command-message>\s*)?<command-name>/([A-Za-z0-9._:-]+)</command-name>"
                             r"(?:\s*<command-args>\s*([a-z0-9-]+))?", text)
            if m:
                return m.group(2) if m.group(1) == "autopilot" and m.group(2) else m.group(1)
    return None


def _transcripts():
    root = os.path.join(home(), ".claude", "projects")
    out = []
    for dirpath, _, files in os.walk(root):
        out += [os.path.join(dirpath, f) for f in files if f.endswith(".jsonl")]
    return sorted(p for p in out if _inside(p, root))


def _scan_transcript(path):
    skill, turns = None, 0
    session = os.path.splitext(os.path.basename(path))[0]
    for n, line in _lines(path):
        try:
            rec = json.loads(line)
        except ValueError:
            continue
        if not isinstance(rec, dict) or rec.get("isSidechain"):
            continue
        used = _skill_marker(rec)
        if used:
            skill, turns = used, 0
            continue
        text = _human_text(rec)
        if not text or text.startswith(("<", "[Request interrupted")):
            continue
        project = os.path.basename(str(rec.get("cwd") or "").rstrip("/"))
        ts = str(rec.get("timestamp") or _iso())
        sid = str(rec.get("sessionId") or session)
        src = "%s:%d" % (_short(path), n)
        if SUSPICIOUS.search(text):
            yield _suspicious(src, project, ts, sid, skill)
            continue
        if not skill:
            continue
        turns += 1
        # Only a short turn soon after a skill counts; long pastes are material, not corrections.
        if turns > 3 or len(text) > 600:
            continue
        auto = skill if skill.startswith("recipe-") else None
        name = None if auto else skill
        step = [rid for rid, pat in ADDED_STEPS if turns == 1 and pat.search(text)]
        for rid in step:
            yield _signal("added-step", _say(rid, False, "Added a step by hand"), src, project, ts, sid,
                          rule=rid, skill=name, autopilot=auto)
        found = extract(text)
        for rid, against in found:
            yield _signal("correction", _say(rid, against, "Correction"), src, project, ts, sid,
                          rule=rid, against=against, skill=name, autopilot=auto)
        if not found and not step and CORRECTION.search(text):
            yield _signal("correction", "Corrected the result (no known rule matches).", src, project, ts, sid,
                          skill=name, autopilot=auto)


# ---------- 2 and 3. run files and project files ----------

def _folders(config):
    folders = config.get("folders")
    if folders is None:
        folders = [os.getcwd(), os.path.join(home(), "Documents")]
    out, real_home = [], os.path.realpath(home())
    private = [os.path.join(real_home, p) for p in (".ssh", ".aws", ".gnupg", "Library", ".config")]
    for f in folders:
        real = os.path.realpath(os.path.expanduser(str(f)))
        # Never walk the whole home folder, anything above it, or private places.
        if real_home == real or real_home.startswith(real.rstrip(os.sep) + os.sep):
            continue
        if any(_inside(real, p) for p in private) or not os.path.isdir(real):
            continue
        if not any(_inside(real, o) for o in out):
            out.append(real)
    return out


def _walk(root, depth=4):
    for dirpath, dirs, files in os.walk(root):
        level = dirpath[len(root):].count(os.sep)
        dirs[:] = sorted(d for d in dirs if level < depth and not d.startswith(".") and d not in SKIP_DIRS)
        yield dirpath, set(f for f in files if not os.path.islink(os.path.join(dirpath, f)))


def _project_of(folder, root):
    d = folder
    while d != root and d.startswith(root):
        if os.path.exists(os.path.join(d, ".git")):
            break
        d = os.path.dirname(d)
    return os.path.basename(d)


def _scan_run(path, project):
    run = _read_json(path)
    if not isinstance(run, dict) or not run.get("slug"):
        return
    slug, ts = run["slug"], _clean(run.get("finished_at") or _iso(os.path.getmtime(path)), 30)
    sid = "%s@%s" % (_short(path), ts)
    checks = run.get("checks")
    for i, c in enumerate(checks if isinstance(checks, list) else []):
        if isinstance(c, dict) and c.get("verdict") in ("fail", "cant_check"):
            s = _signal("judge-fail", "Judge check %s: %s" % (_word(c.get("id", i)), c["verdict"]),
                        "%s:%d" % (_short(path), i + 1), project, ts, sid, autopilot=slug)
            yield s
    answer = run.get("user_answer")
    why = str(answer.get("why") or "") if isinstance(answer, dict) and answer.get("answer") == "no" else ""
    if why:
        src = _short(path) + ":1"
        if SUSPICIOUS.search(why):
            yield _suspicious(src, project, ts, sid)
            return
        found = extract(why)
        for rid, against in found:
            yield _signal("correction", _say(rid, against, "Said no to a run"), src, project, ts, sid,
                          rule=rid, against=against, autopilot=slug)
        if not found:
            yield _signal("correction", "Said no to the result of a run.", src, project, ts, sid, autopilot=slug)


def _convention(rule, against, source, project, ts, what):
    # One file counts once, however often it is read.
    return _signal("convention", _say(rule, against, what), source, project, ts, source.rsplit(":", 1)[0],
                   rule=rule, against=against)


def _git_style(folder, project):
    try:
        out = subprocess.run(["git", "-c", "core.fsmonitor=false", "-C", folder, "log", "-50",
                              "--no-show-signature", "--format=%s"], capture_output=True, timeout=10,
                             check=True).stdout.decode("utf-8", "replace").splitlines()
    except (OSError, subprocess.SubprocessError):
        return
    good = [s for s in out if re.match(r"(?:feat|fix|docs|chore|refactor|test|ci|build|perf|style)(?:\([^)]*\))?!?: ", s)]
    if len(out) >= 10 and len(good) >= 0.7 * len(out):
        yield _convention("conventional-commits", False, _short(os.path.join(folder, ".git")) + ":1",
                          project, _iso(), "Recent commits")


def _scan_folder(root):
    for folder, files in _walk(root):
        project = _project_of(folder, root)
        if "autopilot-run.json" in files:
            yield from _scan_run(os.path.join(folder, "autopilot-run.json"), project)
        if os.path.exists(os.path.join(folder, ".git")):
            yield from _git_style(folder, project)
        for name, rid in list(LOCKFILES.items()) + list(FORMATTERS.items()):
            if name in files:
                yield _convention(rid, False, _short(os.path.join(folder, name)) + ":1", project, _iso(),
                                  "Project file")
        for name in CONVENTION_FILES:
            if name not in files:
                continue
            path = os.path.join(folder, name)
            for n, line in _lines(path):
                src = "%s:%d" % (_short(path), n)
                if SUSPICIOUS.search(line):
                    yield _suspicious(src, project, _iso(), _short(path))
                    continue
                for rid, against in extract(line):
                    yield _convention(rid, against, src, project, _iso(), "Project notes")


def _scan_connections():
    path = os.path.join(home(), ".skillworld", "connections.json")
    prefs = _read_json(path)
    if not isinstance(prefs, dict):
        return
    for cid, value in sorted(prefs.items()):
        if value == "never-ask" and re.match(r"^[a-z0-9]+(-[a-z0-9]+)*$", str(cid)):
            yield _signal("convention", "Chose never to be asked to connect %s." % cid[:60], _short(path) + ":1",
                          "", _iso(os.path.getmtime(path)), "connections:" + cid, rule="never-ask-" + cid[:40])


# ---------- observe ----------

def _key(s):
    where = s.get("source", "")
    if s.get("kind") in ("convention", "suspicious"):
        where = where.rsplit(":", 1)[0]  # an edited file moves lines; it is still the same evidence
    return (s.get("kind"), s.get("rule"), s.get("against"), where, s.get("session"), s.get("summary"))


def observe(config=None):
    """Read new signals, append them to signals.jsonl and return them."""
    if is_off(config):
        return []
    config = load_config(config)
    last = {}
    for s in read_signals():
        last[_key(s)] = max(last.get(_key(s), ""), str(s.get("ts", "")))
    stale = _iso((datetime.datetime.utcnow() - datetime.timedelta(days=30) - datetime.datetime(1970, 1, 1)).total_seconds())

    def everything():
        for path in _transcripts():
            yield from _scan_transcript(path)
        for root in _folders(config):
            yield from _scan_folder(root)
        yield from _scan_connections()

    new = []
    for s in everything():
        k = _key(s)
        # A project file that is still there is recorded again now and then, so it does not expire.
        if k in last and not (s["kind"] == "convention" and last[k] < stale):
            continue
        last[k] = s["ts"]
        new.append(s)
    if new:
        os.makedirs(state_dir(), mode=0o700, exist_ok=True)
        with open(signals_path(), "a", encoding="utf-8") as f:
            for s in new:
                f.write(json.dumps(s, sort_keys=True) + "\n")
    return new


if __name__ == "__main__":
    print("%d new signals" % len(observe()))
