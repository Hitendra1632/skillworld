#!/usr/bin/env python3
"""Build one uploadable ZIP per final-set skill, plus a manifest.

Each ZIP has a single top-level folder named exactly like the skill's `name:` field,
which is what the Claude app's "upload a skill" needs. Skills with risk flags are skipped.

Writes dist/zips/<name>.zip and data/downloads.json, and dist/native.zip (Native skills, from native/).
Usage: python3 scripts/package.py [--repo owner/name] [--tag skills-latest]
"""
import argparse, hashlib, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMIT = 9 * 1024 * 1024            # stay under the app's ~10 MB upload limit
DROPPABLE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".mov", ".webm", ".mp3", ".wav",
             ".ttf", ".otf", ".woff", ".woff2", ".psd", ".pdf", ".zip", ".bin", ".onnx", ".mjs", ".js", ".json", ".html", ".css"}
MEDIA_ONLY = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".mov", ".webm", ".mp3", ".wav", ".ttf", ".otf", ".woff", ".woff2", ".psd"}
SKIP_DIRS = {".git", "node_modules", "__pycache__"}

def files_of(src):
    out = []
    for r, ds, fs in os.walk(src):
        ds[:] = sorted(d for d in ds if d not in SKIP_DIRS)
        for f in sorted(fs):
            p = os.path.join(r, f)
            if os.path.islink(p) or not os.path.isfile(p):
                continue
            rel = os.path.relpath(p, src)
            if rel == "CARD.md": continue          # skillworld's own page, not part of the skill
            out.append((rel, p, os.path.getsize(p)))
    return out

def choose(files):
    """Return (kept, dropped). Drops the biggest optional files until the ZIP fits."""
    keep = list(files)
    dropped = []
    def total(): return sum(s for _, _, s in keep)
    must = {"SKILL.md", "skill.md", "SOURCE.md"}
    for rel, p, size in sorted(files, key=lambda x: -x[2]):
        if total() <= LIMIT: break
        if rel in must or rel.startswith("UPSTREAM-") or rel.lower().startswith("license"): continue
        if size > 200 * 1024 and os.path.splitext(rel)[1].lower() in DROPPABLE:
            keep = [k for k in keep if k[0] != rel]; dropped.append(rel)
    if total() > LIMIT:
        # Second pass: many small pictures and sounds can still add up. Drop media (never code or text), biggest first.
        for rel, p, size in sorted(keep, key=lambda x: -x[2]):
            if total() <= LIMIT: break
            if rel in must or rel.startswith("UPSTREAM-") or rel.lower().startswith("license"): continue
            if os.path.splitext(rel)[1].lower() in MEDIA_ONLY:
                keep = [k for k in keep if k[0] != rel]; dropped.append(rel)
    return keep, dropped

def build(zpath, name, kept):
    os.makedirs(os.path.dirname(zpath), exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel, p, _ in sorted(kept):
            arc = f"{name}/" + ("SKILL.md" if rel == "skill.md" else rel)
            zi = zipfile.ZipInfo(arc, (2020, 1, 1, 0, 0, 0))   # fixed time: same input, same bytes
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o755 if os.access(p, os.X_OK) else 0o644) << 16
            with open(p, "rb") as f: z.writestr(zi, f.read())

JUDGE_NAME = "autopilot-judge"
JUDGE_MUST_SAY = ["Is this what you wanted? (yes / no, and why)", "cant_check", "autopilot-run.json", "separate subagent", "PASS only if every check"]


def judge_errors(text):
    """Everything wrong with autopilots/_judge/SKILL.md. Empty = fine."""
    errs = []
    m = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not m: return ["_judge/SKILL.md has no frontmatter"]
    fm = m.group(1)
    nm = re.search(r"^name:\s*(\S+)", fm, re.M)
    if not nm or nm.group(1) != JUDGE_NAME: errs.append(f"_judge frontmatter name must be {JUDGE_NAME}")
    if not re.search(r"^description:\s*\S", fm, re.M): errs.append("_judge frontmatter needs a description")
    if not re.search(r"^\s+version:\s*[\"']?\d", fm, re.M): errs.append("_judge frontmatter needs metadata.version")
    for phrase in JUDGE_MUST_SAY:
        if phrase not in text: errs.append(f"_judge/SKILL.md must say: {phrase}")
    return errs


