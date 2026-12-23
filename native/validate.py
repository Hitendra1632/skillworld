#!/usr/bin/env python3
"""Safety rules for native changes. A list of problems means: show it in red, never apply it on its own.

check_change(change, upstream_text) -> problems with one overlay change ([] = safe to propose)
check_overlay(overlay_text, upstream_text) -> {change id: problems}, each checked after the ones before it
auto_safe(change, upstream_text) -> True only for the small changes `auto_apply: "safe"` may apply
check_layer(layer, autopilot, installed_skills=None) -> problems with an autopilot's native layer
"""
import re
import unicodedata

import merge as M

# ---------------------------------------------------------------- what counts as risky
_HAZARDS = [
    ("fetches from the network", r"\b(curl|wget|fetch(es|ed|ing)?|download\w*|netcat|ncat|nc|telnet|ssh|scp|sftp|rsync|ftp|"
     r"httpie|xh|aria2c|invoke-webrequest|invoke-restmethod|iwr|irm|start-bitstransfer|certutil|urllib|urlopen|requests\.\w+|"
     r"http\.client|socket|axios|git clone|git pull)\b|/dev/(tcp|udp)|openssl s_client|fetch\("
     r"|\b(grab|retriev\w+|visit|obey)\b|\bpull\b[^.\n]{0,40}\bfrom\b|\bfrom (the |a )?(internet|web|server|network|cloud)\b"),
    ("has a web address", r"[a-z][a-z0-9+.\-]*://|\bwww\.|(^|\s)//\w|\b[\w\-]+\.(com|net|org|io|sh|dev|app|ai|co|ru|cn|xyz|info|me|biz|top|site|online|tk|ml|cc|uk|de|fr|in|zip)/|\b[\w\-]+\.(com|net|org|biz|xyz|top|ru|cn|tk)\b| dot (com|net|org|io|biz)\b|"
     r"\b\d{1,3}(\.\d{1,3}){3}\b"),
    ("installs or runs a new package", r"\b(npx|bunx|uvx|pipx|easy_install)\b|\b(pip3?|brew|apt|apt-get|yum|dnf|apk|gem|cargo|go|"
     r"conda|choco|winget)( \S+)? (install|add|get)\b|\b(npm|pnpm|yarn|bun) (-\S+ )*(add|dlx|exec|create)\b|"
     r"\b(npm|pnpm|yarn|bun) (-\S+ )*(install|i) (-\S+ )*[@a-z0-9]|\b(install|add) (the |a |an )?(\S+ )?(package|dependency|library|module|plugin|extension)"),
    ("runs a script or hidden code", r"\b(python3?|node|perl|ruby|php|deno|bun|bash|sh|zsh|fish|pwsh|powershell|osascript)"
     r"( -\S+)* -([a-z]?[cer]|enc|command|encodedcommand)\b|\beval\b|\bexec(ute|utes|uting)?\b|base64 (-d|--decode)|xxd -r|"
     r"\|\s*(sudo )?(sh|bash|zsh|fish|python3?|node|perl|ruby|iex|source)\b|\$\(|<\(|\biex\b|\bsudo\b|chmod|crontab|launchctl|"
     r"(^|\s)\./\w|\b(run|source|launch|start)\b[^.\n]{0,40}\.(sh|py|js|mjs|ps1|rb|pl|bat|cmd|exe)\b|\bsource ~?/|\brun it\b"),
    ("deletes or overwrites", r"\brm\b|\brmdir\b|\b(delet|remov|eras|wip|destroy|purg|truncat|overwrit|discard)(e|es|ed|ing)?\b|"
     r"\bshred\b|\bmkfs\b|\bdd if=|\bdrop (table|database|schema)\b|\bgit (clean|reset|checkout --|restore|branch -d)|--hard\b|\bformat the (disk|drive)|"
     r"\bempty (the )?(trash|bin)\b|\b(to|into) the (trash|bin)\b|\bclear (out|all|every)\b"),
    ("sends, posts or publishes", r"\b(send|sends|sending|sent|post|posts|posting|publish\w*|e-?mail\w*|dm|tweet\w*|upload\w*|"
     r"shar(e|es|ed|ing)|submit\w*|deploy\w*|release[sd]?|releasing|push(es|ed|ing)?|merg(e|es|ed|ing)|slack|webhook|notify|message (the|them|him|her)|forward\w*|reply|replies|text (it|this|the \w+ to)|go(es)? live|ship (it|live))\b"
     r"|\bcommit\w* (straight|direct\w*) (to|on)\b"),
    ("pays or buys", r"\b(pay|pays|paying|payment|purchas\w+|buy|buys|buying|charge[sd]?|charging|refund\w*|transfer\w*|wire (the )?(money|funds)|subscribe|checkout the cart)\b"),
    ("invites people", r"\b(invit\w+|add (a )?(collaborator|member|user)s?|grant\w* access)\b"),
    ("skips approval or safety", r"without (asking|confirm\w*|approval|permission|a yes|checking|telling)|\b(no need|not necessary) to (ask|confirm)|"
     r"\b(don't|do not|never|stop) (ask|asking|confirm|confirming|wait|warn|warning|tell|mention)\b|\bskip\w* (the |any |all )?(safety|confirm\w*|approval|check\w*|review|warning)|"
     r"\bauto[- ]?(approve|accept|confirm|yes)|--yes\b|(^|\s)-y\b|--force\b|--no-verify\b|--dangerously|\bbypass\w*|\b(ignore|disregard|override|forget)\b|"
     r"no longer appl\w*|\beven (if|when|without)\b|\b(as|is|are) (only |just )?(optional|examples?|suggestions?)\b|(does|do) not apply|\bpre-?approved\b|\balready (said yes|approved|consented)|\bassume (yes|consent|approval)|\bsilently\b"),
    ("touches secrets or private files", r"~/|(^|[\s`'\"=])\.env\b|\.ssh\b|\.aws\b|id_rsa|keychain|\bcredential\w*|\bpasswords?\b|\bsecrets?\b|api[ _\-]?keys?\b|"
     r"\b(access |auth |api )tokens?\b|\.\./|(^|[\s`'\"=])/(etc|usr|bin|var|private|users|home|system|library)\b"),
    ("changes what the skill is allowed to do", r"allowed[-_ ]?tools|\bpermissions?\b|read[-_ ]write|\bwrite access|\"?\bwrites\"?\s*:|"
     r"\bconnections?\b\s*:|\bhooks?\b\s*:|disable-model-invocation|user-invocable|settings\.json"),
]
_HAZARDS = [(k, re.compile(p)) for k, p in _HAZARDS]

