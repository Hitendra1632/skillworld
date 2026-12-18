#!/usr/bin/env python3
"""Plain-English cards for the final set.

data/cards.json holds one card per final-set skill (written by Claude from the skill's own SKILL.md, cached by
the SHA-256 of that file). This script:
  --check   list skills whose card is missing or stale (the daily routine writes those cards)
  --build   write skills/<vertical>/<folder>/CARD.md for each skill and fill in a plain fallback card
            (marked "auto": true) for any skill still missing one, so the daily Action never breaks.
Usage: python3 scripts/cards.py --check | --build
"""
import hashlib, json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
REPO = "Hitendra1632/skillworld"
SITE = "https://hitendra1632.github.io/skillworld/"

def load(p, default):
    p = os.path.join(ROOT, p)
    return json.load(open(p)) if os.path.exists(p) else default

def winners():
    return [s for s in load("data/skills.json", []) if s["status"] == "winner"]

def skill_hash(s):
    for f in ("SKILL.md", "skill.md"):
        p = os.path.join(ROOT, s["local_path"], f)
        if os.path.exists(p):
            return hashlib.sha256(open(p, encoding="utf-8", errors="replace").read().encode()).hexdigest()
    return None

def cards_by_name():
    return {c["name"]: c for c in load("data/cards.json", [])}

def todo():
    cards, miss, stale, seen = cards_by_name(), [], [], set()
    for s in winners():
        if s["name"] in seen: continue          # same name from two repos shares one card
        seen.add(s["name"])
        c = cards.get(s["name"])
        if not c or c.get("auto"): miss.append(s)
        elif c.get("source_hash") not in {skill_hash(w) for w in winners() if w["name"] == s["name"]}: stale.append(s)
    return miss, stale

def fallback(s):
    d = re.sub(r"\s+", " ", s["description"]).strip()
    first = re.split(r"(?<=[.!?])\s", d)[0]
    words = first.split()
    one = " ".join(words[:15]).rstrip(".,;:") + ("…" if len(words) > 15 else "")
    return dict(name=s["name"], one_liner=one, who_its_for="See the description", try_this=f"Use the {s['name']} skill to help me with: <your task>",
                you_get="See the skill's description for what it produces.", needs=["code execution"], level="intermediate",
                source_hash=skill_hash(s), auto=True)

def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else "--check"
    miss, stale = todo()
    if mode == "--check":
        for s in miss: print("missing", s["name"], s["local_path"])
        for s in stale: print("stale  ", s["name"], s["local_path"])
        print(f"{len(miss)} missing, {len(stale)} stale")
        sys.exit(1 if miss or stale else 0)
    cards = cards_by_name()
    for s in miss:
        cards[s["name"]] = fallback(s)
    for s in stale:
        cards[s["name"]] = {**cards[s["name"]], "stale": True}
    ordered = [cards[s["name"]] for s in winners() if s["name"] in cards]
    json.dump(ordered, open(os.path.join(ROOT, "data", "cards.json"), "w"), indent=1, ensure_ascii=False)
    dl = {d["name"]: d for d in load("data/downloads.json", []) if d.get("zip_file")}
    n = 0
    for s in winners():
        c = cards[s["name"]]
        d = dl.get(s["name"]) if s["status"] == "winner" else None
        # duplicate names: only the best-scoring skill owns the plain name
        if d and d["folder"] != s["local_path"]: d = next((x for x in load("data/downloads.json", []) if x.get("folder") == s["local_path"] and x.get("zip_file")), None)
        lines = [f"# {s['name']}", "", f"**{c['one_liner']}**", "",
                 f"- **Who it's for:** {c['who_its_for']}", f"- **You get:** {c['you_get']}",
                 f"- **Needs:** {', '.join(c['needs'])}", f"- **Level:** {c['level']}", f"- **Score:** {s['score']}/100", "",
                 "**Try this in Claude:**", "", f"> {c['try_this']}", ""]
        if d and c["level"] != "engineer":
            lines += [f"### [⬇ Download for Claude]({d['download_url']})", "",
                      "1. In Claude, turn on **Settings → Capabilities → Code execution and file creation**.",
                      "2. Download the ZIP above and don't unzip it.",
                      "3. Click **Plugins** in the sidebar → **Add** → **Upload plugin** → choose the ZIP.", "",
                      f"Full guide: [INSTALL.md](https://github.com/{REPO}/blob/main/INSTALL.md)", ""]
        else:
            lines += ["For engineers: copy this folder into your agent's skills folder "
                      f"(see the [install guide](https://github.com/{REPO}#install)).", ""]
        lines += [f"Source and credit: see [SOURCE.md](SOURCE.md). Website: {SITE}", ""]
        open(os.path.join(ROOT, s["local_path"], "CARD.md"), "w").write("\n".join(lines))
        n += 1
    print(f"wrote {n} CARD.md files; {len(miss)} fallback cards, {len(stale)} stale")

if __name__ == "__main__":
    main()
