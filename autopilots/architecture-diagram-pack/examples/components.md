Part covered, as given by the person: /Users/hitendrakumar/Documents/skillworld/scripts (the pipeline scripts). Read by grep for the file names each script opens or writes; the scripts were not run. Not read: the bodies of scoring and rendering logic, tests/, site_src/.

## Components

| Name (as in the code) | File | Role |
|---|---|---|
| fetch.py | scripts/fetch.py | Clones or updates every source repo and writes repo metadata |
| evaluate.py | scripts/evaluate.py | Scores every SKILL.md, picks winners, vendors them into skills/ |
| cards.py | scripts/cards.py | Writes a plain-English CARD.md for each winner |
| package.py | scripts/package.py | Builds one ZIP per winner |
| autopilots.py | scripts/autopilots.py | Validates each autopilot and builds its package |
| scout_index.py | scripts/scout_index.py | Builds the Scout index from cards, ZIPs, skills and autopilots |
| build_site.py | scripts/build_site.py | Builds the static website |

## Calls (the daily run order, from .github/workflows/daily-update.yml)

1. fetch.py then evaluate.py (the workflow runs them in this order; the scripts do not call each other)
2. evaluate.py then cards.py, package.py, autopilots.py, scout_index.py, build_site.py (same workflow, same order)

## Data moved (verified by grep in scripts/)

- sources.json read by fetch.py (scripts/fetch.py:64) and by evaluate.py (scripts/evaluate.py:270)
- data/repo-meta.json written by fetch.py (scripts/fetch.py:72)
- curation.json read by evaluate.py (scripts/evaluate.py:320)
- data/skills.json written by evaluate.py (scripts/evaluate.py:423); read by cards.py (scripts/cards.py:22), package.py (scripts/package.py:111), autopilots.py (scripts/autopilots.py:307), scout_index.py (scripts/scout_index.py:35)
- data/cards.json written by cards.py (scripts/cards.py:67); read by autopilots.py (scripts/autopilots.py:308) and scout_index.py (scripts/scout_index.py:33)
- data/downloads.json written by package.py (scripts/package.py:143); read by autopilots.py (scripts/autopilots.py:309) and scout_index.py (scripts/scout_index.py:34)
- data/autopilots.json written by autopilots.py (scripts/autopilots.py:407); read by scout_index.py (scripts/scout_index.py:36)
- data/scout.json written by scout_index.py (scripts/scout_index.py:76)

## [to confirm]

- What build_site.py reads and writes beyond its docstring (not opened past the first lines).
- The workflow's order was taken from .github/workflows/daily-update.yml, which was read; whether a human also runs the scripts in another order is not known.
