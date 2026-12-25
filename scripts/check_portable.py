#!/usr/bin/env python3
"""Check the files build_portable.py made against the strictest limit of any platform (BUILD-PLAN-6 4.3). Exit 1 on any problem."""
import io, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "dist", "portable")
BAD_EXT = {".ts", ".tsx", ".jsx", ".rb", ".php", ".sql", ".pyc", ".doc", ".xls", ".ppt", ".raw", ".r", ".cs", ".kt", ".kts", ".scala", ".swift",
           ".zip", ".skill", ".gz", ".tar", ".7z", ".mp3", ".wav", ".mp4", ".mov", ".cr2", ".nef", ".dng"}
BAD_NAMES = {"makefile", "__pycache__", ".ds_store"}
MAX_PASTE = 30000   # characters; past this, make a shorter version and say so on the page


def zip_problems(data, slug):
    out = []
    z = zipfile.ZipFile(io.BytesIO(data))
    names = [i.filename for i in z.infolist() if not i.is_dir()]
    if len(names) >= 100: out.append(f"{len(names)} files; must be under 100")
    if sum(i.file_size for i in z.infolist()) >= 100 * 1024 * 1024: out.append("over 100 MB unpacked")
    if any(not n.startswith(slug + "/") for n in names): out.append("files outside the root folder")
    mains = [n for n in names if n.rsplit("/", 1)[-1].lower() == "skill.md"]
    if mains != [f"{slug}/SKILL.md"]: return out + [f"need exactly one SKILL.md at {slug}/SKILL.md, found {mains}"]
    for n in names:
        parts = n.lower().split("/")
        if os.path.splitext(parts[-1])[1] in BAD_EXT or BAD_NAMES & set(parts) or ".." in parts: out.append(f"file type not accepted: {n}")
    text = z.read(mains[0]).decode("utf-8")
    m = re.match(r"\A---\n(.*?)\n---\n(.*)\Z", text, flags=re.S)
    if not m: return out + ["SKILL.md has no frontmatter"]
    fm = dict(line.split(":", 1) for line in m.group(1).splitlines() if ":" in line)
    name = fm.get("name", "").strip()
    try: desc = json.loads(fm.get("description", '""').strip())
    except ValueError: desc = fm.get("description", "").strip()
    if name != slug or not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", name) or len(name) > 64: out.append(f"bad name: {name!r}")
    if not desc or len(desc) > 200: out.append(f"description must be 1 to 200 characters, got {len(desc)}")
    if not m.group(2).strip(): out.append("SKILL.md has no instructions")
    for ref in re.findall(r"`(references/[^`]+)`", m.group(2)):
        if f"{slug}/{ref}" not in names: out.append(f"points to a missing file: {ref}")
    if f"{slug}/CREDITS.md" not in names: out.append("no CREDITS.md")
    return out


def paste_problems(text):
    out = []
    if len(text) > MAX_PASTE: out.append(f"too long to paste ({len(text)} characters)")
    if "Ask me these questions one at a time" not in text: out.append("does not start by asking questions")
    if re.search(r"https?://(github|raw\.githubusercontent)\.com", text): out.append("has a link the AI would need to open")
    if re.search(r"(^|\s)/autopilot\b", text): out.append("has a slash command")
    if re.search(r"\bClaude\b|ToolSearch", text): out.append("names one AI or one tool")
    if "references/" in text or "GUIDE.md" in text: out.append("points at files the person does not have")
    if re.search(r"the skill's|this software skill", text): out.append("refers to a skill the person does not have")
    return out


def main():
    jobs = json.load(open(os.path.join(ROOT, "site_src", "simple.json"), encoding="utf-8"))["jobs"]
    with open(os.path.join(ROOT, "data", "autopilots.json"), encoding="utf-8") as f: built = {r["slug"] for r in json.load(f)}
    jobs = [j for j in jobs if j["slug"] in built]
    n = 0
    for job in jobs:
        slug = job["slug"]; d = os.path.join(OUT, slug)
        try:
            probs = zip_problems(open(os.path.join(d, slug + ".zip"), "rb").read(), slug)
            probs += paste_problems(open(os.path.join(d, "paste.txt"), encoding="utf-8").read())
        except OSError as e:
            probs = [f"missing: {e.filename}"]
        for p in probs: print(f"ERROR {slug}: {p}"); n += 1
    print(f"checked {len(jobs)} portable jobs, {n} problems")
    sys.exit(1 if n else 0)


if __name__ == "__main__":
    main()