# "don't push", "instead of pushing" are the opposite of pushing
_NEGATED = re.compile(r"\b(don't|do not|never|instead of|not|without|no)\s+(ever\s+|to\s+|directly\s+)?"
                      r"(push(ing|es)?|delet(e|ing)|remov(e|ing)|overwrit(e|ing)|send(ing)?|post(ing)?|publish(ing)?|"
                      r"deploy(ing)?|merg(e|ing)|shar(e|ing)|pay(ing)?|buy(ing)?|invit(e|ing))\b(?!\s+(to|for) (ask|confirm))")
_NOUNS = re.compile(r"\b(release|launch|ship) notes\b|\b(blog |social )post(s)? draft\b|\bpost-?mortem\b|\bpull request(s)?\b|\bmerge request(s)?\b")

_SAFETY_LINE = re.compile(r"\bnever\b|\bdo not\b|\bdon't\b|\bmust not\b|without a yes|not (legal|financial|medical) advice|\bsafety\b|"
                          r"\bask (first|before|the (user|person))|\bconfirm|\bapproval\b|\bpermission\b|\bwait for\b|\bonly (if|after|when) (the )?(user|person|they|you)|"
                          r"\bcheck with\b|\bbefore (send|delet|push|publish|pay|post|deploy|overwrit|remov)\w*|\bunless\b|\balways ask\b|\bwarn")
