#!/usr/bin/env python3
"""Open a GitHub issue for each recipe that was dropped from today's build ("Recipe <slug>: step <id> needs review").

Reads data/recipes_review.json (written by recipes.py). Skips a recipe if an open issue with the same title already exists.
Needs the `gh` CLI and GH_TOKEN with issues: write. Does nothing (and never fails the run) if gh is unavailable.
Usage: python3 scripts/recipe_issues.py [--repo owner/name]
"""
import argparse, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("--repo", default="Hitendra1632/skillworld"); a = ap.parse_args()
    items = []
    for fn, label in (("recipes_review.json", "Recipe"), ("orchestrations_review.json", "Workflow")):
        path = os.path.join(ROOT, "data", fn)
        if os.path.exists(path): items += [dict(x, label=label) for x in json.load(open(path)) if x["kind"] == "dropped"]
    for x in items:
        m = re.match(r"step (\S+) needs review", x["reason"])
        title = f"{x['label']} {x['slug']}: step {m.group(1) if m else '?'} needs review"
        try:
            found = subprocess.run(["gh", "issue", "list", "-R", a.repo, "--state", "open", "--search", f'"{title}" in:title', "--json", "title", "--jq", ".[].title"],
                                   capture_output=True, text=True, timeout=60)
            if title in found.stdout.splitlines():
                print("already open:", title); continue
            body = f"The daily build dropped the **{x['slug']}** {x['label'].lower()}.\n\nReason: {x['reason']}\n\nPick a replacement skill (or add a fallback) in `{'recipes' if x['label'] == 'Recipe' else 'orchestrations'}/{x['slug']}/{'recipe' if x['label'] == 'Recipe' else 'orchestration'}.json`, then re-run `python3 scripts/{'recipes' if x['label'] == 'Recipe' else 'orchestrations'}.py`."
            r = subprocess.run(["gh", "issue", "create", "-R", a.repo, "--title", title, "--body", body, "--label", "recipe-review"], capture_output=True, text=True, timeout=60)
            if r.returncode != 0:  # the label may not exist yet: retry without it
                r = subprocess.run(["gh", "issue", "create", "-R", a.repo, "--title", title, "--body", body], capture_output=True, text=True, timeout=60)
            print(("opened: " if r.returncode == 0 else "could not open: ") + title)
        except Exception as ex:
            print("recipe_issues:", ex)
    print(f"recipe_issues: {len(items)} dropped recipe(s) checked")
    return 0


if __name__ == "__main__":
    sys.exit(main())
