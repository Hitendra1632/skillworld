#!/usr/bin/env python3
"""Open one issue on this repo when a platform's steps in site_src/platforms.json were last checked over 30 days ago.
--dry-run prints what it would do."""
import datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TITLE = "Re-check the upload steps for each AI"


def stale(today, days=30):
    with open(os.path.join(ROOT, "site_src", "platforms.json"), encoding="utf-8") as f:
        return [p for p in json.load(f)["platforms"] if (today - dt.date.fromisoformat(p["last_checked"])).days > days]


def main(argv):
    old = stale(dt.date.today())
    if not old:
        print("platform steps are up to date"); return 0
    body = "These steps were last checked over 30 days ago. Re-open each source, fix the steps and update `last_checked` in `site_src/platforms.json`.\n\n" + \
           "\n".join(f"- {p['name']}: {p['last_checked']}, {p['source']}" for p in old)
    if "--dry-run" in argv:
        print(TITLE + "\n" + body); return 0
    found = subprocess.run(["gh", "issue", "list", "--state", "open", "--search", f"{TITLE} in:title", "--json", "number"], capture_output=True, text=True, check=True)
    if json.loads(found.stdout or "[]"):
        print("an issue is already open"); return 0
    subprocess.run(["gh", "issue", "create", "--title", TITLE, "--body", body], check=True)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