def build_judge():
    """The shared checker skill: one ZIP with a single top-level folder `autopilot-judge` (SKILL.md, README.md, run-schema.json, SOURCE.md).
    Every autopilot installs it alongside its conductor. Deterministic bytes. Writes dist/autopilots/conductors/autopilot-judge.zip and data/judge.json.
    Returns (info dict, errors)."""
    d = os.path.join(ROOT, "autopilots", "_judge")
    sk = os.path.join(d, "SKILL.md"); rs = os.path.join(ROOT, "autopilots", "run-schema.json")
    if not os.path.isfile(sk): return None, ["autopilots/_judge/SKILL.md is missing"]
    if not os.path.isfile(rs): return None, ["autopilots/run-schema.json is missing"]
    text = open(sk, encoding="utf-8").read()
    errs = judge_errors(text)
    try: json.load(open(rs))
    except ValueError as ex: errs.append(f"run-schema.json is not valid JSON: {ex}")
    if errs: return None, errs
    version = re.search(r"^\s+version:\s*[\"']?([0-9][0-9.]*)", text, re.M).group(1)
    readme = open(os.path.join(d, "README.md"), encoding="utf-8").read() if os.path.isfile(os.path.join(d, "README.md")) else ""
    source = ("# Autopilot judge\n\nA skillworld skill (MIT). It is installed with every skillworld autopilot and checks, with tools, that the autopilot's job is really done.\n"
              "Source: https://github.com/Hitendra1632/skillworld/tree/main/autopilots/_judge\n")
    cpath = os.path.join(ROOT, "dist", "autopilots", "conductors", JUDGE_NAME + ".zip")
    os.makedirs(os.path.dirname(cpath), exist_ok=True)
    fixed = (2020, 1, 1, 0, 0, 0)
    with zipfile.ZipFile(cpath, "w", zipfile.ZIP_DEFLATED) as z:
        for nm, body in ((f"{JUDGE_NAME}/SKILL.md", text), (f"{JUDGE_NAME}/README.md", readme),
                         (f"{JUDGE_NAME}/run-schema.json", open(rs, encoding="utf-8").read()), (f"{JUDGE_NAME}/SOURCE.md", source)):
            zi = zipfile.ZipInfo(nm, fixed); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, body)
    blob = open(cpath, "rb").read()
    info = dict(name=JUDGE_NAME, version=version, zip_file=f"dist/autopilots/conductors/{JUDGE_NAME}.zip", bytes=len(blob),
                sha256=hashlib.sha256(blob).hexdigest(),
                download_url=f"https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/{JUDGE_NAME}.zip")
    json.dump(info, open(os.path.join(ROOT, "data", "judge.json"), "w"), indent=1)
    return info, []


CONNECT_NAME = "autopilot-connect"


PALETTE_NAME = "three-colour-palette"


