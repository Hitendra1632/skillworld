# Improvement ideas (codebase-design vocabulary: deep modules, seams, locality, leverage)

Input used: architecture.md (plus risk-list.md for context). Note: the codebase-design skill takes only architecture.md in the autopilot; the best ideas below reuse risk-list.md findings, which the autopilot does not hand to this step (see RUN-NOTES).

## 1. Extract a deep "SkillStore" module from evaluate.py (highest leverage)
Today `evaluate.py` (472 lines) scores, clusters, copies files, renders README/CHANGELOG/LEADERBOARD and writes JSON. Interface is "run the script" and the knowledge is spread across `write_outputs`. Proposed module: `final_set.py` with a small interface `vendor(winners, dest)` that owns copying, symlink policy, size caps, SOURCE.md and the safe swap. Benefits: locality (R1, R2, R5 get fixed once, in one place) and a seam where tests can substitute a temp dir.

## 2. Make `data/skills.json` a typed shared record (a seam, not a convention)
Every script reads dict keys like `status`, `local_path`, `risk_flags` by string. One small `load_skills()` / `winners()` helper (already duplicated: `cards.winners`, `packs.sk`, `package` list comprehension) in a `common.py` would remove three copies of `J = lambda p: json.load(open(...))` and give one place for atomic writes (R10).

## 3. Replace source-text parsing with data
Move `VERTICALS` into `data/verticals.json` (or a module both `evaluate.py` and `build_site.py` import). Removes the `ast.literal_eval` hack (R9). Small change, big robustness win.

## 4. Add the first tests at the existing seams (cheap, no refactor required)
- `package.choose()` (size trimming), `evaluate.classify()`, `evaluate.score_skill()` with fixture SKILL.md strings, `autopilots.validate()`. These are pure functions already; ten tests would cover the riskiest logic.
- One golden test: tiny fake `.cache` with 3 skills -> expected winners.

## 5. Guard rails on the daily run
Fail the workflow if winners drop more than 10% versus the previous skills.json (R2), or if repo metadata failures exceed a threshold (R3). A 15-line check script in the workflow, not a redesign.

## 6. Keep it simple: what NOT to do
Do not introduce a framework or a database; the file-based pipeline is a good fit and stays reviewable in git diffs. Do not split every script into packages. Prefer deepening `evaluate.py` into 2 modules (scoring, vendoring) over many shallow ones.

## Suggested order
R1 fix (symlinks), R2 guard, idea 3, idea 4, then idea 1.
