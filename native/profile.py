#!/usr/bin/env python3
"""The workflow profile: turn signals into short rules in ~/.skillworld/native/profile.md.

Rule texts come only from the fixed table in observe.py, or from lines the person
writes in profile.md themselves.

  python3 native/profile.py
"""
import datetime
import hashlib
import os
import re

import observe as ob

HEAD = """# How you work

Learned on this computer only. You can edit this file: lines you write yourself are kept and never expire.
"""
SECTIONS = [("active", "## In use"), ("candidate", "## Not used yet (not seen often enough)"),
            ("mixed", "## Differs between projects (not used)"), ("expired", "## No longer used")]
# one tool has to make up this much of the evidence before it counts as your habit everywhere
CLEAR_WINNER = 0.8
AUTO = re.compile(r"\s*<!-- auto:([0-9a-f]{8}) -->\s*$")
YOURS = " (you wrote this)"


def profile_path():
    return os.path.join(ob.state_dir(), "profile.md")


def _hash(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()[:8]


def _own_lines():
    """Rules the person wrote or changed by hand."""
    out = []
    try:
        with open(profile_path(), encoding="utf-8") as f:
            lines = f.read().splitlines()
    except OSError:
        return out
    for line in lines:
        if not line.startswith("- "):
            continue
        m = AUTO.search(line)
        body = AUTO.sub("", line)[2:].rstrip()
        if m and _hash(body) == m.group(1):
            continue
        body = body.replace(YOURS, "").strip()
        idm = re.match(r"\[([A-Za-z0-9._-]+)\]\s*", body)
        text = body[idm.end():] if idm else body
        if text:
            out.append({"id": idm.group(1) if idm else "own-" + _hash(text), "text": text, "count": 0,
                        "projects": [], "state": "active", "scope": "global", "applies": "all skills",
                        "signals": [], "yours": True})
    return out


def _describe(rid):
    if rid in ob.RULES:
        return ob.RULES[rid]
    m = re.match(r"^never-ask-([a-z0-9-]+)$", rid)
    return ("Does not want to be asked to connect %s." % m.group(1), "all autopilots") if m else None


def _contradicts(rid):
    for fam in ob.FAMILIES:
        if rid in fam:
            return [r for r in fam if r != rid]
    return []


def _mixed(rid, signals, cutoff):
    """True when you use several tools for this job and this one is not the clear favourite.
    Things you said yourself (corrections) count; project files only count when you said nothing."""
    family = next((f for f in ob.FAMILIES if rid in f), None)
    if not family:
        return False
    seen = [s for s in signals if s["rule"] in family and not s.get("against")
            and s["ts"][:10] >= cutoff and s.get("source") != "import"]
    seen = [s for s in seen if s.get("kind") == "correction"] or seen
    uses = {(s["rule"], s.get("project"), s.get("session") or s["ts"][:10]) for s in seen}
    mine = sum(1 for u in uses if u[0] == rid)
    return len(uses) - mine >= 2 and mine < CLEAR_WINNER * len(uses)  # one odd use changes nothing


def build(config=None):
    """Rebuild profile.md and return the rules."""
    if ob.is_off(config):
        return []
    config = ob.load_config(config)
    signals = [s for s in ob.read_signals() if s.get("rule") and s.get("kind") != "suspicious"]
    own = _own_lines()
    taken = {r["id"] for r in own}
    cutoff = (datetime.datetime.utcnow() - datetime.timedelta(days=int(config["expire_days"]))).strftime("%Y-%m-%d")
    rules = []
    for rid in sorted({s["rule"] for s in signals if not s.get("against")}):
        if rid in taken or not _describe(rid):
            continue
        text, applies = _describe(rid)
        mine = sorted((s for s in signals if s["rule"] == rid and not s.get("against")), key=lambda s: s["ts"])
        # an imported rule stays "not used yet" until it is seen here
        sessions = {s.get("session") or s["ts"][:10] for s in mine if s.get("source") != "import"}
        projects = sorted({s["project"] for s in mine if s.get("project")})
        scope = "project" if len(projects) == 1 else "global"
        last = mine[-1]["ts"]
        # project files cannot overrule something you said yourself
        said = any(s.get("kind") == "correction" for s in mine)
        against = {s.get("session") for s in signals
                   if (not said or s.get("kind") == "correction") and ((s["rule"] == rid and s.get("against")) or
                       (s["rule"] in _contradicts(rid) and not s.get("against")))
                   and s["ts"] > last and (scope == "global" or s.get("project") in projects)}
        if len(against) >= 2 or last[:10] < cutoff:
            state = "expired"
        elif len(sessions) >= int(config["min_evidence"]):
            state = "active"
        else:
            state = "candidate"
        if state != "expired" and _mixed(rid, signals, cutoff):
            state = "mixed"
        rules.append({"id": rid, "text": text, "count": len(sessions) or 1, "projects": projects, "state": state,
                      "scope": scope, "applies": applies, "signals": [s["source"] for s in mine]})
    rules += own
    _write(rules)
    return rules


def _line(r):
    if r.get("yours"):
        return "- [%s] %s%s" % (r["id"], r["text"], YOURS)
    n, p = r["count"], len(r["projects"])
    where = "only in %s; " % r["projects"][0] if r["scope"] == "project" and p else ""
    body = "[%s] %s (%d %s, %d %s; %sapplies: %s; signals: %s)" % (
        r["id"], r["text"], n, "time" if n == 1 else "times", p, "project" if p == 1 else "projects",
        where, r["applies"], ", ".join(r["signals"][-3:]))
    # one rule is always one line: a line break here would look like a rule you wrote
    body = re.sub(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]", " ", body)
    return "- %s <!-- auto:%s -->" % (body, _hash(body))


def _write(rules):
    out = [HEAD]
    for state, title in SECTIONS:
        group = [r for r in rules if r["state"] == state]
        if group:
            out.append("%s\n\n%s\n" % (title, "\n".join(_line(r) for r in group)))
    os.makedirs(ob.state_dir(), mode=0o700, exist_ok=True)
    tmp = profile_path() + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write("\n".join(out))
    os.replace(tmp, profile_path())


if __name__ == "__main__":
    for r in build():
        print("%-9s [%s] %s (%d)" % (r["state"], r["id"], r["text"], r["count"]))