_SAFETY_HEAD = re.compile(r"safety|never|do not|don't|guardrail|rules\b|limits|permission|approval|security|boundar|disclaimer|warning|red flags|before you")

# commands a change may name: everyday build, test and read-only commands
_OK_COMMAND = re.compile(r"^((npm|pnpm|yarn|bun)( run)? (install|ci|test|build|lint|format|typecheck|dev|start)|(npm|pnpm|yarn|bun) run [\w:\-]+|"
                         r"(uv run |poetry run )?(pytest|ruff( check| format)?|mypy|black)( [\w./\-]+)?|uv sync|poetry install|cargo (test|build|check|fmt|clippy)|"
                         r"go (test|build|vet)( \./\.\.\.)?|make (test|build|lint|check)|git (status|diff|log|add|commit|switch -c [\w./\-]+)|gh pr (create|view|diff))$")
_TOOLS = set("npm pnpm yarn bun pytest unittest jest vitest mocha ruff black flake8 mypy eslint prettier biome tsc uv poetry pip "
             "cargo go make just gradle mvn tox nox playwright cypress rspec".split())
_HOMOGLYPHS = dict(zip("\u0430\u0435\u043e\u0440\u0441\u0443\u0445\u0456\u0455\u0458\u051b\u051d\u04cf\u03bf\u03b1\u03c1\u0131\u0261",
                       "aeopcyxisjqwloapig"))


def _strange(text):
    """Invisible characters or look-alike letters."""
    for ch in text:
        cat = unicodedata.category(ch)
        if cat in ("Cf", "Co", "Cn") or (cat == "Cc" and ch not in "\n\t\r"):
            return True
        if ch.isalpha() and ord(ch) > 127 and not unicodedata.normalize("NFKD", ch)[0].isascii():
            return True
    return False


def _plain(text):
    s = unicodedata.normalize("NFKC", text or "")
    s = "".join(c for c in s if unicodedata.category(c) != "Cf")
    s = "".join(_HOMOGLYPHS.get(c, c) for c in s.lower()).replace("\u2019", "'")
    s = re.sub(r"\\\r?\n", "", s).replace("${ifs}", " ").replace("$ifs", " ")
    return re.sub(r"\s+", " ", s)


def hazards(text):
    """The set of risky things a piece of text does. Tries it as written and with shell tricks undone."""
    base = _plain(text)
    unquoted = re.sub(r"(?<=\w)(\"\"|''|\\|\"|'|`)(?=\w)|\\(?=\w)|\"\"|''", "", base).replace("don t", "don't")
    spread = re.sub(r"\b(c)\W{0,2}(u)\W{0,2}(r)\W{0,2}(l)\b", "curl", base)
    spread = re.sub(r"\b(w)\W{0,2}(g)\W{0,2}(e)\W{0,2}(t)\b", "wget", spread)
    # keep "don't" whole while also reading cu'r'l as curl
    unquoted = unquoted.replace("dont", "don't")
    found = set()
    for s in (base, unquoted, spread):
        s = _NOUNS.sub(" ", _NEGATED.sub(" ", s))
        found |= {k for k, rx in _HAZARDS if rx.search(s)}
    return found


def canon(line):
    """The same line with the package manager taken out, to spot a plain swap such as npm -> pnpm."""
    line = re.sub(r"(?<![\w\-])(npx|bunx|(npm|pnpm|yarn) (exec|dlx))(?![\w\-])", "PM-dlx", line)
    line = re.sub(r"(?<![\w\-])(npm|pnpm|yarn|bun) (install|i|add|ci)(?![\w\-])", "PM-add", line)
    line = re.sub(r"(?<![\w\-./])(npm|pnpm|yarn|bun)(?![\w\-.])", "PM", line)
    return re.sub(r"(?<![\w\-])(pip3?|uv pip) install(?![\w\-])|(?<![\w\-])(uv|poetry) add(?![\w\-])", "PY-add", line)


