#!/usr/bin/env python3
"""Commit the daily run's generated files and push them, without ever merging generated files.

If main moved while the run was building, its results are out of date. Merging them line by line mixed two versions of
data/*.json on 2026-12-28, so instead: go to the new main, build again, try again. Used by .github/workflows/daily-update.yml.
Throws away uncommitted work when it rebuilds, so it only runs in GitHub Actions (or with --force).
"""
import datetime as dt, json, os, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "scripts"))
import check_data  # noqa: E402

PATHS = ["skills", "data", "LEADERBOARD.md", "CHANGELOG.md", "README.md", "docs/README.head.md", "USAGE.md", "autopilots", "orchestrations", "scout/index", "jobs", "master"]
TRIES = 3


class Stop(Exception):
    """The run must not push."""


def update(root, build, check=check_data.problems, branch="main", paths=PATHS, tries=TRIES):
    """Returns "pushed" or "nothing to commit". `build` regenerates every file from the checked-out commit."""
    def git(*a, ok=True):
        r = subprocess.run(["git", *a], cwd=root, capture_output=True, text=True)
        if ok and r.returncode: raise Stop(f"git {' '.join(a[:2])} failed: {r.stderr.strip()}")
        return r
    def tip():
        git("fetch", "-q", "origin", branch)
        return git("rev-parse", "FETCH_HEAD").stdout.strip()

    for n in range(1, tries + 1):
        base, now = git("rev-parse", "HEAD").stdout.strip(), tip()
        if now == base:
            git("add", "-A", "--", *[p for p in paths if os.path.exists(os.path.join(root, p)) or git("ls-files", "--", p).stdout])
            if git("diff", "--cached", "--quiet", ok=False).returncode == 0: return "nothing to commit"
            bad = check(root)
            if bad: raise Stop("the data files do not agree, so nothing was pushed:\n  " + "\n  ".join(bad[:20]))
            with open(os.path.join(root, "data", "summary.json"), encoding="utf-8") as f: s = json.load(f)
            git("commit", "-q", "-m", f"Daily update {dt.datetime.now(dt.timezone.utc):%Y-%m-%d}: {s['winners']} skills in final set, {s['skills']} scored")
            push = git("push", "-q", "origin", f"HEAD:{branch}", ok=False)
            if push.returncode == 0: return "pushed"
            now = tip()
            if now == base: raise Stop(f"push refused, and not because {branch} moved: {push.stderr.strip()}")
        if n == tries: break
        print(f"{branch} moved to {now[:8]} while this run was building: building again from there (try {n + 1} of {tries})", flush=True)
        git("reset", "-q", "--hard", now)
        build()
    raise Stop(f"{branch} moved during each of {tries} builds; the next run will pick it up")


if __name__ == "__main__":
    if not os.environ.get("GITHUB_ACTIONS") and "--force" not in sys.argv:
        sys.exit("This resets the working tree when main has moved. Run it in GitHub Actions, or add --force.")
    try:
        print(update(ROOT, lambda: subprocess.run(["bash", os.path.join(ROOT, "scripts", "daily_build.sh")], check=True)))
    except (Stop, subprocess.CalledProcessError) as e:
        sys.exit(f"::error::{e}")
