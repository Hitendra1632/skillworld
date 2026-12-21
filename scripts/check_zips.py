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

# autopilot ZIPs: the conductor is a single skill folder `autopilot-<slug>`; the app bundle holds the conductor plus one valid ZIP per skill
rp = os.path.join(ROOT, "data", "autopilots.json")
nrec = 0
if os.path.exists(rp):
    for rc in json.load(open(rp)):
        nrec += 1; errs = []
        c = zipfile.ZipFile(os.path.join(ROOT, rc["conductor_zip"])); cn = c.namelist(); want = f"autopilot-{rc['slug']}"
        if {n.split("/")[0] for n in cn} != {want}: errs.append("conductor top-level folder")
        if f"{want}/SKILL.md" not in cn: errs.append("conductor SKILL.md missing")
        else:
            m = re.search(r"^name:\s*(\S+)", c.read(f"{want}/SKILL.md").decode("utf-8", "replace"), re.M)
            if not m or m.group(1) != want: errs.append("conductor frontmatter name")
        if f"{want}/SOURCE.md" not in cn: errs.append("conductor SOURCE.md missing")
        b = zipfile.ZipFile(os.path.join(ROOT, rc["zip_file"])); bn = b.namelist(); top = f"{rc['slug']}-autopilot"
        for need in [f"{top}/START-HERE.md", f"{top}/{want}.zip"] + [f"{top}/{n}.zip" for n in rc["skills"]]:
            if need not in bn: errs.append(f"bundle missing {need.split('/')[-1]}")
        if rc["bytes"] > 60 * 1024 * 1024: errs.append("bundle very large")
        legacy = os.path.join(ROOT, os.path.dirname(rc["conductor_zip"]), f"recipe-{rc['slug']}.zip")   # old name, kept for one release
        if not os.path.exists(legacy) or open(legacy, "rb").read() != open(os.path.join(ROOT, rc["conductor_zip"]), "rb").read(): errs.append("old-name conductor ZIP (recipe-<slug>.zip) missing or different")
        if errs: bad += 1; print("FAIL autopilot", rc["slug"], "; ".join(errs))
    print(f"checked {nrec} autopilot ZIPs")
fp = os.path.join(ROOT, "data", "orchestrations.json")
nflow = 0
if os.path.exists(fp):
    for f in json.load(open(fp)):
        nflow += 1; errs = []; want = f"flow-{f['slug']}"
        c = zipfile.ZipFile(os.path.join(ROOT, f["conductor_zip"])); cn = c.namelist()
        if {n.split("/")[0] for n in cn} != {want}: errs.append("conductor top-level folder")
        if f"{want}/SKILL.md" not in cn: errs.append("conductor SKILL.md missing")
        else:
            m = re.search(r"^name:\s*(\S+)", c.read(f"{want}/SKILL.md").decode("utf-8", "replace"), re.M)
            if not m or m.group(1) != want: errs.append("conductor frontmatter name")
        for need in (f"{want}/templates/STATE.md", f"{want}/SOURCE.md"):
            if need not in cn: errs.append(f"conductor missing {need.split('/')[-1]}")
        b = zipfile.ZipFile(os.path.join(ROOT, f["zip_file"])); bn = b.namelist(); top = f"{f['slug']}-workflow"
        for need in [f"{top}/START-HERE.md", f"{top}/{want}.zip"] + [f"{top}/autopilot-{r}.zip" for r in f["autopilots"]] + [f"{top}/{n}.zip" for n in f["skills"]]:
            if need not in bn: errs.append(f"bundle missing {need.split('/')[-1]}")
        if errs: bad += 1; print("FAIL workflow", f["slug"], "; ".join(errs))
    print(f"checked {nflow} workflow ZIPs")
print(f"checked {len(rows)} ZIPs, {bad} problems")
sys.exit(1 if bad else 0)