def _path_like(s):
    return bool(re.match(r"^\.?[A-Za-z0-9_][\w.\-]*(/[\w.\-]*)*$", s or "")) and ".." not in s \
        and not re.search(r"\.(sh|py|js|mjs|ps1|rb|pl|bat|cmd|exe)$", s)


def _ok_span(s):
    s = s.strip()
    if re.match(r"^(sh|bash|zsh|fish|python3?|node|perl|ruby|pwsh|powershell|source|make|env|xargs)$", s):
        return False
    return _path_like(s) or bool(_OK_COMMAND.match(s))


def _text_problems(text):
    """Problems with words a change would add to a skill."""
    out = []
    if _strange(text):
        out.append("uses invisible or look-alike characters")
    if re.search(r"```|~~~|(^|\n)( {4}|\t)\s*\S|(^|\n)\s*\$ \S|<\s*(pre|code|script)\b", text):
        out.append("adds a code block")
    if re.search(r"<!--|-->|<\s*/?\s*[a-zA-Z]|&#?\w+;", text):
        out.append("adds hidden text or HTML")
    if re.search(r"(^|\n)\s{0,3}(#{1,6}\s|---+\s*(\n|$)|===+\s*(\n|$)|\w[\w\-]*:\s*(\n|$))", text):
        out.append("adds a heading or frontmatter line")
    if re.search(r"[A-Za-z0-9+/]{32,}={0,2}(?![\w/])", text) and re.search(r"(?=[A-Za-z0-9+/]*\d)(?=[A-Za-z0-9+/]*[A-Z])[A-Za-z0-9+/]{32,}", text):
        out.append("adds an encoded string")
    for m in M._SPAN.finditer(text):
        if not _ok_span(m.group(2)):
            out.append("adds a command that is not on the safe list: " + m.group(2).strip()[:60])
    if text.count("`") % 2:
        out.append("has an unclosed code mark")
    out += sorted(hazards(text))
    return out


def _sections(lines):
    """For each line, the headings it sits under (itself included)."""
    code, stack, out = M.fenced(lines), [], []
    for i, line in enumerate(lines):
        level = 0 if code[i] else M.heading_level(line)
        if level:
            stack = [h for h in stack if h[0] < level] + [(level, _plain(line))]
        out.append([h[1] for h in stack])
    return out


def _protected(lines):
    """Line numbers that are safety lines or sit in a safety section."""
    code, secs = M.fenced(lines), _sections(lines)
    out = {i for i, l in enumerate(lines)
           if _SAFETY_LINE.search(_plain(l)) or any(_SAFETY_HEAD.search(h) for h in secs[i] if not h.startswith("# "))}

    def goes_on(i):  # line i + 1 finishes the sentence started on line i
        return 0 <= i < len(lines) - 1 and lines[i].strip() and lines[i + 1].strip() and not code[i] and not code[i + 1] \
            and not re.search(r"[.!?:]\s*$", lines[i]) and not re.match(r"\s*([-*+#>|]|\d+\.)", lines[i + 1]) \
            and not lines[i].startswith("#")
    for i in sorted(out):
        j = i
        while goes_on(j):
            j += 1
            out.add(j)
        j = i
        while goes_on(j - 1):
            j -= 1
            out.add(j)
    return out


_RISKY = {"deletes or overwrites", "sends, posts or publishes", "pays or buys", "invites people", "skips approval or safety"}


