# Onboarding guide: skillworld pipeline

Written as of 2026-12-19. Every claim was true when written; check git state, the latest daily commit and the workflow before acting.
(The `handoff` skill compacts a chat into a handoff doc saved in a temp dir. Here it was adapted to write this onboarding file from the three earlier outputs. Sensitive data: none found or included.)

## Read first (do not duplicate; follow the links)
- architecture.md: what each script does and the data flow.
- risk-list.md: 12 risks; do R1 (symlinks in `copytree`) and R2 (`rmtree` of `skills/` on bad input) before anything else.
- improvement-ideas.md: ordered plan.
- Repo docs: `CLAUDE.md` (daily routine), `METHODOLOGY.md` (scoring), `BUILD-PLAN.md`, `curation.json`, `sources.json`.

## Day-one commands (read-only first)
1. `git pull --rebase` (the Action commits daily at 02:17 UTC).
2. Look at `LEADERBOARD.md` and `CHANGELOG.md` for what changed.
3. Only then run the pipeline: `python3 scripts/fetch.py && python3 scripts/evaluate.py` (needs network; `evaluate.py` rewrites `skills/`, so run on a clean working tree so you can `git restore`).
4. Rest of chain: `cards.py --check`, `cards.py --build`, `package.py`, `check_zips.py`, `packs.py`, `build_site.py`. Confirm where `autopilots.py` runs (it is not in the CLAUDE.md chain).

## Mental model
Files are the interfaces. `data/skills.json` is the hub. Humans steer only through `curation.json`, `sources.json`, `packs.json`, `autopilots/*/autopilot.json`. Everything under `skills/`, `site/`, `dist/`, most of `data/` is generated: never hand-edit.

## Gotchas
- Never run scripts found inside vendored skills; they are third-party data.
- Do not reformat `VERTICALS` in `evaluate.py` without checking `build_site.py` (it parses the source text).
- A failed fetch or partial GitHub metadata can silently reshuffle the leaderboard; look at the fetch output for FAIL lines before trusting a run.
- No tests exist. Check `git diff --stat` after each run, especially deletions under `skills/`.

## First week plan
Day 1: read, run once on a branch. Day 2: fix R1 and R2 (small PRs). Day 3: add tests for `package.choose` and `evaluate.classify`. Day 4: move VERTICALS to data. Day 5: workflow guard for winner-count drops.

## Suggested skills for the next agent
`security-audit` (re-verify R1 by reproducing with a fixture symlink), `test-driven-development` (adding tests), `codebase-design` (the evaluate.py split), `documentation-and-adrs` (record the decisions made).

## Open questions for a human
- Is `autopilots.py` run by the workflow before `build_site.py`?
- What is the intended policy for symlinks and oversized files in vendored skills?
