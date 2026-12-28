#!/usr/bin/env python3
"""Do the generated data files agree with each other? Two runs merged line by line do not (2026-12-28).

Run: python3 scripts/check_data.py   (exit 1 and one line per problem). commit_update.py calls it before every push.
"""
import collections, csv, json, os, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def problems(root=ROOT):
    out, data = [], {}
    for f in ("skills.json", "summary.json", "cards.json"):
        try:
            with open(os.path.join(root, "data", f), encoding="utf-8") as h: data[f] = json.load(h)
        except (OSError, ValueError) as e:
            out.append(f"data/{f} cannot be read: {e}")
    if out: return out
    skills, summary, cards = data["skills.json"], data["summary.json"], data["cards.json"]
    win = [s for s in skills if s.get("status") == "winner"]
    if len(skills) != summary["skills"]: out.append(f"data/skills.json has {len(skills)} skills, summary.json says {summary['skills']}")
    if len(win) != summary["winners"]: out.append(f"data/skills.json has {len(win)} winners, summary.json says {summary['winners']}")
    with open(os.path.join(root, "data", "skills.csv"), encoding="utf-8", newline="") as h: rows = sum(1 for _ in csv.reader(h)) - 1
    if rows != len(skills): out.append(f"data/skills.csv has {rows} skills, skills.json has {len(skills)}")
    out += [f"excluded skill is a winner: {s['repo']}::{s['name']}" for s in win if s.get("excluded")]
    twice = lambda keys: [k for k, n in collections.Counter(keys).items() if n > 1]
    out += [f"skill listed twice: {r}::{p}" for r, p in twice((s["repo"], s["path"]) for s in skills)]
    named = collections.Counter(s["name"] for s in win)   # cards.py writes one card per winner, so two winners with one name repeat it
    out += [f"card listed twice: {n}" for n, k in collections.Counter(c["name"] for c in cards).items() if k > max(1, named[n])]
    have = {c["name"] for c in cards}
    out += [f"winner without a card: {n}" for n in sorted({s["name"] for s in win} - have)]
    return out + job_problems(root)


def job_problems(root):
    """A half-finished build must not publish a broken job: every autopilot has one whole file and a line in the master skill."""
    try:
        with open(os.path.join(root, "data", "autopilots.json"), encoding="utf-8") as h: slugs = [r["slug"] for r in json.load(h)]
        flows = os.path.join(root, "data", "orchestrations.json")
        if os.path.exists(flows):
            with open(flows, encoding="utf-8") as h: slugs += [r["slug"] for r in json.load(h)]
    except FileNotFoundError: return []
    except ValueError as e: return [f"data/autopilots.json or orchestrations.json cannot be read: {e}"]
    def text(*p):
        try:
            with open(os.path.join(root, *p), encoding="utf-8") as h: return h.read()
        except OSError: return ""
    out, master = [], text("master", "SKILL.md")
    for s in slugs:
        job = text("jobs", s + ".md")
        if not (job.startswith("# skillworld job:") and "\nFINAL CHECK\n" in job and job.endswith("\n")): out.append(f"jobs/{s}.md is missing or cut off")
        if f"\n- {s}:" not in master: out.append(f"master/SKILL.md does not list {s}")
    try: have = {f[:-3] for f in os.listdir(os.path.join(root, "jobs")) if f.endswith(".md")} - {"skills"}
    except OSError: have = set()
    return out + [f"jobs/{s}.md has no autopilot" for s in sorted(have - set(slugs))]


if __name__ == "__main__":
    bad = problems()
    for b in bad[:30]: print("problem:", b)
    print(f"data check: {len(bad)} problems")
    sys.exit(1 if bad else 0)
