#!/usr/bin/env python3
"""Clone or update every source repo in sources.json and refresh its GitHub metadata.

Writes data/repo-meta.json (stars, license, last push, default branch).
Usage: python3 scripts/fetch.py [--cache .cache]
"""
import argparse, json, os, subprocess, sys, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def gh_json(url):
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json", "User-Agent": "skillworld"})
    tok = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if tok:
        req.add_header("Authorization", f"Bearer {tok}")
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def meta_for(repos):
    out = {}
    for r in repos:
        try:
            j = gh_json(f"https://api.github.com/repos/{r}")
            out[r.lower()] = j
            continue
        except Exception:
            pass
    missing = [r for r in repos if r.lower() not in out]
    for i in range(0, len(missing), 8):  # fallback: search API takes several repos at once
        q = "+".join("repo:" + r for r in missing[i:i + 8])
        try:
            for j in gh_json(f"https://api.github.com/search/repositories?per_page=20&q={q}")["items"]:
                out[j["full_name"].lower()] = j
        except Exception as e:
            print("meta lookup failed:", e, file=sys.stderr)
    try:  # last good rows, so a rate limit never ranks a repo as if it had no stars
        prev = {x["repo"].lower(): x for x in json.load(open(os.path.join(ROOT, "data", "repo-meta.json")))}
    except (OSError, ValueError):
        prev = {}
    rows = []
    for r in repos:
        j = out.get(r.lower())
        if not j:
            old = prev.get(r.lower())
            if old:
                print("using previous metadata for", r, file=sys.stderr); rows.append(old)
            else:
                print("no metadata for", r, file=sys.stderr)
            continue
        rows.append(dict(repo=j["full_name"], stars=j["stargazers_count"], license=(j.get("license") or {}).get("spdx_id"),
                         pushed=j["pushed_at"], branch=j["default_branch"], desc=j.get("description"), archived=j.get("archived", False)))
    return rows

def sync(repo, cache):
    d = os.path.join(cache, repo.replace("/", "__"))
    url = f"https://github.com/{repo}.git"
    if os.path.isdir(os.path.join(d, ".git")):
        cmds = [["git", "-C", d, "fetch", "-q", "--depth", "1", "origin"], ["git", "-C", d, "reset", "-q", "--hard", "FETCH_HEAD"]]
    else:
        cmds = [["git", "clone", "-q", "--depth", "1", "--filter=blob:limit=8m", url, d]]
    # git gives up on a stalled download itself: killing it on timeout leaves git-remote-https holding the pipes, and run() then waits for ever
    env = dict(os.environ, GIT_TERMINAL_PROMPT="0", GIT_HTTP_LOW_SPEED_LIMIT="1000", GIT_HTTP_LOW_SPEED_TIME="60")
    for c in cmds:
        r = subprocess.run(c, capture_output=True, text=True, timeout=600, env=env)
        if r.returncode:
            print(f"git failed for {repo}: {r.stderr.strip()[:200]}", file=sys.stderr)
            return False
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--cache", default=os.path.join(ROOT, ".cache"))
    args = ap.parse_args()
    os.makedirs(args.cache, exist_ok=True)
    sources = json.load(open(os.path.join(ROOT, "sources.json")))["sources"]
    repos = [s["repo"] for s in sources]
    for s in sources:
        if s.get("kind") not in ("excluded", "no-skills"):
            ok = sync(s["repo"], args.cache)
            print(("ok  " if ok else "FAIL"), s["repo"])
    rows = meta_for(repos)
    if len(rows) < 0.9 * len(repos):  # stop the run: scoring on partial data drops good skills
        sys.exit(f"only {len(rows)}/{len(repos)} repos have metadata (rate limit? set GITHUB_TOKEN); not writing")
    os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
    json.dump(rows, open(os.path.join(ROOT, "data", "repo-meta.json"), "w"), indent=1)
    print(f"metadata for {len(rows)}/{len(repos)} repos")

if __name__ == "__main__":
    main()
