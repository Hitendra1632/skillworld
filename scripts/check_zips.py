#!/usr/bin/env python3
"""Check every built ZIP: one top-level folder, named like the skill's `name:`, with SKILL.md inside."""
import json, os, re, sys, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
bad = 0
rows = [r for r in json.load(open(os.path.join(ROOT, "data", "downloads.json"))) if r.get("zip_file")]
for r in rows:
    z = zipfile.ZipFile(os.path.join(ROOT, r["zip_file"]))
    names = z.namelist()
    tops = {n.split("/")[0] for n in names}
    errs = []
    if tops != {r["name"]}: errs.append(f"top-level folders {sorted(tops)}")
    if f"{r['name']}/SKILL.md" not in names: errs.append("SKILL.md missing")
    else:
        m = re.search(r'^name:\s*["\']?([A-Za-z0-9._-]+)', z.read(f"{r['name']}/SKILL.md").decode("utf-8", "replace"), re.M)
        if not m or m.group(1) != r["name"]: errs.append("frontmatter name differs from folder")
    if not any(n.startswith(f"{r['name']}/SOURCE.md") for n in names): errs.append("SOURCE.md missing")
    if r["bytes"] > 10 * 1024 * 1024: errs.append("over 10 MB")
    if errs:
        bad += 1; print("FAIL", r["zip_name"], "; ".join(errs))
print(f"checked {len(rows)} ZIPs, {bad} problems")
sys.exit(1 if bad else 0)
