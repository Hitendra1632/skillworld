#!/usr/bin/env python3
"""Build a native SKILL.md from the catalogue copy plus one person's overlay.

Both functions are pure: text in, text out. Nothing is guessed: a change whose
text or place is no longer there is returned as a conflict and the rest still applies.
"""
import re

SIZE_CAP = 0.40
OPS = ("replace", "add-before", "add-after", "remove", "description", "note")

_HEAD = re.compile(r"^[ \t]*<!--\s*native:change\s+(.*?)\s*-->[ \t]*$", re.M)
_ATTR = re.compile(r'([\w\-]+)=("(?:\\.|[^"\\])*"|\S+)')
_SPAN = re.compile(r"(?<!`)(`+)(?!`)(.+?)(?<!`)\1(?!`)", re.S)
_LABEL = re.compile(r"\A\s*\*\*.*?\*\*[ \t]*:?[ \t]*", re.S)
_FM = re.compile(r"\A(\ufeff?---[ \t]*\n)(.*?\n)(---[ \t]*(?:\n|\Z))", re.S)
_QUOTED = re.compile(r'"([^"\n]*)"|\u201c([^\u201d\n]*)\u201d')


def _unquote(v):
    return re.sub(r"\\(.)", r"\1", v[1:-1]) if len(v) > 1 and v[0] == '"' and v[-1] == '"' else v


def parse_overlay(text):
    """List of {id, op, anchor, rule, old, new, text}."""
    text = (text or "").replace("\r\n", "\n")
    heads = list(_HEAD.finditer(text))
    out = []
    for i, m in enumerate(heads):
        attrs = {k: _unquote(v) for k, v in _ATTR.findall(m.group(1))}
        body = text[m.end(): heads[i + 1].start() if i + 1 < len(heads) else len(text)].strip("\n")
        op = attrs.get("op", "")
        rest = _LABEL.sub("", body, count=1).strip("\n")
        old, new = None, rest
        if op == "replace":
            spans = [s.group(2) for s in _SPAN.finditer(rest)]
            spans = [s[1:-1] if len(s) > 2 and s[0] == " " and s[-1] == " " else s for s in spans]
            old, new = (spans[0], spans[1]) if len(spans) >= 2 else (None, None)
        elif op == "remove":
            new = ""
        out.append({"id": attrs.get("id", ""), "op": op, "anchor": attrs.get("anchor"),
                    "rule": attrs.get("rule"), "old": old, "new": new, "text": body})
    return out


def phrases(change):
    """The trigger phrases of a description change: only what is inside double quotes."""
    return [(a or b).strip() for a, b in _QUOTED.findall(change.get("new") or "") if (a or b).strip()]


def split_frontmatter(text):
    m = _FM.match(text)
    return (m.group(1), m.group(2), m.group(3), text[m.end():]) if m else ("", "", "", text)


def fenced(lines):
    """For each line, True if it is inside (or opens or closes) a code block."""
    out, fence = [], None
    for line in lines:
        m = re.match(r"^\s{0,3}(`{3,}|~{3,})(.*)$", line)
        if fence:
            out.append(True)
            if m and m.group(1)[0] == fence[0] and len(m.group(1)) >= len(fence) and not m.group(2).strip():
                fence = None
        elif m:
            fence = m.group(1)
            out.append(True)
        else:
            out.append(False)
    return out


def heading_level(line):
    m = re.match(r"^(#{1,6})[ \t]+\S", line)
    return len(m.group(1)) if m else 0


def find_anchor(lines, anchor):
    """Line numbers outside code blocks that are exactly the anchor."""
    code = fenced(lines)
    want = (anchor or "").strip()
    return [i for i, l in enumerate(lines) if want and not code[i] and l.strip() == want]


def section_end(lines, start):
    level, code = heading_level(lines[start]), fenced(lines)
    for j in range(start + 1, len(lines)):
        if not code[j] and 0 < heading_level(lines[j]) <= level:
            return j
    return len(lines)


def replace_pattern(old):
    """Literal text, but never the middle of a word (npm must not match inside pnpm)."""
    pre = r"(?<![A-Za-z0-9_])" if re.match(r"\w", old) else ""
    post = r"(?![A-Za-z0-9_])" if re.search(r"\w\Z", old) else ""
    return re.compile(pre + re.escape(old) + post)


def apply_body(body, c):
    """One change to the text under the frontmatter. Returns (new body, None) or (None, why not)."""
    op, new, anchor = c.get("op"), c.get("new"), c.get("anchor")
    if op == "replace":
        old = c.get("old")
        if not old or new is None:
            return None, "replace needs the old and the new text in backticks"
        out, n = replace_pattern(old).subn(lambda m: new, body)
        return (out, None) if n else (None, "the text to replace is not in the skill any more: " + old[:60])
    if op not in OPS or op == "description":
        return None, "unknown operation: " + str(op)
    if op != "remove" and not (new or "").strip():
        return None, "there is nothing to add"
    lines = body.split("\n")
    if op == "note":
        code = fenced(lines)
        at = next((i + 1 for i, l in enumerate(lines) if not code[i] and heading_level(l) == 1), 0)
        block = new.strip().split("\n")
        block = ["", "> **For this person:** " + block[0]] + [("> " + l).rstrip() for l in block[1:]] + [""]
        lines[at:at] = block
        return "\n".join(lines), None
    hits = find_anchor(lines, anchor)
    if len(hits) != 1:
        return None, ("the anchor is not in the skill any more: " if not hits else "the anchor appears more than once: ") + str(anchor)
    i = hits[0]
    if op == "remove":
        if not heading_level(lines[i]):
            return None, "remove needs a section heading: " + str(anchor)
        del lines[i:section_end(lines, i)]
    else:
        at = i if op == "add-before" else i + 1
        lines[at:at] = ["", new.strip("\n"), ""]
    return "\n".join(lines), None