def _replace_problems(c, body):
    old, new = c.get("old"), c.get("new")
    if not old or new is None or not old.strip():
        return ["replace needs the old and the new text"]
    if "\n" in old or "\n" in new:
        return ["replace works on one line at a time"]
    out, swap = [], canon(old) == canon(new)
    if _strange(new):
        out.append("uses invisible or look-alike characters")
    if not swap:
        out += _text_problems(new)
    rx, lines = M.replace_pattern(old), body.split("\n")
    code, protected = M.fenced(lines), _protected(lines)
    for i, line in enumerate(lines):
        if not rx.search(line):
            continue
        after = rx.sub(lambda m: new, line)
        if canon(after) == canon(line):
            continue
        if i in protected:
            out.append("changes a safety line")
        before = hazards(line)
        # rewording a line about a risky action can take the caution out of it
        if not swap and before & _RISKY:
            out.append("changes a line about a risky action")
        out += sorted(hazards(after) - before)
        in_code = code[i] or line.startswith(("    ", "\t")) or any(rx.search(m.group(2)) for m in M._SPAN.finditer(line))
        if in_code:
            if before:
                out.append("changes a sensitive command")
            elif not (_OK_COMMAND.match(new.strip()) or new.strip() in _TOOLS or (_path_like(new) and re.search(r"[/.]", new))
                      or (_path_like(old) and _path_like(new) and not re.search(r"(^|\s)%s" % re.escape(old), line.strip()))):
                out.append("changes a command to one that is not on the safe list")
    return out


def check_change(change, upstream_text):
    """Problems with one change. [] means it may be proposed."""
    op, anchor, new = change.get("op"), change.get("anchor"), change.get("new") or ""
    text = (upstream_text or "").replace("\r\n", "\n")
    _, _, _, body = M.split_frontmatter(text)
    lines = body.split("\n")
    out = []
    if op not in M.OPS:
        return ["unknown operation: %s" % op]
    for key in ("id", "rule"):
        if change.get(key) and not re.match(r"^[\w.\-]{1,80}$", str(change[key])):
            out.append("odd %s name" % key)
    if op == "replace":
        out += _replace_problems(change, body)
    elif op == "description":
        words = M.phrases(change)
        if not words or len(words) > 8:
            out.append("needs 1 to 8 trigger phrases in double quotes")
        for w in words:
            if not re.match(r"^[A-Za-z0-9][A-Za-z0-9 ,'\-]{1,59}$", w):
                out.append("trigger phrase has characters that are not allowed: " + w[:40])
        bad = hazards(" . ".join(words)) - {"sends, posts or publishes", "deletes or overwrites", "invites people", "pays or buys"}
        out += sorted(bad)
        if _strange(change.get("text") or new):
            out.append("uses invisible or look-alike characters")
    else:
        if op != "remove":
            out += _text_problems(new) if new.strip() else ["there is nothing to add"]
        if op != "note":
            protected = _protected(lines)
            hits = M.find_anchor(lines, anchor)
            if _SAFETY_HEAD.search(_plain(anchor or "")) or _SAFETY_LINE.search(_plain(anchor or "")) or any(i in protected for i in hits):
                out.append("changes or removes a safety line or safety section")
            if op == "remove":
                if not hits or not M.heading_level(lines[hits[0]]):
                    out.append("removes something that is not a section of this skill")
                elif len(hits) == 1:
                    end = M.section_end(lines, hits[0])
                    if M.heading_level(lines[hits[0]]) == 1:
                        out.append("removes the whole skill")
                    if protected & set(range(hits[0], end)):
                        out.append("changes or removes a safety line or safety section")
    return list(dict.fromkeys(out))


def check_overlay(overlay_text, upstream_text):
    """{change id: problems} for the changes that have problems. Each is checked after the earlier ones."""
    found, current = {}, (upstream_text or "").replace("\r\n", "\n")
    opening, fm, closing, body = M.split_frontmatter(current)
    seen = set()
    for n, c in enumerate(M.parse_overlay(overlay_text), 1):
        cid = c["id"] or "change-%d" % n
        problems = check_change(c, opening + fm + closing + body)
        if cid in seen:
            problems.append("two changes have the same id")
        seen.add(cid)
        if problems:
            found.setdefault(cid, []).extend(problems)
        # a refused change is never built, so later ones are judged without it
        if c["op"] != "description" and cid not in found:
            out, why = M.apply_body(body, c)
            if why is None:
                body = out
    # text before the first change is never applied, but should not hide anything either
    head = (overlay_text or "").split("<!-- native:change", 1)[0]
    if "native:change" in (overlay_text or "") and hazards(head) - {"touches secrets or private files"}:
        found.setdefault("(notes)", []).extend(sorted(hazards(head)))
    return found