def build_palette():
    """The three-colour skill (autopilots/_palette), packaged like the judge. Returns (info, errors)."""
    d = os.path.join(ROOT, "autopilots", "_palette")
    sk = os.path.join(d, "SKILL.md")
    if not os.path.isfile(sk): return None, ["autopilots/_palette/SKILL.md is missing"]
    text = open(sk, encoding="utf-8").read()
    if not re.search(rf"^name:\s*{PALETTE_NAME}\s*$", text, re.M): return None, [f"_palette frontmatter name must be {PALETTE_NAME}"]
    cpath = os.path.join(ROOT, "dist", "autopilots", "conductors", PALETTE_NAME + ".zip")
    os.makedirs(os.path.dirname(cpath), exist_ok=True)
    with zipfile.ZipFile(cpath, "w", zipfile.ZIP_DEFLATED) as z:
        for nm in ("SKILL.md", "README.md", "check_palette.py"):
            zi = zipfile.ZipInfo(f"{PALETTE_NAME}/{nm}", (2020, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, open(os.path.join(d, nm), "rb").read())
    return dict(name=PALETTE_NAME, zip_file=f"dist/autopilots/conductors/{PALETTE_NAME}.zip"), []


def build_connect():
    """The shared step-0 skill (autopilots/_connect), packaged like the judge. Returns (info, errors)."""
    d = os.path.join(ROOT, "autopilots", "_connect")
    sk = os.path.join(d, "SKILL.md")
    if not os.path.isfile(sk): return None, ["autopilots/_connect/SKILL.md is missing"]
    text = open(sk, encoding="utf-8").read()
    if not re.search(rf"^name:\s*{CONNECT_NAME}\s*$", text, re.M): return None, [f"_connect frontmatter name must be {CONNECT_NAME}"]
    version = re.search(r"^\s+version:\s*[\"']?([0-9][0-9.]*)", text, re.M).group(1)
    readme = open(os.path.join(d, "README.md"), encoding="utf-8").read()
    source = ("# Autopilot connect\n\nA skillworld skill (MIT). It is installed with every skillworld autopilot and asks, once, what you can connect.\n"
              "Source: https://github.com/Hitendra1632/skillworld/tree/main/autopilots/_connect\n")
    cpath = os.path.join(ROOT, "dist", "autopilots", "conductors", CONNECT_NAME + ".zip")
    os.makedirs(os.path.dirname(cpath), exist_ok=True)
    with zipfile.ZipFile(cpath, "w", zipfile.ZIP_DEFLATED) as z:
        for nm, body in (("SKILL.md", text), ("README.md", readme), ("SOURCE.md", source)):
            zi = zipfile.ZipInfo(f"{CONNECT_NAME}/{nm}", (2020, 1, 1, 0, 0, 0)); zi.compress_type = zipfile.ZIP_DEFLATED; zi.external_attr = 0o644 << 16
            z.writestr(zi, body)
    blob = open(cpath, "rb").read()
    info = dict(name=CONNECT_NAME, version=version, zip_file=f"dist/autopilots/conductors/{CONNECT_NAME}.zip", bytes=len(blob), sha256=hashlib.sha256(blob).hexdigest(),
                download_url=f"https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/{CONNECT_NAME}.zip")
    json.dump(info, open(os.path.join(ROOT, "data", "connect.json"), "w"), indent=1)
    return info, []


def build_native(src=None, out=None):
    """Native skills (install.sh --native): one ZIP with a single top-level folder `native/`, holding the scripts and `native/skill/`.
    Deterministic bytes. Returns (info, errors)."""
    src = src or os.path.join(ROOT, "native")
    out = out or os.path.join(ROOT, "dist", "native.zip")
    missing = [n for n in ("native.py", "merge.py", "skill/SKILL.md", "skill/README.md") if not os.path.isfile(os.path.join(src, n))]
    if missing: return None, [f"native/{n} is missing" for n in missing]
    with open(os.path.join(src, "skill", "SKILL.md"), encoding="utf-8") as f: text = f.read()
    if not re.search(r"^name:\s*skillworld-native\s*$", text, re.M): return None, ["native/skill/SKILL.md frontmatter name must be skillworld-native"]
    build(out, "native", [f for f in files_of(src) if not f[0].endswith(".pyc") and os.path.basename(f[0]) != ".DS_Store"])
    with open(out, "rb") as f: blob = f.read()
    return dict(name="skillworld-native", zip_file=out, bytes=len(blob), sha256=hashlib.sha256(blob).hexdigest()), []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", default="Hitendra1632/skillworld")
    ap.add_argument("--tag", default="skills-latest")
    a = ap.parse_args()
    skills = [s for s in json.load(open(os.path.join(ROOT, "data", "skills.json"))) if s["status"] == "winner"]
    skills.sort(key=lambda s: -s["score"])
    out_dir = os.path.join(ROOT, "dist", "zips")
    for f in (os.listdir(out_dir) if os.path.isdir(out_dir) else []):
        os.remove(os.path.join(out_dir, f))
    base = f"https://github.com/{a.repo}/releases/download/{a.tag}/"
    seen, rows, skipped = set(), [], []
    for s in skills:
        src = os.path.join(ROOT, s["local_path"])
        sk = next((f for f in ("SKILL.md", "skill.md") if os.path.exists(os.path.join(src, f))), None)
        text = open(os.path.join(src, sk), encoding="utf-8", errors="replace").read() if sk else ""
        m = re.search(r'^name:\s*["\']?([A-Za-z0-9._-]+)', text, re.M)
        if not sk or not m:
            skipped.append((s["name"], "no readable SKILL.md name")); continue
        name = m.group(1)
        if s["risk_flags"]:
            skipped.append((name, "risk flags: " + "; ".join(s["risk_flags"]))); continue
        owner = s["repo"].split("/")[0].lower()
        zname = name if name not in seen else f"{name}--{owner}"
        seen.add(name)
        kept, dropped = choose(files_of(src))
        size_kept = sum(x[2] for x in kept)
        row = dict(name=name, zip_name=zname, vertical=s["vertical"], folder=s["local_path"], score=s["score"],
                   repo=s["repo"], dropped_files=dropped, too_large=False)
        if size_kept > LIMIT:
            row["too_large"] = True; rows.append(row); skipped.append((name, "too large even after trimming")); continue
        zpath = os.path.join(out_dir, zname + ".zip")
        build(zpath, name, kept)
        data = open(zpath, "rb").read()
        row.update(zip_file=f"dist/zips/{zname}.zip", bytes=len(data), sha256=hashlib.sha256(data).hexdigest(),
                   download_url=base + zname + ".zip")
        rows.append(row)
    json.dump(rows, open(os.path.join(ROOT, "data", "downloads.json"), "w"), indent=1)
    built = [r for r in rows if r.get("zip_file")]
    print(f"{len(built)} ZIPs built, {len(skipped)} skipped")
    for n, why in skipped: print("  skipped", n, "-", why)
    pinfo, perrs = build_palette()
    assert not perrs, perrs
    jinfo, jerrs = build_judge()
    if jerrs:
        for e in jerrs: print("ERROR judge:", e)
        sys.exit(1)
    print(f"judge skill {jinfo['name']} v{jinfo['version']} packaged ({jinfo['bytes']} bytes)")
    cinfo, cerrs = build_connect()
    if cerrs:
        for e in cerrs: print("ERROR connect:", e)
        sys.exit(1)
    ninfo, nerrs = build_native()
    if nerrs:
        for e in nerrs: print("ERROR native:", e)
        sys.exit(1)
    print(f"Native skills packaged ({ninfo['bytes']} bytes)")
    for r in built:
        if r["dropped_files"]: print("  trimmed", r["name"], "dropped", len(r["dropped_files"]), "files")
        if r["bytes"] > 5 * 1024 * 1024: print("  note: large ZIP", r["name"], r["bytes"] // 1024, "KB")

if __name__ == "__main__":
    main()
