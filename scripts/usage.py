#!/usr/bin/env python3
"""Record download counts for every asset on the skills-latest release, then write USAGE.md.

Re-uploading a changed file resets its count, so run this BEFORE the workflow uploads new assets. It appends one row per asset per day
to data/usage.csv (date, asset, kind, downloads). Counts are totals GitHub reports for the asset; no individual is tracked.
Usage: python3 scripts/usage.py [--repo owner/name] [--tag skills-latest]
"""
import argparse, csv, datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CSV = os.path.join(ROOT, "data", "usage.csv")


def kind_of(name, autopilots, packs, flows=()):
    base = name[:-4] if name.endswith(".zip") else name
    if base.startswith("flow-") or base.endswith("-workflow") or base in flows: return "workflow"
    if base.startswith(("autopilot-", "recipe-")) or base in autopilots: return "autopilot"   # recipe-<slug>.zip is the old name, still on the release
    if base in packs: return "pack"
    return "skill"


def fetch(repo, tag):
    out = subprocess.run(["gh", "api", f"repos/{repo}/releases/tags/{tag}"], capture_output=True, text=True)
    if out.returncode != 0:
        print("usage: no release yet or gh unavailable:", out.stderr.strip()[:200]); return None
    return json.loads(out.stdout).get("assets", [])


def load_rows():
    if not os.path.exists(CSV): return []
    return list(csv.DictReader(open(CSV)))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", default="Hitendra1632/skillworld"); ap.add_argument("--tag", default="skills-latest")
    a = ap.parse_args()
    today = dt.date.today().isoformat()
    J = lambda p: json.load(open(os.path.join(ROOT, p))) if os.path.exists(os.path.join(ROOT, p)) else []
    autopilots = {r["slug"] for r in J("data/autopilots.json")}
    flows = {r["slug"] for r in J("data/orchestrations.json")} if os.path.exists(os.path.join(ROOT, "data", "orchestrations.json")) else set()
    packs = {p["slug"] for p in J("data/packs.json")}
    rows = load_rows()
    assets = fetch(a.repo, a.tag)
    if assets is not None:
        rows = [r for r in rows if r["date"] != today]
        for x in assets:
            rows.append({"date": today, "asset": x["name"], "kind": kind_of(x["name"], autopilots, packs, flows), "downloads": str(x["download_count"])})
        os.makedirs(os.path.dirname(CSV), exist_ok=True)
        with open(CSV, "w", newline="") as f:
            w = csv.DictWriter(f, fieldnames=["date", "asset", "kind", "downloads"]); w.writeheader(); w.writerows(rows)
    write_report(rows, today)


def window(rows, days, today):
    """Downloads gained per asset over the last N days (latest total minus the total N days ago, or the earliest known)."""
    cut = (dt.date.fromisoformat(today) - dt.timedelta(days=days)).isoformat()
    by = {}
    for r in rows: by.setdefault(r["asset"], []).append((r["date"], int(r["downloads"]), r["kind"]))
    out = {}
    for asset, pts in by.items():
        pts.sort()
        latest = pts[-1]
        before = [p for p in pts if p[0] <= cut]
        base = before[-1][1] if before else (pts[0][1] if len(pts) > 1 else 0)
        out[asset] = (max(0, latest[1] - base), latest[1], latest[2])
    return out


def write_report(rows, today):
    lines = ["# Usage", "", f"Download counts for the `skills-latest` release assets, recorded daily (last update {today}).",
             "Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.", ""]
    if not rows:
        lines += ["No data recorded yet. The daily workflow starts filling this in.", ""]
    else:
        w7, w30 = window(rows, 7, today), window(rows, 30, today)
        for kind, title in (("autopilot", "Autopilots"), ("workflow", "Workflows"), ("pack", "Packs"), ("skill", "Skills")):
            lines += [f"## Top {title.lower()}", "", "| Asset | Last 7 days | Last 30 days | All time |", "|---|---:|---:|---:|"]
            items = sorted([(a, v) for a, v in w30.items() if v[2] == kind], key=lambda x: (-x[1][1], -x[1][0], x[0]))[:10]
            for a, v in items: lines.append(f"| {a} | {w7[a][0]} | {v[0]} | {v[1]} |")
            lines.append("")
    lines += ['## Connecting your tools (optional)\n\nEvery autopilot first asks, once, what you can connect, so it works from your real data. Say "skip" and it uses what you paste or attach instead. It never asks for a password or key in the chat, reads only, and asks for a yes before anything is changed. Set `SKILLWORLD_CONNECT=minimal` to be asked only for what a job cannot do without, or `never` to skip the question.\n\n| Where you run it | How to add a connector |\n|---|---|\n| Claude app and claude.ai | Customize → Connectors → pick it, or + Add → Add custom connector |\n| Claude Code | `claude mcp add --transport http <name> <url>`, then `/mcp` to sign in. Command-line tools: sign in yourself, for example `gh auth login` |\n| Codex | `codex mcp add <name> --url <url>`, or `[mcp_servers.<name>]` in `config.toml` |\n| Gemini CLI | `gemini mcp add --transport http <name> <url>`, or `mcpServers` in `settings.json` |\n| Antigravity CLI | `agy mcp add --type http <name> <url>`, or `mcpServers` in `~/.gemini/config/mcp_config.json` |\n| ChatGPT | Settings → Plugins → pick the app → Connect |\n\nMenus change; if yours differ, follow your tool\'s own help page.', "", '## Make your skills native (optional)\n\nSkills can learn how you work, on your own computer only, and change only what you approve. Install with `--native`, then `skillworld native init`, `native review`, `native schedule` and `native revert <skill>`. [All the commands](INSTALL.md#make-your-skills-native).', ""]
    open(os.path.join(ROOT, "USAGE.md"), "w").write("\n".join(lines))
    print(f"usage: {len(rows)} rows, report written")


if __name__ == "__main__":
    main()
