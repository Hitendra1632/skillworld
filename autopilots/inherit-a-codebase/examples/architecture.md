# Architecture: skillworld pipeline (`scripts/`)

(documentation-and-adrs: capture the why and the existing conventions. No ADR dir exists in this repo, so the decisions below are listed inline as reconstructed ADRs, marked "inferred".)

Checkpoint reached; approved in this example.

## What it does
Daily batch pipeline: pull Agent Skill repos, score every SKILL.md, keep one winner per job, vendor winners into `skills/`, zip them, and publish a static website and autopilot bundles. Stdlib-only Python 3; no tests, no package manifest.

## Size
| File | Lines | Role |
|---|---|---|
| fetch.py | 76 | git clone/update each repo in sources.json; GitHub metadata to data/repo-meta.json |
| evaluate.py | 472 | classify into verticals, score (METHODOLOGY.md), cluster duplicates, pick winners, vendor into skills/, write LEADERBOARD/README/CHANGELOG/data/*.json |
| cards.py | 94 | plain-English cards (data/cards.json); writes CARD.md per skill; `--check` lists stale cards |
| package.py | 100 | one uploadable ZIP per winner (<=9 MB) -> dist/zips, data/downloads.json |
| check_zips.py | 22 | validates ZIP layout |
| packs.py | 55 | role-based starter packs from packs.json -> dist/packs, data/packs.json |
| autopilots.py | 197 | validates autopilots/*/autopilot.json against the final set, builds conductor SKILL.md/README and bundles, data/autopilots.json |
| build_site.py | 509 | static site into site/ from site_src/ and the data files |

## Data flow (files are the interfaces)
```
sources.json -> fetch.py -> .cache/<owner>__<repo>/ + data/repo-meta.json
curation.json ------------\
.cache + repo-meta -> evaluate.py -> skills/<vertical>/<skill>/ , data/skills.json, repos.json,
                                     LEADERBOARD.md, README.md, CHANGELOG.md
skills.json -> cards.py --build -> data/cards.json, skills/*/CARD.md
skills.json -> package.py -> dist/zips/*.zip + data/downloads.json -> check_zips.py
packs.json + cards + downloads -> packs.py -> dist/packs + data/packs.json
autopilots/*/autopilot.json + skills.json + downloads -> autopilots.py -> autopilots/*/SKILL.md, dist/autopilots, data/autopilots.json
all data/*.json + site_src -> build_site.py -> site/
```
Order (CLAUDE.md, daily-update.yml): fetch -> evaluate -> cards -> package -> check_zips -> packs -> build_site. NOTE: `autopilots.py` is in the module docstring but not in the CLAUDE.md daily-routine command line; confirm the workflow runs it (it must run before build_site).

## Key conventions
- Every script derives `ROOT` from its own location; run from anywhere.
- JSON files in `data/` are the contract between scripts; there is no schema for them.
- Deterministic builds: ZIP entries use fixed timestamp (2020-01-01).
- Winner identity = `name` from SKILL.md frontmatter; folder = `skills/<vertical>/<safe-name>`; `local_path` is stored in skills.json.
- Human control lives in `curation.json` (exclude/pin/recategorize) and `packs.json`, `autopilots/*/autopilot.json`.

## Reconstructed decisions (inferred)
1. Vendor winners into git (about 120 MB) rather than fetch at build time: reproducible, but large repo.
2. Rule-based scoring with regex verticals (evaluate.py `VERTICALS`, first match wins) rather than ML: transparent but brittle.
3. Stdlib only, no deps: easy CI, no lockfile to maintain.
4. Generated files are committed (skills/, site/, data/, dist?): the daily Action commits them.

## Oddities worth knowing
- `build_site.vertical_titles()` parses `evaluate.py` source text with `ast.literal_eval` to read VERTICALS. Renaming or reformatting that list breaks the site build.
- `evaluate.py` is both scoring engine and file writer (vendoring, README, CHANGELOG): the largest unit of coupling.
