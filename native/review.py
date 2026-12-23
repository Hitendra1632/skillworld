#!/usr/bin/env python3
"""The review queue: proposals, judge scores, accept and reject, rebuilds, conflicts and roll backs.

Nothing here changes a skill without a recorded yes, except the small changes
`auto_apply: "safe"` allows. Red (unsafe) changes are never built into a skill.
State lives in ~/.skillworld/native/: queue.json, rejected.json, skills.json,
history.jsonl (autopilot layers) and, per skill, .native/history.jsonl.
"""
import datetime
import difflib
import hashlib
import html
import json
import os
import re

import merge as M
import observe as ob
import profile as PR
import redact
import validate as V

NAME = re.compile(r"^[A-Za-z0-9][\w.\-]{0,80}$")
SELF = "skillworld-native"
BLOCK = re.compile(r"^[ \t]*<!--\s*native:change\s", re.M)
LAYER_LISTS = ("skip_steps", "add_steps", "reorder", "skill_swaps")


# ---------------------------------------------------------------- files

def state(*parts):
    return os.path.join(ob.state_dir(), *parts)


def read_text(path):
    try:
        with open(path, "rb") as f:
            return f.read().decode("utf-8", "replace")
    except OSError:
        return ""


def write_text(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "wb") as f:
        f.write(text.encode("utf-8"))
    os.replace(tmp, path)


def read_json(path, default):
    try:
        value = json.loads(read_text(path))
    except ValueError:
        return default
    return value if isinstance(value, type(default)) else default


def write_json(path, value):
    write_text(path, json.dumps(value, indent=1, sort_keys=True) + "\n")


