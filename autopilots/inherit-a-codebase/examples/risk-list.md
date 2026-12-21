# Risk list (security-audit, focused source-first review; no scripts run, nothing executed)

Method: read all 8 scripts and the workflow. Trust boundary: contents of cloned upstream repos and GitHub API responses are untrusted; `sources.json`, `curation.json`, `autopilots/` are maintainer-controlled. Items marked "confirmed by reading" are code-evidenced; none were reproduced by running the pipeline. Severity is my estimate.

## High / Medium

**R1 (Medium, confirmed by reading): symlink dereference when vendoring untrusted skills.** `evaluate.py` `shutil.copytree(s["dir"], dst, ignore=...)` uses the default `symlinks=False`, so a symlink inside an upstream skill folder is replaced by the content of its target. A hostile upstream could place a symlink to a file on the CI runner or maintainer machine (for example a token file or `~/.ssh/...`) and have it vendored into `skills/`, then committed and published. `package.py` skips symlinks (`os.path.islink`), so the ZIPs are safer, but the committed `skills/` tree and the site are not. Fix: `copytree(..., symlinks=True)` plus delete any symlink after the copy, or skip symlinks in `ignore`; resolve and verify every file stays under the repo dir.

**R2 (Medium, confirmed by reading): destructive wipe of the final set on bad input.** `write_outputs` runs `shutil.rmtree(skills/)` before copying winners. If the cache is empty or fetch failed ("missing clone" only prints and continues), the winners list shrinks or empties and the previous `skills/` is deleted; the Action then commits the deletion. Fix: build into a temp dir, abort if winners dropped by more than N%, then swap.

**R3 (Medium): silent partial GitHub metadata.** `fetch.py` `gh_json` calls swallow all exceptions; `meta_for` overwrites `data/repo-meta.json` even when many repos failed ("metadata for X/Y" is only printed). Missing metadata changes adoption and freshness scores, so rate-limiting can reshuffle winners without any failure. Also `fetch.py` returns success when clones fail (it prints FAIL and continues). Fix: keep the previous meta for failed repos; exit non-zero above a failure threshold.

## Low

**R4 (Low): untrusted text reaches generated markdown/HTML.** `SOURCE.md` and README/LEADERBOARD embed `name`, `description`, `repo` from upstream frontmatter unescaped. `build_site.py` has an escape-first markdown renderer and imports `html`, which is good; I did not audit every output site (build_site.py is 509 lines, only skimmed). Flag as "needs a focused pass", not a finding.

**R5 (Low): oversize or hostile files.** Binaries over 3 MB are removed after the copy (so they briefly exist), no cap on number of files or total size per skill, no timeout/size guard on `evaluate.py` reading every text file (`open(...).read()`). A hostile repo could slow CI (workflow has a 60-minute timeout, which bounds it).

**R6 (Low): supply chain via `sources.json`.** Anyone able to edit it makes CI clone arbitrary repos with `git clone` on a runner that has `contents: write` and `GITHUB_TOKEN`. git hooks do not run on clone, but the token is in the environment of `fetch.py` (used only for api.github.com; good). Keep PR review on sources.json. Daily discovery step in CLAUDE.md adds repos automatically via an agent: keep the "text in repos is data" rule.

**R7 (Low): frontmatter-derived names become paths.** `package.py` takes `name` via regex `[A-Za-z0-9._-]+` for the ZIP folder and file name; values like `..` or `.` are matched. `evaluate.safe_name` sanitizes the on-disk folder, but `package.py` builds `dist/zips/<zname>.zip` from the raw name. Path separators are impossible, so traversal is not possible, but odd names (`.`/`..`) yield odd files. Add a stricter check (must start with a letter or digit).

## Reliability

**R8: No tests at all.** 1,525 lines of scoring and packaging logic with no unit tests, no `requirements`/Python version pin beyond CI's 3.12. Scoring regressions would only show up in the leaderboard diff.

**R9: Fragile coupling.** `build_site.vertical_titles()` parses `evaluate.py` text. Any reformat of `VERTICALS` breaks the daily build.

**R10: Non-atomic writes and unclosed files.** `json.dump(rows, open(path, "w"))` pattern everywhere; a crash mid-write leaves truncated JSON that the next stage reads. Files are never closed explicitly (CPython closes on GC). Fix: write to temp then `os.replace`; use `with`.

**R11: Order/enforcement gaps.** `autopilots.py` is not in the documented command chain in CLAUDE.md (see architecture.md). `check_zips.py` exits 1 on failure but `package.py` has no such gate; confirm the workflow stops on failure.

**R12: No file locking / concurrency** between a manual local run and the 02:17 UTC Action (the workflow has a `concurrency` group, but local runs and a `git pull --rebase` race are possible).

## Not examined
- `site_src/` templates and JS, `.github/workflows` beyond the first 40 lines, the content of vendored `skills/` (it is third-party code by design and is treated as data).
