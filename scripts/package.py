#!/usr/bin/env python3
"""Build one uploadable ZIP per final-set skill, plus a manifest.

Each ZIP has a single top-level folder named exactly like the skill's `name:` field,
which is what the Claude app's "upload a skill" needs. Skills with risk flags are skipped.

Writes dist/zips/<name>.zip and data/downloads.json.
Usage: python3 scripts/package.py [--repo owner/name] [--tag skills-latest]
"""
import argparse, hashlib, json, os, re, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LIMIT = 9 * 1024 * 1024            # stay under the app's ~10 MB upload limit
DROPPABLE = {".png", ".jpg", ".jpeg", ".webp", ".gif", ".mp4", ".mov", ".webm", ".mp3", ".wav",
             ".ttf", ".otf", ".woff", ".woff2", ".psd", ".pdf", ".zip", ".bin", ".onnx", ".mjs", ".js", ".json", ".html", ".css"}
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
    return keep, dropped

def build(zpath, name, kept):
    os.makedirs(os.path.dirname(zpath), exist_ok=True)
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for rel, p, _ in sorted(kept):
            arc = f"{name}/" + ("SKILL.md" if rel == "skill.md" else rel)
            zi = zipfile.ZipInfo(arc, (2020, 1, 1, 0, 0, 0))   # fixed time: same input, same bytes
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = (0o755 if os.access(p, os.X_OK) else 0o644) << 16
            z.writestr(zi, open(p, "rb").read())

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
    for r in built:
        if r["dropped_files"]: print("  trimmed", r["name"], "dropped", len(r["dropped_files"]), "files")
        if r["bytes"] > 5 * 1024 * 1024: print("  note: large ZIP", r["name"], r["bytes"] // 1024, "KB")

if __name__ == "__main__":
    main()
