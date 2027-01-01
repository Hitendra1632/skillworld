#!/usr/bin/env python3
"""Make the skills-latest release match the built ZIPs, touching only what changed.

  python3 scripts/release_sync.py dist/zips/*.zip dist/packs/*.zip ...   [--dry-run]

Re-uploading every file on every run used up GitHub's hourly API limit. Each release asset carries a sha256 `digest`, and our ZIPs are
built with fixed timestamps, so a file whose digest matches is left alone (and keeps its download count). Assets with no local file are deleted.
"""
import argparse, hashlib, json, os, subprocess, sys, time

BATCH = 50
WAITS = (15, 60, 120)   # seconds before each new try: one GitHub hiccup used to leave the site pointing at files that were never uploaded


def gh(args):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def assets(repo, tag, run=gh):
    """[(id, name, digest or None)] for the release, 100 per API call."""
    rid = json.loads(run(["api", f"repos/{repo}/releases/tags/{tag}"]))["id"]
    out, page = [], 1
    while True:
        got = json.loads(run(["api", f"repos/{repo}/releases/{rid}/assets?per_page=100&page={page}"]))
        out += [(a["id"], a["name"], a.get("digest")) for a in got]
        if len(got) < 100: return out
        page += 1


def digest(path):
    with open(path, "rb") as f: return "sha256:" + hashlib.sha256(f.read()).hexdigest()


def plan(files, remote):
    """(paths to upload, asset names to delete)."""
    local = {}
    for p in files:
        n = os.path.basename(p)
        if n in local and digest(local[n]) != digest(p): raise SystemExit(f"two different files are both named {n}: {local[n]} and {p}")
        local[n] = p
    have = {name: d for _, name, d in remote}
    upload = [p for n, p in sorted(local.items()) if have.get(n) != digest(p)]
    delete = sorted(n for n in have if n not in local)
    # a half-finished build must not empty the release
    if delete and len(delete) > len(have) / 2: raise SystemExit(f"refusing to delete {len(delete)} of {len(have)} assets: was the build complete?")
    return upload, delete


def main(argv=None, run=gh, sleep=time.sleep):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="+"); ap.add_argument("--repo", default=os.environ.get("GITHUB_REPOSITORY", "Hitendra1632/skillworld"))
    ap.add_argument("--tag", default="skills-latest"); ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args(argv)
    for wait in (*WAITS, None):
        try: return sync(a, run)
        except subprocess.CalledProcessError as e:
            if wait is None: raise
            print(f"GitHub said: {(e.stderr or str(e)).strip()[:300]}\ntrying again in {wait} seconds, only what is still missing", flush=True)
            sleep(wait)


def sync(a, run):
    """One try. It looks at the release again first, so a new try uploads only what the last one did not."""
    remote = assets(a.repo, a.tag, run)
    upload, delete = plan(a.files, remote)
    print(f"release: {len(a.files)} built, {len(remote)} published; {len(upload)} to upload, {len(delete)} to delete")
    if a.dry_run: return 0
    for i in range(0, len(upload), BATCH):
        run(["release", "upload", a.tag, *upload[i:i + BATCH], "--clobber", "--repo", a.repo])
    ids = {name: aid for aid, name, _ in remote}
    for n in delete: run(["api", "-X", "DELETE", f"repos/{a.repo}/releases/assets/{ids[n]}"])
    return 0


if __name__ == "__main__":
    try: sys.exit(main())
    except subprocess.CalledProcessError as e:
        print((e.stderr or str(e)).strip()[:500]); sys.exit(1)
