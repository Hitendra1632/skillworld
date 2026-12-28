# How skills are scored

Every `SKILL.md` found in a tracked repo gets a score out of **100** from six parts. The same code runs every day ([`scripts/evaluate.py`](scripts/evaluate.py)), so scores move as repos change.

| Part | Points | What it measures | How |
|---|--:|---|---|
| **Adoption** | 25 | Do people actually use it? | Repo stars, log-scaled (100 stars ≈ 0, 350k ≈ full). Discounted for huge packs (a skill that is one of 1,000 doesn't get its repo's full credit) and halved for aggregators that copy other repos. |
| **Freshness** | 10 | Is it maintained? | Days since the repo's last push: full marks within 2 weeks, zero after a year. |
| **Spec compliance** | 15 | Will an agent load and trigger it correctly? | Has `name` and `description` frontmatter; name is lowercase-hyphenated, matches its folder and is ≤64 chars; description is 40–1024 chars and says **when** to use it ("Use when…"). |
| **Instruction quality** | 30 | Will it actually change what the agent does? | Right length (not a stub, not a wall); headings; numbered steps or checklists; examples or code; a verification / "done when" / anti-pattern section; progressive disclosure (references/ scripts/ assets/). Penalties for a 500+ line SKILL.md with no reference files, and for skills welded to one framework's own binaries (they break when copied out). |
| **Safety** | 15 | Is it safe to install? | Starts at 15. Deductions for piping downloads into a shell, `rm -rf` on home/root, sudo, prompt-injection phrasing, hard-coded credentials, hidden base64-to-shell, turning off permission prompts, reading credential files, offensive-security content, and no clear license. Skills under 10 can't enter the final set. |
| **Curation** | 5 | Do trusted humans recommend it? | Featured in the source lists (5), in editorial "best skills" round-ups (4), found by search (2). |

## From score to final set

1. **Dedupe exact copies.** Identical skill bodies are credited to the original repo, never the aggregator that copied them.
2. **Classify** each skill into one of 20 verticals using keyword matching on its name, path and description.
3. **Cluster** skills that do the same job: same normalised name, or strongly overlapping descriptions in the same vertical.
4. **Pick one winner per cluster:** the top scorer, if it scores ≥ 72 and has safety ≥ 10.
5. **Cap per vertical** (40 engineering, 35 design, 26 marketing, 26 data, 20 for the rest, 6–12 for small verticals) so the final set stays installable.
6. **Apply the review layer** ([`curation.json`](curation.json)):
   - `vertical` fixes a wrong category
   - `exclude` removes skills that only work inside their own framework
   - `boost` adds up to +5 for proven real-world usefulness
   - `pin` keeps an essential skill in the final set even past the cap (it still has to pass the safety bar)

Every vendored skill carries a `SOURCE.md` with its full scorecard and the alternatives it beat.

## Repo scoring

`data/repos.json` ranks the source repos by the mean score of their top 10 skills, and counts how many of their skills made the final set.

## Known limits

- Adoption is repo-level; GitHub doesn't expose per-skill installs.
- Quality is measured from structure, not from running the skill. A beautifully structured skill can still give bad advice, which is why the review layer exists.
- Keyword classification misfiles some skills; fixes go in `curation.json`.

## Daily pipeline

A source in `sources.json` may list `only_skills` (names from SKILL.md). Only those skills are taken from that repo, so new upstream skills never arrive unreviewed. `exclude_skills` and `exclude_paths` still apply.

`scripts/fetch.py` pulls every repo in `sources.json` and refreshes stars, license and last-push data, then `scripts/evaluate.py` rebuilds everything. A GitHub Action runs both every day at 02:17 UTC and commits any change, with `CHANGELOG.md` noting which skills entered or left the final set. A separate daily review pass looks for new repos worth tracking and updates `sources.json` and `curation.json`.

When a category is full and two skills have the same score, the one an autopilot uses keeps its place, then last run's winner, then the first by name. A higher score still wins over both.

A run log (`events.jsonl`) is written only on the person's computer. It holds step names, statuses and file names, never file contents, keys or answers. It is not part of scoring.
