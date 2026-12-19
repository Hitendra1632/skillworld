#!/usr/bin/env python3
"""Validate packs.json against the final set and build dist/packs/<slug>.zip.

A pack ZIP is a folder of skill ZIPs plus START-HERE.md. It is NOT uploaded as one file: the person unzips it
and uploads each skill ZIP (until a human confirms the Claude app accepts several skills in one ZIP).
Writes data/packs.json for the website. Usage: python3 scripts/packs.py
"""
import json, os, sys, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/"
J = lambda p: json.load(open(os.path.join(ROOT, p)))

def main():
    packs, cards = J("packs.json"), {c["name"]: c for c in J("data/cards.json")}
    dl = {d["name"]: d for d in J("data/downloads.json") if d.get("zip_file")}
    sk = {s["name"]: s for s in J("data/skills.json") if s["status"] == "winner"}
    errs, out, warns = [], [], []
    os.makedirs(os.path.join(ROOT, "dist", "packs"), exist_ok=True)
    for p in packs:
        names = [n for n in p["skills"]]
        if not 5 <= len(names) <= 8: errs.append(f"{p['name']}: needs 5-8 skills")
        keep = []
        for n in names:
            c, d = cards.get(n), dl.get(n)
            if not c or not d: warns.append(f"{p['name']}: {n} is not in the final set or has no ZIP (left out of the pack)"); continue
            if c["level"] == "engineer" or "a terminal" in c["needs"]: warns.append(f"{p['name']}: {n} needs a terminal (left out of the pack)"); continue
            if any(x.startswith("a connected app") for x in c["needs"]): warns.append(f"{p['name']}: {n} needs a connected app (left out of the pack)"); continue
            keep.append(n)
        if len(keep) < 5: errs.append(f"{p['name']}: only {len(keep)} usable skills")
        md = [f"# {p['name']} starter pack", "", p["for"], "", "## Install (about 5 minutes)", "",
              "1. In Claude, turn on **Settings → Capabilities → Code execution and file creation**.",
              "2. Unzip this pack. You'll see one ZIP per skill. **Don't unzip those.**",
              "3. For each skill ZIP: click **Plugins** in the sidebar → **Add** → **Upload plugin** → choose the ZIP.", "",
              "## The skills", ""]
        md += [f"- **{n}**: {cards[n]['one_liner']}" for n in keep]
        md += ["", "## Try this first", "", f"> {p['first_prompt']}", "",
               "More help: https://github.com/Hitendra1632/skillworld/blob/main/INSTALL.md", ""]
        zpath = os.path.join(ROOT, "dist", "packs", p["slug"] + ".zip")
        with zipfile.ZipFile(zpath, "w", zipfile.ZIP_STORED) as z:
            for n in keep:
                zi = zipfile.ZipInfo(f"{p['slug']}-pack/{n}.zip", (2020, 1, 1, 0, 0, 0))
                z.writestr(zi, open(os.path.join(ROOT, dl[n]["zip_file"]), "rb").read())
            zi = zipfile.ZipInfo(f"{p['slug']}-pack/START-HERE.md", (2020, 1, 1, 0, 0, 0))
            z.writestr(zi, "\n".join(md))
        out.append({**p, "skills": keep, "zip_file": f"dist/packs/{p['slug']}.zip", "bytes": os.path.getsize(zpath),
                    "download_url": BASE + p["slug"] + ".zip"})
    json.dump(out, open(os.path.join(ROOT, "data", "packs.json"), "w"), indent=1)
    for w in warns: print("WARN", w)
    for e in errs: print("ERROR", e)
    print(f"{len(out)} packs built, {len(errs)} problems")
    sys.exit(1 if errs else 0)

if __name__ == "__main__":
    main()
