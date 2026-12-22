#!/usr/bin/env python3
"""Build the Skill Scout index and package the Scout skill.

Writes:
  scout/index/scout-index.json    one entry per installable skill and autopilot (name, kind, one_liner, who_its_for, needs,
                                  author, license, download_url, sha256, triggers). Skills without a ZIP are left out.
  dist/scout/skill-scout.zip      the Scout skill (single top-level folder `skill-scout`) with a copy of the index
  data/scout.json                 small summary for the site

Runs daily after `cards.py --build`, `package.py` and `autopilots.py`. `triggers` are 5-10 short phrases derived from the
card and description; curation.json may carry a "triggers" object {name: [phrases]} to override them.
Usage: python3 scripts/scout_index.py
"""
import hashlib, json, os, re, zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://hitendra1632.github.io/skillworld"
J = lambda p, d=None: json.load(open(os.path.join(ROOT, p))) if os.path.exists(os.path.join(ROOT, p)) else d
FIXED = (2020, 1, 1, 0, 0, 0)


def clean(t):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]*>", "", t or "")).strip(" .")


def first_sentence(t, n=140):
    t = re.sub(r"\s+", " ", t or "").strip()
    s = re.split(r"(?<=[.!?])\s", t, 1)[0]
    return s[:n].rstrip(" .")


def main():
    cards = {c["name"]: c for c in J("data/cards.json", [])}
    dl = {d["name"]: d for d in J("data/downloads.json", []) if d.get("zip_file") and os.path.exists(os.path.join(ROOT, d["zip_file"]))}
    skills = [s for s in J("data/skills.json", []) if s["status"] == "winner" and s["name"] in dl and not s.get("excluded") and not s.get("risk_flags")]
    autopilots = J("data/autopilots.json", [])
    cur = J("curation.json", {}) or {}
    override = cur.get("triggers", {}); extra = cur.get("extra_triggers", {})
    entries, seen = [], set()
    for r in autopilots:
        trig = [r["title"], r["one_liner"], f"run the {r['slug']} autopilot"] + [o.rsplit(".", 1)[0].replace("-", " ") for o in r["outputs"]][:4] + [r["audience"] + " " + r["title"].lower()]
        entries.append({"name": r["slug"], "kind": "autopilot", "one_liner": r["one_liner"], "who_its_for": r["audience"], "needs": r["needs"],
                        "author": "skillworld", "license": "MIT", "download_url": r["download_url"], "sha256": r["sha256"], "slug": r["slug"],
                        "skills": r["skills"], "connections": [{"id": c["id"], "name": c["name"], "unlocks": c["unlocks"]} for c in r.get("connections", [])], "triggers": (override.get(r["slug"]) or (trig[:7] + extra.get(r["slug"], []) + [f"run the {r['slug']} recipe"]))[:14]})  # last phrase: the old name
        seen.add(r["slug"])
    for f in J("data/orchestrations.json", []):
        trig = [f["title"], f["one_liner"], f"run the {f['slug']} workflow", f["audience"] + " " + f["title"].lower()] + [s["title"].lower() for s in f["stages"]][:5]
        entries.append({"name": f["slug"], "kind": "workflow", "one_liner": f["one_liner"], "who_its_for": f["audience"], "needs": f["needs"],
                        "author": "skillworld", "license": "MIT", "download_url": f["download_url"], "sha256": f["sha256"], "slug": f["slug"],
                        "skills": f["skills"], "install_items": f["install_items"], "triggers": (override.get(f["slug"]) or (trig[:6] + extra.get(f["slug"], [])))[:14]})
        seen.add(f["slug"])
    for s in sorted(skills, key=lambda s: -s["score"]):
        n = s["name"]
        if n in seen: continue
        seen.add(n)
        c = cards.get(n)
        if not c or c["level"] == "engineer" and False: continue
        d = dl[n]
        trig = [c["one_liner"], c["who_its_for"], clean(c["try_this"]), n.replace("-", " "), first_sentence(s["description"])]
        entries.append({"name": n, "kind": "skill", "one_liner": c["one_liner"], "who_its_for": c["who_its_for"], "needs": c["needs"], "level": c["level"],
                        "author": s["repo"].split("/")[0], "license": s["license"] or "see source", "download_url": d["download_url"], "sha256": d["sha256"],
                        "slug": d["zip_name"], "triggers": [t for t in (override.get(n) or trig) if t][:10]})
    idx_dir = os.path.join(ROOT, "scout", "index"); os.makedirs(idx_dir, exist_ok=True)
    idx_path = os.path.join(idx_dir, "scout-index.json")
    json.dump({"base": SITE, "entries": entries}, open(idx_path, "w"), separators=(",", ":"), ensure_ascii=False)

    # package the Scout skill (never include tests or adapters; those are for the website and the repo)
    out = os.path.join(ROOT, "dist", "scout"); os.makedirs(out, exist_ok=True)
    zpath = os.path.join(out, "skill-scout.zip")
    with zipfile.ZipFile(zpath, "w", zipfile.ZIP_DEFLATED) as z:
        for rel in ("SKILL.md", "scripts/find.py", "scripts/install.py", "README.md"):
            z.writestr(zipfile.ZipInfo("skill-scout/" + rel, FIXED), open(os.path.join(ROOT, "scout", rel), "rb").read())
        z.writestr(zipfile.ZipInfo("skill-scout/index/scout-index.json", FIXED), open(idx_path, "rb").read())
        z.writestr(zipfile.ZipInfo("skill-scout/SOURCE.md", FIXED), b"# skill-scout\n\nPart of skillworld (MIT): https://github.com/Hitendra1632/skillworld\n")
    sha = hashlib.sha256(open(zpath, "rb").read()).hexdigest()
    json.dump({"entries": len(entries), "autopilots": len(autopilots), "zip": "dist/scout/skill-scout.zip", "sha256": sha, "bytes": os.path.getsize(zpath)},
              open(os.path.join(ROOT, "data", "scout.json"), "w"), indent=1)
    print(f"scout index: {len(entries)} entries ({len(autopilots)} autopilots), skill-scout.zip {os.path.getsize(zpath) // 1024} KB")


if __name__ == "__main__":
    main()
