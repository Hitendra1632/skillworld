#!/usr/bin/env python3
"""Hide secrets and personal details before anything is written down.

redact(text) -> the same text with keys, tokens, emails, phone numbers and the like
replaced by [redacted]. scan(path) -> places where something like that is still there.
It is better to hide too much than too little.

Command line: python3 redact.py --scan [file or folder]   (exit 1 if anything is found)
"""
import json, math, os, re, sys, unicodedata

MARK = "[redacted]"

_PATTERNS = [
    ("private key", r"-----BEGIN[A-Z0-9 ]*-----.*?(?:-----END[A-Z0-9 ]*-----|\Z)"),
    ("private key", r"-----END[A-Z0-9 ]*-----"),
    ("URL with a password", r"\b[a-z][a-z0-9+.\-]*://[^\s/:@]+:[^\s/@]+@\S+"),
    ("URL with a query", r"\b[a-z][a-z0-9+.\-]*://[^\s?#\"'<>]*[?#][^\s\"'<>]+"),
    ("URL with a query", r"\b(?:[\w\-]+\.)+[a-z]{2,}(?:/[^\s?\"'<>]*)?\?[^\s\"'<>]*=[^\s\"'<>]*"),
    ("API key", r"(?<![A-Za-z0-9])(?:sk|rk|pk)[-_][A-Za-z0-9_\-]{6,}"),
    ("GitHub token", r"(?<![A-Za-z0-9])(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{6,}"),
    ("Slack token", r"(?<![A-Za-z0-9])xox[a-z]?-[A-Za-z0-9\-]{6,}"),
    ("AWS key", r"(?<![A-Za-z0-9])(?:AKIA|ASIA)[A-Z0-9]{8,}"),
    ("Google key", r"(?<![A-Za-z0-9])AIza[A-Za-z0-9_\-]{10,}"),
    ("JWT", r"eyJ[A-Za-z0-9_\-]{5,}\.[A-Za-z0-9_\-]{5,}(?:\.[A-Za-z0-9_\-]*)?"),
    ("bearer token", r"(?i)\b(?:bearer|basic)\s+(?=[A-Za-z0-9_\-.=+/]*\d)[A-Za-z0-9_\-.=+/]{8,}"),
    ("email", r"[\w.+\-]+(?:@|\s*\[at\]\s*)[\w\-]+(?:\.[\w\-]+)+"),
]
_PATTERNS = [(k, re.compile(p, re.S)) for k, p in _PATTERNS]

# NAME=value or "password: value"; only the value is hidden.
_ASSIGN = [
    re.compile(r"(?P<keep>\b[A-Z][A-Z0-9_]{2,}\s*=\s*)(?P<val>\"[^\"\n]*\"|'[^'\n]*'|[^\s\"']+)"),
    re.compile(r"(?i)(?P<keep>[\w\-]*(?:password|passwd|pwd|secret|token|api[_\- ]?key|access[_\- ]?key|credential)s?[\"']?"
               r"(?:\s*[:=]\s*|\s+is\s+))(?P<val>\"[^\"\n]*\"|'[^'\n]*'|[^\s\"',;]+)"),
]
_PHONE = re.compile(r"(?<![\w.:/\-])\+?\(?\d[\d ().\-]{5,}\d(?![\w:])")
_DATEISH = re.compile(r"^\(?(?:\d{4}[-./]\d{1,2}[-./]\d{1,2}(?: \d{1,2})?|\d{1,3}(?:\.\d{1,3}){3}|\d{4} ?- ?\d{4})$")
_TOKEN = re.compile(r"[A-Za-z0-9+/=_\-.]{20,}")


def _entropy(s):
    return -sum(s.count(c) / len(s) * math.log(s.count(c) / len(s), 2) for c in set(s))


def _random_looking(tok):
    if re.search(r"[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-[0-9a-fA-F]{12}", tok):
        return True
    for part in re.split(r"[-_./=]", tok):
        if len(part) >= 16 and re.search(r"\d", part) and re.search(r"[A-Za-z]", part):
            return True
        if len(part) >= 20 and _entropy(part) >= 3.9:
            return True
    bare = re.sub(r"[-_./=]", "", tok)
    mixed = all(re.search(p, bare) for p in (r"[a-z]", r"[A-Z]", r"\d"))
    return len(bare) >= 20 and mixed and len(re.findall(r"\d", bare)) >= 3 and _entropy(bare) >= 4.0


def _phone(m):
    s = m.group(0)
    n = len(re.sub(r"\D", "", s))
    if n < 7 or n > 15 or _DATEISH.match(s.strip()):
        return s
    if n < 9 and not re.match(r"^\d{3}[-. ]\d{4}$", s) and not s.startswith("+"):
        return s
    return MARK