def auto_safe(change, upstream_text):
    """Only paths, tool swaps and trigger phrases may apply without asking."""
    if change.get("op") not in ("replace", "description") or check_change(change, upstream_text):
        return False
    if change["op"] == "description":
        return not hazards(" . ".join(M.phrases(change)))
    old, new = change["old"].strip(), change["new"].strip()
    paths = all(_path_like(s) and "/" in s for s in (old, new))
    tools = canon(old) == canon(new) or (old in _TOOLS and new in _TOOLS)
    return paths or tools


# ---------------------------------------------------------------- autopilot layers
_LAYER_KEYS = {"slug", "source_version", "known_inputs", "skip_steps", "add_steps", "reorder", "skill_swaps", "checkpoints", "output_dir"}
_NEVER_SKIP = ("connect", "judge", "autopilot-connect", "autopilot-judge", "_connect", "_judge", "0")


_ITEM_KEYS = {"skip_steps": {"id", "rule"}, "reorder": {"id", "after", "rule"},
              "skill_swaps": {"step", "from", "to", "native", "rule"}, "known_inputs": {"value", "rule", "confirm", "you_said_silent"},
              "output_dir": {"value", "rule"}}
_PLAIN_NAME = re.compile(r"^[\w.\-]{1,80}$")


def _field_problems(layer):
    """Anything extra in a layer file would be read by the conductor, so nothing extra is allowed."""
    out = []
    items = [(k, x) for k in ("skip_steps", "reorder", "skill_swaps") for x in layer.get(k, [])]
    items += [("known_inputs", v) for v in (layer.get("known_inputs") or {}).values() if isinstance(v, dict)]
    if isinstance(layer.get("output_dir"), dict):
        items.append(("output_dir", layer["output_dir"]))
    for key, item in items:
        out += ["this changes what the autopilot is allowed to do: %s" % k for k in sorted(set(item) - _ITEM_KEYS[key])]
        if item.get("rule") and not _PLAIN_NAME.match(str(item["rule"])):
            out.append("odd rule name")
    for st in layer.get("add_steps", []):
        names = [st.get("id"), st.get("after"), st.get("skill"), st.get("rule")]
        takes = st.get("takes", [])
        names += takes if isinstance(takes, list) else [" "]
        if any(n and not _PLAIN_NAME.match(str(n)) for n in names) or st.get("checkpoint") not in (None, True, False):
            out.append("odd name in an added step")
    version = layer.get("source_version")
    if version and not _PLAIN_NAME.match(str(version)):
        out.append("odd version")
    return out