def add_phrases(fm, words):
    """Append trigger phrases to the description without touching what is there. None if not possible."""
    lines = fm.split("\n")
    at = next((i for i, l in enumerate(lines) if re.match(r"description:", l)), None)
    if at is None or not words:
        return None
    end = at + 1
    while end < len(lines) and (lines[end][:1] in (" ", "\t") or not lines[end].strip()):
        end += 1
    while end > at + 1 and not lines[end - 1].strip():
        end -= 1
    first = lines[at].split(":", 1)[1].strip()
    extra = "Also use when the person says " + ", ".join('"%s"' % w for w in words) + "."
    last = lines[end - 1].rstrip()
    if first[:1] == '"':
        if not last.endswith('"'):
            return None
        lines[end - 1] = last[:-1] + " " + extra.replace("\\", "\\\\").replace('"', '\\"') + '"'
    elif first[:1] == "'":
        if not last.endswith("'"):
            return None
        lines[end - 1] = last[:-1] + " " + extra.replace("'", "''") + "'"
    elif first[:1] in (">", "|"):
        if end == at + 1:
            return None
        indent = re.match(r"[ \t]*", lines[at + 1]).group(0)
        lines.insert(end, indent + extra)
    else:
        if re.search(r": |\s#", extra) or re.search(r"\s#", last[len("description:"):] if end == at + 1 else last):
            return None
        lines[end - 1] = last + " " + extra
    return "\n".join(lines)


def _mark_native(fm, count):
    pairs = ["native: true", "native_changes: %d" % count]
    lines = fm.rstrip("\n").split("\n")
    at = next((i for i, l in enumerate(lines) if re.match(r"metadata:", l)), None)
    if at is None:
        lines += ["metadata:"] + ["  " + p for p in pairs]
    else:
        rest = lines[at].split(":", 1)[1].strip()
        nxt = lines[at + 1] if at + 1 < len(lines) else ""
        flow = at if rest.startswith("{") else (at + 1 if not rest and nxt.strip().startswith("{") else None)
        if flow is not None:
            head, tail = lines[flow].split("{", 1)
            sep = "" if tail.strip().startswith("}") else ", "
            lines[flow] = head + "{" + ", ".join('"%s": %s' % tuple(p.split(": ")) for p in pairs) + sep + tail
        else:
            indent = re.match(r"[ \t]*", nxt).group(0) or "  "
            lines[at + 1:at + 1] = [indent + p for p in pairs]
    return "\n".join(lines) + "\n"


def merge(upstream_text, overlay_text, slug, source_hash):
    """(skill text, conflicts). Each conflict is {id, op, reason}. No applied change -> upstream, unchanged."""
    crlf = "\r\n" in upstream_text
    text = upstream_text.replace("\r\n", "\n") if crlf else upstream_text
    opening, fm, closing, body = split_frontmatter(text)
    conflicts, count, added, inserted = [], 0, 0, []
    for c in parse_overlay(overlay_text):
        why = None
        if c["op"] == "description":
            out = add_phrases(fm, phrases(c))
            if out is None:
                why = "no trigger phrases in double quotes, or the description cannot be extended safely"
            else:
                added += len(out) - len(fm)
                fm = out
        else:
            out, why = apply_body(body, c)
            if why is None:
                if c["op"] in ("add-before", "add-after"):
                    inserted.append((c, c["new"].strip("\n")))
                added += max(0, len(out) - len(body))
                body = out
        if why:
            conflicts.append({"id": c["id"], "op": c["op"], "reason": why})
        else:
            count += 1
    for c, words in inserted:  # a later change must not quietly take an earlier one with it
        if words not in body:
            count -= 1
            conflicts.append({"id": c["id"], "op": c["op"], "reason": "a later change removed or rewrote this addition"})
    if added > SIZE_CAP * len(upstream_text):
        conflicts.append({"id": "*", "op": "size", "reason":
                          "the changes add more than 40%% of the skill: save as my own skill (%s-mine)" % slug})
        return upstream_text, conflicts
    if not count:
        return upstream_text, conflicts
    safe = lambda s: re.sub(r"[^\w.\-]", "", s or "")
    header = ('<!-- Native skill: built from skillworld %s (%s) + your changes. Edit .native/overlay.md, not this '
              'file. Run "skillworld native revert %s" to undo. -->\n' % (safe(slug), safe(source_hash)[:12], safe(slug)))
    if opening:
        # the frontmatter has to stay first or the skill will not load
        result = opening + _mark_native(fm, count) + closing.rstrip("\n") + "\n" + header + body
    else:
        result = header + body
    return (result.replace("\n", "\r\n") if crlf else result), conflicts