def _clean(text):
    # invisible characters can split a key in two
    return "".join(c for c in unicodedata.normalize("NFKC", text) if unicodedata.category(c) != "Cf")


def _findings(text):
    """Redact and say which kinds were hidden."""
    kinds = []

    def sub(kind, rx, repl, s):
        def f(m):
            out = repl(m)
            if out != m.group(0):
                kinds.append(kind)
            return out
        return rx.sub(f, s)

    s = _clean(text)
    for kind, rx in _PATTERNS:
        s = sub(kind, rx, lambda m: MARK, s)
    def hide(m, named):
        val = m.group("val").strip("\"'")
        # "token: 25" or "the token is expired" are ordinary words, not a secret
        ordinary = named and (len(val) < 4 or re.match(r"^\d{1,5}$", val) or re.match(r"^[A-Za-z]{1,7}$", val))
        return m.group(0) if ordinary or val.startswith(MARK[:-1]) else m.group("keep") + MARK

    s = sub("secret value", _ASSIGN[0], lambda m: hide(m, False), s)
    s = sub("secret value", _ASSIGN[1], lambda m: hide(m, True), s)
    s = sub("long random string", _TOKEN, lambda m: MARK if _random_looking(m.group(0)) else m.group(0), s)
    s = sub("phone number", _PHONE, _phone, s)
    return s, kinds


def redact(text):
    return _findings(text or "")[0]


_UUIDISH = re.compile(r"^(-.*|[0-9a-fA-F]{8}-[0-9a-fA-F\-]{27}(\.jsonl)?(:\d+)?)$")


def clean_path(path):
    """A file pointer with secrets taken out. Session ids and Claude project folders stay readable."""
    out = []
    for part in re.sub(r"[\x00-\x1f\x7f-\x9f\u2028\u2029]", " ", str(path)).split("/"):
        for _, rx in _PATTERNS:
            part = rx.sub(MARK, part)
        out.append(part if _UUIDISH.match(part) else redact(part))
    return "/".join(out)


def has_secret(text):
    return bool(_findings(text or "")[1])


# Fields that hold file pointers and dates: only clear key shapes and emails count there.
_POINTER_KEYS = ("source", "session", "ts", "source_hash", "installed", "date")


def _scan_value(value, key=""):
    if isinstance(value, dict):
        return [k for name, v in value.items() for k in _scan_value(name) + _scan_value(v, name)]
    if isinstance(value, list):
        return [k for v in value for k in _scan_value(v, key)]
    if not isinstance(value, str):
        return []
    if key in _POINTER_KEYS:
        return [kind for kind, rx in _PATTERNS if rx.search(value)]
    return _findings(value)[1]


# "~/a/b.jsonl:12": where something was seen. Checked part by part, as it was written.
_POINTER = re.compile(r"(?<![^\s(])~?/[^,;()]+?:\d+(?=[,;)\s]|$)")


def _no_pointers(line):
    return _POINTER.sub(lambda m: " " if clean_path(m.group(0)) == m.group(0) else m.group(0), line)


def scan(path):
    """List of {file, line, kind}. Never includes the secret itself. A folder is searched whole."""
    path = os.path.expanduser(path)
    if os.path.isdir(path):
        return [hit for root, dirs, files in sorted(os.walk(path)) for f in sorted(files)
                for hit in scan(os.path.join(root, f))]
    if not os.path.isfile(path):
        return []
    with open(path, encoding="utf-8", errors="replace") as fh:
        text = fh.read()
    hits, rest = [], []
    for n, line in enumerate(text.split("\n"), 1):
        if path.endswith(".jsonl") and line.strip():
            try:
                hits += [{"file": path, "line": n, "kind": k} for k in _scan_value(json.loads(line))]
                continue
            except ValueError:
                pass
        rest.append((n, line))
    if not path.endswith(".jsonl"):
        for m in _PATTERNS[0][1].finditer(text):  # keys spread over several lines
            hits.append({"file": path, "line": text.count("\n", 0, m.start()) + 1, "kind": "private key"})
    for n, line in rest:
        hits += [{"file": path, "line": n, "kind": k} for k in _findings(_no_pointers(line))[1] if k != "private key"]
    return hits


def main(argv):
    if not argv or argv[0] != "--scan":
        print(redact(sys.stdin.read()), end="")
        return 0
    hits = scan(argv[1] if len(argv) > 1 else os.path.expanduser("~/.skillworld/native"))
    for h in hits:
        print("%s:%d: %s" % (h["file"], h["line"], h["kind"]))
    print("%d found" % len(hits))
    return 1 if hits else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