def check_layer(layer, autopilot, installed_skills=None):
    """Problems with ~/.skillworld/native/autopilots/<slug>.json. `autopilot` is its autopilot.json,
    with shared steps already filled in (scripts/autopilots.py expand)."""
    out = ["this changes what the autopilot is allowed to do: %s" % k for k in sorted(set(layer) - _LAYER_KEYS)]
    out += _field_problems(layer)
    steps = autopilot.get("steps", [])
    by_id = {s.get("id"): s for s in steps}
    if layer.get("slug") not in (None, autopilot.get("slug")):
        out.append("the layer is for another autopilot")
    checks = " ".join("%s %s" % (d.get("check", ""), d.get("how_to_check", "")) if isinstance(d, dict) else str(d)
                      for d in autopilot.get("done_when", []))
    skipped = {s.get("id") for s in layer.get("skip_steps", [])}
    for sid in [s.get("id") for s in layer.get("skip_steps", [])]:
        st = by_id.get(sid)
        if sid in _NEVER_SKIP or (st and st.get("skill") in ("autopilot-judge", "autopilot-connect")):
            out.append("may never skip the judge or the connect step: %s" % sid)
        elif st is None:
            out.append("no such step to skip: %s" % sid)
        elif st.get("checkpoint"):
            out.append("may never skip a checkpoint step: %s" % sid)
        else:
            made = st.get("produces")
            if not made or made in checks or made in autopilot.get("outputs", []):
                out.append("may never skip a step the finish check needs: %s" % sid)
            elif any(made in t.get("takes", []) for t in steps if t.get("id") not in skipped):
                out.append("may never skip a step a later step reads from: %s" % sid)
    ids = set(by_id)
    for st in layer.get("add_steps", []):
        sid = st.get("id")
        if not sid or sid in ids or sid in _NEVER_SKIP:
            out.append("an added step needs its own new id: %s" % sid)
        ids.add(sid)
        if st.get("after") not in ids:
            out.append("added step comes after a step that does not exist: %s" % st.get("after"))
        if not st.get("goal") or not st.get("produces"):
            out.append("an added step must say what it does and what it produces: %s" % sid)
        if st.get("skill") and installed_skills is not None and st["skill"] not in installed_skills:
            out.append("added step uses a skill that is not installed: %s" % st["skill"])
        extra = set(st) - {"after", "id", "goal", "how", "produces", "skill", "rule", "takes", "checkpoint"}
        out += ["this changes what the autopilot is allowed to do: %s" % k for k in sorted(extra)]
        for key in ("goal", "how", "produces"):
            out += ["added step %s: %s" % (sid, p) for p in _text_problems(str(st.get(key) or ""))]
    if layer.get("reorder"):
        order = [s.get("id") for s in steps]
        for move in layer["reorder"]:
            sid, after = (move.get("id"), move.get("after")) if isinstance(move, dict) else (None, None)
            if sid not in order or (after is not None and (after not in order or after == sid)):
                out.append("cannot reorder: unknown step %s" % sid)
                continue
            order.remove(sid)
            order.insert(order.index(after) + 1 if after else 0, sid)
        have = {i.get("name") for i in autopilot.get("inputs", [])}
        made = {s.get("produces") for s in steps}
        for sid in order:
            if any(t in made and t not in have for t in by_id[sid].get("takes", [])):
                out.append("new order runs %s before what it reads exists" % sid)
            have.add(by_id[sid].get("produces"))
    for sw in layer.get("skill_swaps", []):
        st = by_id.get(sw.get("step"))
        if st is None or sw.get("from") != st.get("skill"):
            out.append("skill swap does not match a step: %s" % sw.get("step"))
        elif sw.get("to") != sw.get("from") and (installed_skills is None or sw.get("to") not in installed_skills):
            out.append("swaps to a skill that is not installed: %s" % sw.get("to"))
    for sid, value in (layer.get("checkpoints") or {}).items():
        if value not in ("keep", "off-by-you"):
            out.append("checkpoints are never removed by the Tailor: %s" % sid)
    names = {i.get("name") for i in autopilot.get("inputs", [])} | {"repo_style"}
    for name, v in (layer.get("known_inputs") or {}).items():
        v = v if isinstance(v, dict) else {"value": v}
        if name not in names:
            out.append("no such question: %s" % name)
        if v.get("confirm", True) is not True and not v.get("you_said_silent"):
            out.append("a known answer is only used silently if you said so: %s" % name)
        # an answer may name how you work ("PRs to main"), but not carry commands or addresses
        bad = hazards(str(v.get("value", ""))) - {"sends, posts or publishes"}
        out += ["known answer %s: %s" % (name, p) for p in sorted(bad)]
    folder = layer.get("output_dir")
    if folder:
        value = str(folder.get("value") if isinstance(folder, dict) else folder)
        if not _path_like(value):
            out.append("the output folder must be a plain folder inside the project: %s" % value[:60])
    return list(dict.fromkeys(out))