def sha(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def now():
    return datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ")


def ago(days):
    return (datetime.datetime.utcnow() - datetime.timedelta(days=days)).strftime("%Y-%m-%dT%H:%M:%SZ")


# ---------------------------------------------------------------- installed skills

def roots():
    return [os.path.join(ob.home(), ".claude", "skills"), os.path.join(os.getcwd(), ".claude", "skills")]


def folders():
    """{name: folder} of every installed skill, including project installs seen before."""
    out = {}
    for name, path in read_json(state("skills.json"), {}).items():
        if NAME.match(name) and os.path.isfile(os.path.join(path, "SKILL.md")):
            out[name] = path
    for root in roots():
        if os.path.isdir(root):
            for name in sorted(os.listdir(root)):
                path = os.path.join(root, name)
                if NAME.match(name) and os.path.isfile(os.path.join(path, "SKILL.md")):
                    out[name] = os.path.realpath(path)
    return out


def tailored():
    """{name: folder} of the skills that have a .native/ folder."""
    return {n: d for n, d in folders().items() if os.path.isfile(os.path.join(d, ".native", "upstream", "SKILL.md"))}


def remember_folder(name, path):
    saved = read_json(state("skills.json"), {})
    if saved.get(name) != path:
        saved[name] = path
        write_json(state("skills.json"), saved)


def upstream(folder):
    return read_text(os.path.join(folder, ".native", "upstream", "SKILL.md"))


def info(folder):
    return read_json(os.path.join(folder, ".native", "upstream.json"), {})


def set_info(folder, **changes):
    value = info(folder)
    value.update(changes)
    write_json(os.path.join(folder, ".native", "upstream.json"), value)


def overlay_path(folder):
    return os.path.join(folder, ".native", "overlay.md")


# ---------------------------------------------------------------- history

def history_path(name):
    folder = tailored().get(name)
    return os.path.join(folder, ".native", "history.jsonl") if folder else state("history.jsonl")


def log(name, event, **more):
    path = history_path(name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    row = dict(more, ts=now(), skill=name, event=event)
    with open(path, "a", encoding="utf-8") as f:
        f.write(json.dumps(row, sort_keys=True) + "\n")


def history():
    paths = [state("history.jsonl")] + [os.path.join(d, ".native", "history.jsonl") for d in tailored().values()]
    rows = []
    for path in paths:
        for line in read_text(path).splitlines():
            try:
                row = json.loads(line)
            except ValueError:
                continue
            if isinstance(row, dict):
                rows.append(row)
    return sorted(rows, key=lambda r: str(r.get("ts", "")))


# ---------------------------------------------------------------- the queue

def queue():
    return read_json(state("queue.json"), [])


def save_queue(items):
    write_json(state("queue.json"), items)


def waiting(kind=None):
    return [e for e in queue() if e.get("status") == "waiting" and (not kind or e.get("type") == kind)]


def put(entry):
    """Add or replace by id."""
    items = [e for e in queue() if e["id"] != entry["id"]]
    entry.setdefault("status", "waiting")
    entry.setdefault("created", now())
    items.append(entry)
    save_queue(items)
    return entry


def find(cid):
    """A waiting entry by full id, or by the change name when only one has it."""
    items = waiting()
    hits = [e for e in items if e["id"] == cid] or [e for e in items if e["id"].split(":")[-1] == cid]
    if len(hits) != 1:
        raise ValueError("No waiting change called %s." % cid if not hits else
                         "More than one change is called %s. Use the full id, such as %s." % (cid, hits[0]["id"]))
    return hits[0]


def set_status(cid, status, **more):
    items = queue()
    for e in items:
        if e["id"] == cid:
            e.update(more, status=status)
    save_queue(items)


# ---------------------------------------------------------------- overlays and rebuilds

def blocks(overlay):
    """[(change dict, its Markdown)] in file order."""
    text = (overlay or "").replace("\r\n", "\n")
    starts = [m.start() for m in BLOCK.finditer(text)]
    out = []
    for i, at in enumerate(starts):
        part = text[at: starts[i + 1] if i + 1 < len(starts) else len(text)].strip("\n")
        for c in M.parse_overlay(part):
            out.append((c, part))
    return out


def join(parts):
    return "".join(p.strip("\n") + "\n\n" for p in parts)


def safe_overlay(overlay, up):
    """The overlay without its red changes, and {id: problems} for those."""
    bad = V.check_overlay(overlay, up)
    keep = [b for n, (c, b) in enumerate(blocks(overlay), 1) if (c["id"] or "change-%d" % n) not in bad]
    return join(keep), bad


def expected(name, folder):
    """What SKILL.md must be: (text, conflicts, red)."""
    up = upstream(folder)
    if info(folder).get("reverted"):
        return up, [], {}
    good, bad = safe_overlay(read_text(overlay_path(folder)), up)
    text, conflicts = M.merge(up, good, info(folder).get("slug") or name, info(folder).get("source_hash") or sha(up))
    return text, conflicts, bad


def rebuild(name, reapply=False):
    """Write SKILL.md from upstream + overlay. Queue what does not fit. Returns (conflicts, red)."""
    folder = tailored()[name]
    if reapply and info(folder).get("reverted"):
        set_info(folder, reverted=False)
    text, conflicts, bad = expected(name, folder)
    if text == upstream(folder):
        with open(os.path.join(folder, ".native", "upstream", "SKILL.md"), "rb") as f:
            original = f.read()
        with open(os.path.join(folder, "SKILL.md"), "wb") as f:
            f.write(original)
    else:
        write_text(os.path.join(folder, "SKILL.md"), text)
    sync(name, "conflict", {("%s:%s" % (name, "size" if c["id"] == "*" else c["id"])):
                            {"op": c["op"], "reasons": [c["reason"]]} for c in conflicts})
    sync(name, "red", {"%s:%s" % (name, cid): {"reasons": why} for cid, why in bad.items()}, keep_proposed=True)
    return conflicts, bad


def sync(name, kind, found, keep_proposed=False):
    """Make the waiting entries of one kind for one skill match what was found."""
    items = queue()
    for e in items:
        if e.get("skill") == name and e.get("type") == kind and e.get("status") == "waiting" \
                and e["id"] not in found and not (keep_proposed and e.get("proposed")):
            e["status"] = "resolved"
    for cid, more in found.items():
        old = next((e for e in items if e["id"] == cid and e.get("type") == kind), None)
        if old:
            if old["status"] == "resolved":
                old["status"] = "waiting"
            old.update(more)
        else:
            items = [e for e in items if e["id"] != cid]
            items.append(dict(more, id=cid, type=kind, skill=name, status="waiting", created=now()))
    save_queue(items)


def revert(name, forget=False):
    folder = tailored().get(name)
    if not folder:
        raise ValueError("%s has no native changes." % name)
    with open(os.path.join(folder, ".native", "upstream", "SKILL.md"), "rb") as f:
        original = f.read()
    with open(os.path.join(folder, "SKILL.md"), "wb") as f:
        f.write(original)
    set_info(folder, reverted=True)
    if forget and os.path.exists(overlay_path(folder)):
        os.remove(overlay_path(folder))
    save_queue([e for e in queue() if not (e.get("skill") == name and (forget or e.get("type") == "conflict"))])
    log(name, "forgot" if forget else "reverted")


def diff(before, after, name="SKILL.md"):
    return "\n".join(difflib.unified_diff(before.splitlines(), after.splitlines(),
                                          "catalogue " + name, "yours " + name, lineterm="", n=2))


# ---------------------------------------------------------------- autopilots

def autopilot_skill(slug):
    return folders().get("autopilot-" + slug) or folders().get("recipe-" + slug)


def autopilot_def(slug):
    """The parts of an installed conductor that the safety rules need, or None."""
    folder = autopilot_skill(slug)
    if not folder:
        return None
    text = read_text(os.path.join(folder, "SKILL.md"))
    ver = re.search(r"This autopilot is version ([\w.]+?)\.(?:\s|$)", text)
    steps = []
    for m in re.finditer(r"^- \*\*Step \d+\. ([\w\-]+)\*\*: use the `([\w\-]+)` skill\.(.*)$", text, re.M):
        rest = m.group(3)
        made = re.search(r"Saves: `([^`]+)`", rest)
        reads = re.search(r"Reads: (.*?)Saves:", rest)
        steps.append({"id": m.group(1), "skill": m.group(2), "produces": made.group(1) if made else "",
                      "takes": re.findall(r"`([^`]+)`", reads.group(1)) if reads else [],
                      "checkpoint": "**Checkpoint:" in rest})
    done = re.search(r"^## Done when\s*$(.*?)(?=^## |\Z)", text, re.M | re.S)
    return {"slug": slug, "version": ver.group(1) if ver else "", "steps": steps,
            "inputs": [{"name": n} for n in re.findall(r"^- `([\w\-]+)`: \"", text, re.M)],
            "done_when": [done.group(1) if done else ""], "outputs": []}


def layer_path(slug):
    return state("autopilots", slug + ".json")


def layers():
    folder = state("autopilots")
    names = sorted(os.listdir(folder)) if os.path.isdir(folder) else []
    return {n[:-5]: read_json(os.path.join(folder, n), {}) for n in names if n.endswith(".json") and NAME.match(n[:-5])}


def layer_problems(slug, layer):
    definition = autopilot_def(slug)
    if not definition:
        return ["the autopilot is not installed: %s" % slug]
    try:
        return V.check_layer(layer, definition, set(folders()))
    except (AttributeError, TypeError, KeyError):
        return ["the layer file is not in the expected shape"]


def add_item(layer, key, item, name=None):
    layer = json.loads(json.dumps(layer))
    if key in LAYER_LISTS:
        ident = lambda x: x.get("id") or x.get("step")
        layer[key] = [x for x in layer.get(key, []) if ident(x) != ident(item)] + [item]
    elif key == "known_inputs":
        layer.setdefault(key, {})[name] = item
    else:
        layer[key] = item
    return layer


def drop_item(layer, key, item, name=None):
    layer = json.loads(json.dumps(layer))
    if key in LAYER_LISTS:
        layer[key] = [x for x in layer.get(key, []) if x != item]
    elif key == "known_inputs":
        layer.get(key, {}).pop(name, None)
    else:
        layer.pop(key, None)
    return layer


def check_layers():
    """Queue layer entries that no longer fit the installed autopilot."""
    for slug, layer in layers().items():
        definition = autopilot_def(slug)
        if not definition:
            continue
        ids = {s["id"] for s in definition["steps"]} | {s.get("id") for s in layer.get("add_steps", [])}
        gone = {}
        refs = [("skip_steps", x.get("id")) for x in layer.get("skip_steps", [])]
        refs += [("add_steps", x.get("after")) for x in layer.get("add_steps", [])]
        refs += [("reorder", x.get("id")) for x in layer.get("reorder", [])]
        refs += [("skill_swaps", x.get("step")) for x in layer.get("skill_swaps", [])]
        for key, sid in refs:
            if sid not in ids:
                gone["%s:%s-%s" % (slug, key, sid)] = {"op": key, "reasons": [
                    "the step %s is no longer in this autopilot (now version %s)" % (sid, definition["version"])]}
        sync(slug, "conflict", gone)


# ---------------------------------------------------------------- rules

def rules(config=None):
    return {r["id"]: r for r in PR.build(config)}


def rejected_before(name, rule, op, count):
    old = read_json(state("rejected.json"), {}).get("%s|%s|%s" % (name, rule, op))
    return old is not None and not count >= 2 * max(1, old)


def _auto_on(config):
    return ob.load_config(config).get("auto_apply") == "safe"


# ---------------------------------------------------------------- proposals

def propose(name, text, config=None, imported=False):
    """Queue the Tailor's proposal. Returns one line per change saying what happened."""
    if ob.is_off(config):
        return ["Native is switched off."]
    if not NAME.match(name):
        return ["Not a skill name: %s" % name[:60]]
    if text.lstrip().startswith("{"):
        return propose_layer(name, text, config, imported)
    folder = tailored().get(name)
    if not folder:
        return ["%s is not ready for native changes. Run: skillworld native init" % name]
    known, out = rules(config), []
    found = blocks(text)
    if not found:
        return ["No changes found. Each one starts with <!-- native:change id=... op=... rule=... -->"]
    for c, block in found:
        cid, rule, op = c["id"], c["rule"], c["op"]
        if not cid or not NAME.match(cid) or not rule or not NAME.match(rule):
            out.append("skipped: a change needs a plain id and a rule=")
            continue
        full, r = "%s:%s" % (name, cid), known.get(rule)
        if redact.has_secret(block):
            out.append("%s skipped: it looks like it holds a secret or personal detail" % redact.redact(full))
            continue
        if not imported and (not r or r["state"] != "active"):
            out.append("%s skipped: %s is not an active rule" % (full, rule))
            continue
        count = r["count"] if r else 0
        if rejected_before(name, rule, op, count):
            out.append("%s skipped: you said no to this before" % full)
            continue
        up = upstream(folder)
        current = safe_overlay(read_text(overlay_path(folder)), up)[0]
        before = M.merge(up, current, name, sha(up))[0]
        rest = join([b for x, b in blocks(current) if x["id"] != cid])
        problems = V.check_overlay(rest + block, up).get(cid, [])
        after, conflicts = M.merge(up, rest + block, name, sha(up))
        mine = [x["reason"] for x in conflicts if x["id"] in (cid, "*")]
        if mine:
            out.append("%s skipped: %s" % (full, "; ".join(mine)))
            continue
        entry = {"id": full, "type": "red" if problems else "change", "skill": name, "op": op, "rule": rule,
                 "block": block, "reasons": problems, "proposed": True, "diff": diff(before, after),
                 "imported": imported}
        put(entry)
        log(name, "proposed", change=full, op=op, rule=rule, red=bool(problems))
        if problems:
            out.append("%s is RED, this changes what the skill is allowed to do: %s" % (full, "; ".join(problems)))
        elif op == "description" and not imported and _auto_on(config) and V.auto_safe(c, up):
            accept(full, config, auto=True)
            out.append("%s applied on its own (auto_apply is safe)" % full)
        else:
            out.append("%s is waiting for your yes" % full)
    return out


def propose_layer(slug, text, config=None, imported=False):
    try:
        proposal = json.loads(text)
        assert isinstance(proposal, dict)
    except (ValueError, AssertionError):
        return ["The autopilot layer is not valid JSON."]
    definition = autopilot_def(slug)
    if not definition:
        return ["The autopilot %s is not installed." % slug]
    items = []
    for key, value in proposal.items():
        if key in ("slug", "source_version"):
            continue
        if key in LAYER_LISTS and isinstance(value, list):
            items += [(key, x, None) for x in value if isinstance(x, dict)]
        elif key == "known_inputs" and isinstance(value, dict):
            items += [(key, v, n) for n, v in value.items()]
        else:
            items.append((key, value, None))
    known, out = rules(config), []
    current = layers().get(slug, {})
    for key, item, name in items:
        label = str(name or (item.get("id") or item.get("step") if isinstance(item, dict) else "") or "")
        full = "%s:%s" % (slug, re.sub(r"[^\w.\-]", "", "%s-%s" % (key, label)).strip("-"))
        rule = item.get("rule") if isinstance(item, dict) else None
        if redact.has_secret(json.dumps({str(name): item})):
            out.append("%s skipped: it looks like it holds a secret or personal detail" % redact.redact(full))
            continue
        if isinstance(item, dict):  # only you can say an answer is used silently
            item = {k: v for k, v in item.items() if k != "you_said_silent"}
        if key == "checkpoints":
            out.append("%s skipped: only you can turn a checkpoint off, by editing the layer file" % full)
            continue
        r = known.get(rule)
        if not imported and (not r or r["state"] != "active"):
            out.append("%s skipped: it needs rule= with an active rule" % full)
            continue
        if rejected_before(slug, rule, key, r["count"] if r else 0):
            out.append("%s skipped: you said no to this before" % full)
            continue
        after = add_item(current, key, item, name)
        after.update(slug=slug, source_version=definition["version"])
        problems = layer_problems(slug, after)
        problems = [p for p in problems if p not in (layer_problems(slug, current) if current else [])]
        put({"id": full, "type": "red" if problems else "layer", "skill": slug, "op": key, "rule": rule,
             "item": item, "name": name, "reasons": problems, "proposed": True, "imported": imported,
             "diff": "+ %s: %s" % (key, json.dumps({name: item} if name else item, sort_keys=True))})
        log(slug, "proposed", change=full, op=key, rule=rule, red=bool(problems))
        out.append("%s is RED: %s" % (full, "; ".join(problems)) if problems else "%s is waiting for your yes" % full)
    return out or ["Nothing to propose."]


# ---------------------------------------------------------------- the judge's scores

def _fits(value):
    if isinstance(value, str) and "/" in value:
        value = value.split("/")
    followed, total = (int(value[0]), int(value[1])) if isinstance(value, (list, tuple)) else (int(value), 0)
    return followed, total


def _hide(value):
    if isinstance(value, dict):
        return {redact.redact(str(k)): _hide(v) for k, v in value.items()}
    if isinstance(value, list):
        return [_hide(v) for v in value]
    return redact.redact(value) if isinstance(value, str) else value


def judge_accept(tasks):
    """(accept, why). Native must never do worse on completed and must do better on fits."""
    if not tasks:
        return False, "no tasks were compared"
    sums = {"upstream": [0, 0], "native": [0, 0]}
    try:
        for n, t in enumerate(tasks, 1):
            done = {side: str(t[side]["completed"]).lower() == "pass" for side in sums}
            if done["upstream"] and not done["native"]:
                return False, "your version did not finish task %d, the catalogue one did" % n
            if not done["native"]:
                return False, "your version did not finish task %d" % n
            for side in sums:
                followed, total = _fits(t[side]["fits"])
                sums[side][0] += followed
                sums[side][1] += total
    except (KeyError, TypeError, ValueError, IndexError):
        return False, "the scores are incomplete"
    if sums["native"][0] <= sums["upstream"][0]:
        return False, "your version does not follow more of your rules (%d against %d)" % (
            sums["native"][0], sums["upstream"][0])
    return True, "finished every task and follows more of your rules (%d against %d)" % (
        sums["native"][0], sums["upstream"][0])


def score(cid, tasks, config=None):
    """Record the judge's scores for one waiting change and apply the acceptance rule."""
    e = find(cid)
    ok, why = judge_accept(tasks)
    tasks = _hide(tasks)
    log(e["skill"], "judged", change=e["id"], accept=ok, why=why, scores=tasks)
    record = {"accept": ok, "why": why, "tasks": len(tasks or [])}
    if not ok:
        set_status(e["id"], "judge-rejected", judge=record)
        return "%s rejected by the judge: %s" % (e["id"], why)
    set_status(e["id"], "waiting", judge=record)
    if e["type"] == "change" and not e.get("imported") and _auto_on(config):
        c = blocks(e["block"])[0][0]
        if V.auto_safe(c, upstream(tailored()[e["skill"]])):
            accept(e["id"], config, auto=True)
            return "%s passed and was applied on its own (auto_apply is safe)" % e["id"]
    return "%s passed the judge and waits for your yes" % e["id"]


# ---------------------------------------------------------------- yes and no

def accept(cid, config=None, auto=False):
    e = find(cid)
    name, kind = e["skill"], e["type"]
    if kind == "red":
        raise ValueError("%s is red (%s). Native never applies this. If you want it, make your own copy of the "
                         "skill and add it there." % (e["id"], "; ".join(e.get("reasons", []))))
    if kind == "conflict":
        raise ValueError("%s is a conflict: the place it changed is gone. Use reject to drop the change, "
                         "or edit .native/overlay.md." % e["id"])
    event = "auto-applied" if auto else "accepted"
    if kind == "rollback":
        roll_back(name, e["target"])
        set_status(e["id"], "accepted")
        return "%s rolled back" % e["target"]
    if kind == "layer":
        layer = add_item(layers().get(name, {}), e["op"], e["item"], e.get("name"))
        layer.update(slug=name, source_version=(autopilot_def(name) or {}).get("version", ""))
        problems = layer_problems(name, layer)
        if problems:
            raise ValueError("Not applied: " + "; ".join(problems))
        write_json(layer_path(name), layer)
        log(name, event, change=e["id"], op=e["op"], rule=e["rule"], item=e["item"], input=e.get("name"))
    else:
        folder = tailored()[name]
        up = upstream(folder)
        c = blocks(e["block"])[0][0]
        overlay = read_text(overlay_path(folder))
        new = join([b for x, b in blocks(overlay) if x["id"] != c["id"]] + [e["block"]])
        problems = V.check_overlay(new, up).get(c["id"])
        if problems:
            raise ValueError("Not applied: " + "; ".join(problems))
        write_text(overlay_path(folder), new)
        set_info(folder, reverted=False)
        log(name, event, change=e["id"], op=e["op"], rule=e["rule"])
        rebuild(name)
    set_status(e["id"], "accepted")
    return "%s applied" % e["id"]


def _remove_change(name, cid):
    """Take one live change out of an overlay or a layer."""
    bare = cid.split(":", 1)[-1]
    folder = tailored().get(name)
    if folder and any(c["id"] == bare for c, _ in blocks(read_text(overlay_path(folder)))):
        write_text(overlay_path(folder), join([b for c, b in blocks(read_text(overlay_path(folder))) if c["id"] != bare]))
        rebuild(name)
        return
    row = next((r for r in reversed(history()) if r.get("change") == cid and "item" in r), None)
    if row and name in layers():
        write_json(layer_path(name), drop_item(layers()[name], row["op"], row["item"], row.get("input")))


def reject(cid, config=None):
    e = find(cid)
    name = e["skill"]
    if e["type"] == "rollback":
        set_status(e["id"], "rejected")
        log(name, "rollback-rejected", change=e["target"])
        return "%s stays" % e["target"]
    if e["type"] == "conflict" or (e["type"] == "red" and not e.get("proposed")):
        _remove_change(name, e["id"])
    if e.get("rule"):
        r = rules(config).get(e["rule"])
        saved = read_json(state("rejected.json"), {})
        saved["%s|%s|%s" % (name, e["rule"], e["op"])] = r["count"] if r else 1
        write_json(state("rejected.json"), saved)
    set_status(e["id"], "rejected")
    log(name, "rejected", change=e["id"], op=e.get("op"), rule=e.get("rule"))
    return "%s rejected" % e["id"]


# ---------------------------------------------------------------- correction rate and roll back

def plain_name(name):
    return re.sub(r"^(autopilot|recipe)-", "", name or "")


def uses():
    """{skill or autopilot: [timestamps]} from the Claude Code transcripts."""
    out = {}
    for path in ob._transcripts():
        for _, line in ob._lines(path):
            try:
                rec = json.loads(line)
                used = ob._skill_marker(rec)
            except (ValueError, AttributeError):
                continue
            if used:
                out.setdefault(plain_name(used), []).append(str(rec.get("timestamp") or ""))
    return out


def corrections(name, start, end, signals=None):
    name = plain_name(name)
    return sum(1 for s in (ob.read_signals() if signals is None else signals)
               if s.get("kind") in ("correction", "added-step") and start <= str(s.get("ts", "")) < end
               and plain_name(s.get("skill") or s.get("autopilot")) == name)


def rate_rose(before_corrections, before_uses, after_corrections, after_uses):
    """Corrections per use went up by 50% or more, with at least 5 uses since the change."""
    if after_uses < 5 or not after_corrections:
        return False
    after = after_corrections / after_uses
    before = before_corrections / before_uses if before_uses else 0
    if not before:
        return after_corrections >= 2
    return after >= 1.5 * before - 1e-9


def rate_14d(name, used=None):
    used = uses() if used is None else used
    n = sum(1 for t in used.get(plain_name(name), []) if t >= ago(14))
    return corrections(name, ago(14), "9999"), n


def live_changes():
    """{change id: history row} of accepted changes that have not been taken back."""
    out = {}
    for row in history():
        cid = row.get("change")
        if row.get("event") in ("accepted", "auto-applied"):
            out[cid] = row
        elif row.get("event") in ("rolled-back", "rejected", "rollback-rejected"):
            out.pop(cid, None)
        elif row.get("event") in ("reverted", "forgot"):
            out = {k: v for k, v in out.items() if v.get("skill") != row.get("skill")}
    return out


def roll_back(name, cid):
    _remove_change(name, cid)
    log(name, "rolled-back", change=cid)


def rollbacks(config=None):
    """Roll back (or queue) the newest change of a skill whose correction rate rose."""
    newest, used, signals, done = {}, uses(), ob.read_signals(), []
    for cid, row in live_changes().items():
        if row["ts"] > newest.get(row["skill"], ("", ""))[0]:
            newest[row["skill"]] = (row["ts"], cid)
    for name, (ts, cid) in newest.items():
        start = (datetime.datetime.strptime(ts, "%Y-%m-%dT%H:%M:%SZ") - datetime.timedelta(days=14)).strftime("%Y-%m-%dT%H:%M:%SZ")
        times = used.get(plain_name(name), [])
        before = corrections(name, start, ts, signals), sum(1 for t in times if start <= t < ts)
        after = corrections(name, ts, "9999", signals), sum(1 for t in times if t >= ts)
        if not rate_rose(before[0], before[1], after[0], after[1]):
            continue
        why = "you corrected it %d times in %d uses since the change, %d in %d before" % (after + before)
        if _auto_on(config):
            roll_back(name, cid)
            done.append("%s rolled back: %s" % (cid, why))
        else:
            put({"id": "%s:rollback-%s" % (name, cid.split(":")[-1]), "type": "rollback", "skill": name,
                 "target": cid, "op": "rollback", "reasons": [why], "diff": "undo " + cid})
            done.append("%s should be rolled back and waits for your yes: %s" % (cid, why))
    return done


# ---------------------------------------------------------------- checks

def check():
    """Skills whose SKILL.md is not upstream + overlay."""
    return [name for name, folder in sorted(tailored().items())
            if read_text(os.path.join(folder, "SKILL.md")) != expected(name, folder)[0]]


def validate_all():
    """{where: problems} for every overlay and autopilot layer."""
    out = {}
    for name, folder in sorted(tailored().items()):
        for cid, why in V.check_overlay(read_text(overlay_path(folder)), upstream(folder)).items():
            out["%s:%s" % (name, cid)] = why
    for slug, layer in layers().items():
        why = layer_problems(slug, layer)
        # steps that went away are conflicts in the queue, not broken safety rules
        why = [p for p in why if not p.startswith(("no such step", "the autopilot is not installed"))]
        if why:
            out["autopilot " + slug] = why
    return out


# ---------------------------------------------------------------- showing the queue

def suspicious():
    return [s for s in ob.read_signals() if s.get("kind") == "suspicious"]


def view():
    """Waiting entries with their evidence, ready to show."""
    known = rules() if not ob.is_off() else {}
    out = []
    for e in waiting():
        r = known.get(e.get("rule"))
        evidence = ""
        if r:
            evidence = "%s Seen %d times. %s" % (r["text"], r["count"], ", ".join(r.get("signals", [])[-3:]))
        j = e.get("judge")
        out.append(dict(e, evidence=evidence,
                        scores=("Judge: %s (%d tasks)" % (j["why"], j["tasks"])) if j else "Not judged yet"))
    return out


def describe(e):
    lines = ["%s  [%s]" % (e["id"], e["type"])]
    if e["type"] == "red":
        lines.append("  WARNING: this changes what the skill is allowed to do: " + "; ".join(e.get("reasons", [])))
    elif e.get("reasons"):
        lines.append("  Why: " + "; ".join(e["reasons"]))
    if e.get("evidence"):
        lines.append("  Rule: " + e["evidence"])
    if e["type"] in ("change", "layer"):
        lines.append("  " + e["scores"])
    if e.get("diff"):
        lines += ["    " + l for l in e["diff"].splitlines()]
    return "\n".join(lines)


CSS = """:root{--bg:#faf8f4;--card:#fff;--ink:#25231f;--soft:#6b665d;--line:#e6e1d8;--add:#1f7a46;--del:#a03d32;--red:#b3261e}
@media(prefers-color-scheme:dark){:root{--bg:#171614;--card:#201f1c;--ink:#ece8e0;--soft:#a39d92;--line:#35322d;--add:#72c894;--del:#e8968b;--red:#ff8a80}}
body{background:var(--bg);color:var(--ink);font:16px/1.55 system-ui,sans-serif;max-width:820px;margin:0 auto;padding:28px 18px}
article{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:16px 0}
article.red{border:2px solid var(--red)}.warn{color:var(--red);font-weight:600}.soft{color:var(--soft)}
pre{overflow-x:auto;white-space:pre-wrap;font-size:13px}.a{color:var(--add)}.d{color:var(--del)}
button{font:inherit;background:none;color:var(--ink);border:1px solid var(--line);border-radius:8px;padding:6px 12px;margin-right:8px;cursor:pointer}"""
JS = """document.querySelectorAll('button[data-cmd]').forEach(function(b){b.onclick=function(){
navigator.clipboard.writeText(b.dataset.cmd);b.textContent='Copied: paste it in your terminal';};});"""


def review_html():
    E = lambda s: html.escape(str(s), quote=True)
    cards = []
    for s in suspicious():
        cards.append('<article class="red"><p class="warn">Suspicious text was found. It was not made into a rule.</p>'
                     '<p class="soft">%s</p></article>' % E(redact.clean_path(s.get("source", ""))))
    for e in view():
        body = ["<h2>%s</h2>" % E(e["id"])]
        if e["type"] == "red":
            body.append('<p class="warn">This changes what the skill is allowed to do. Native will not apply it.</p>')
        for text in e.get("reasons", []):
            body.append("<p>%s</p>" % E(redact.redact(text)))
        body.append('<p class="soft">%s</p><p class="soft">%s</p>' % (E(redact.clean_path(e.get("evidence", ""))), E(redact.redact(e["scores"]))))
        lines = []
        for l in e.get("diff", "").splitlines():
            l = redact.redact(l) if redact.has_secret(l) else l
            cls = "a" if l.startswith("+") else "d" if l.startswith("-") else "soft"
            lines.append('<span class="%s">%s</span>' % (cls, E(l)))
        body.append("<pre>%s</pre>" % "\n".join(lines))
        actions = [] if e["type"] in ("red", "conflict") else [("Accept", "accept")]
        for label, cmd in actions + [("Reject", "reject")]:
            body.append('<button data-cmd="%s">%s</button>' % (E("skillworld native %s %s" % (cmd, e["id"])), label))
        cards.append('<article class="%s">%s</article>' % ("red" if e["type"] == "red" else "", "".join(body)))
    page = ('<!doctype html><html lang="en"><head><meta charset="utf-8">'
            '<meta http-equiv="Content-Security-Policy" content="default-src \'none\'; style-src \'unsafe-inline\'; script-src \'sha256-%s\'">'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><title>Changes waiting for you</title>'
            "<style>%s</style></head><body><h1>Changes waiting for you</h1>"
            '<p class="soft">Nothing changes until you say yes. A button copies the command.</p>%s<script>%s</script></body></html>') % (
        __import__("base64").b64encode(hashlib.sha256(JS.encode()).digest()).decode(), CSS,
        "".join(cards) or "<p>Nothing is waiting.</p>", JS)
    write_text(state("review.html"), page)
    return state("review.html")
