# Build: Recipes become Autopilots, plus a judge that checks the work and files issues

This build runs in this repo (`Hitendra1632/skillworld`). Read `CLAUDE.md`, `BUILD-PLAN.md`, `BUILD-PLAN-2.md`, `METHODOLOGY.md`, `recipes/schema.json`, two or three `recipes/*/recipe.json` and their `SKILL.md`, `orchestrations/schema.json`, `scripts/recipes.py`, `scripts/recipe_issues.py`, `tests/test_recipes.py`, `.github/ISSUE_TEMPLATE/*` and `site_src/` before you change anything. Keep the repo's existing conventions and voice.

**The idea:** "Skills are tools. Autopilots do the job." An autopilot runs a chain of catalogue skills for one whole job. An independent judge then checks whether the job is really done. When it isn't, a GitHub issue says why, and that's how the autopilot improves. We don't build a general agent engine. Claude Code, Codex and Gemini CLI are the engines. What we own is the tested know-how: which skills, in what order, and what "done" means.

Branding: skillworld stays the free catalogue, and "skills" stays in the name because it's how people find us. Autopilots are the product tier on top. Workflows (`orchestrations/`) stay as the bigger multi-week tier and now chain autopilots.

Work in the order below and commit after each part so a failure doesn't lose everything.

---

## Part 0: Add the new skill repos (owner request, 21 Dec)

The owner asked for these, so you can go past the 5-a-day limit. Skip any that are already in `sources.json`. Use `"found_via": "github-search"` and `"kind": "pack"`. I checked each one on 21 Dec: licence read, SKILL.md files counted, stars from GitHub.

| Repo | Licence | Stars | SKILL.md | What it is |
|---|---|---|---|---|
| `cathrynlavery/diagram-design` | MIT | ~60k | 1 | 54 diagram and chart types as branded HTML/SVG/PNG, plus Mermaid, draw.io and Excalidraw import |
| `heygen-com/hyperframes` | Apache-2.0 | ~111k | 30 | Video from HTML: explainers, launch films, captions, rebuilding an existing video |
| `browser-use/video-use` | MIT | ~32k | 2 | Edit video by conversation; Manim maths animations |
| `Vincentwei1021/video-shotcraft` | Apache-2.0 | ~28k | 1 | Cinematic product videos from a web app with Remotion |
| `zhouxiaoka/autoclip` | MIT | ~25k | 3 | Clip a long video into shorts (needs `uvx autoclip-mcp`) |
| `latent-spaces/brag` | MIT | ~25k | 2 | Turn a project or site into a launch video (uses HyperFrames) |
| `JuneYaooo/rea-video` | Apache-2.0 | ~14k | 1 | Reverse-engineer how a video was made, shot by shot |
| `kajisho5/ffmpeg-skill` | MIT | ~16k | 19 | Local FFmpeg editing: cut, captions, loudness, exports |

Don't add these. Note them in the summary for the owner instead:
- `OpenMontageInc/OpenMontage` is AGPL-3.0.
- `lemomo-ai/lemo-opuscar` has its SKILL.md and docs under CC BY-NC.
- `nexu-io/openmotion` only works with its own hosted service.

Then run the CLAUDE.md daily pipeline (fetch, evaluate, cards, package and so on). In `curation.json`:
- Exclude ffmpeg-skill's repo-internal dev skills (`.claude/skills/defect-reports`, `.claude/skills/concurrent-branches`) and its duplicate root SKILL.md.
- Check that hyperframes' `community/agent-wrapped`, which reads local agent history, asks before reading private files. Exclude it if it doesn't.

Commit as `Daily review 2026-12-21: +8 repos, N curation changes`.

## Part 1: Rename recipes to autopilots, everywhere

- `git mv recipes autopilots`. In each folder, `recipe.json` becomes `autopilot.json`. `recipes/schema.json` and `step_library.json` move with them.
- Scripts: `recipes.py` becomes `autopilots.py` and `recipe_issues.py` becomes `autopilot_issues.py`. Update every caller: `CLAUDE.md`, `.github/workflows/daily-update.yml`, `build_site.py`, `packs.py`, `orchestrations.py`, `scout_index.py`, `usage.py`, `package.py`, `check_zips.py`.
- Data: `data/recipes_review.json` becomes `data/autopilots_review.json`, and so on.
- Workflows: in `orchestration.json`, `"recipe": "<slug>"` becomes `"autopilot": "<slug>"`. Keep reading `"recipe"` as an alias so nothing old breaks.
- Tests: `test_recipes.py` becomes `test_autopilots.py`. Update `test_orchestrations.py` and `test_scout.py`.
- Each autopilot's `SKILL.md`: the trigger name becomes `/autopilot <slug>`, and so does the user-facing wording. Keep "recipe" as an extra trigger phrase for now so existing users aren't broken.
- Site, README, INSTALL.md, USAGE.md, SITE.md, LEADERBOARD.md headings, `paths.json` and `packs.json` labels: change every user-facing "recipe" to "autopilot". Rename the issue templates `recipe-feedback.yml` → `autopilot-feedback.yml` and `request-a-recipe.yml` → `request-an-autopilot.yml`, and update the `recipe-review` label to `autopilot-review`.
- Don't break old links. Old site URLs under `/recipes/...` redirect to `/autopilots/...` (static redirect pages), and old zip names in `dist/` keep a copy or redirect for one release.
- CHANGELOG entry: "Recipes are now Autopilots."
- When you're done, `grep -rni recipe --exclude-dir=.git --exclude-dir=.cache --exclude=CHANGELOG.md` should only find the aliases, redirects and backward-compatibility code.

All tests must pass. Commit as `Rename recipes to autopilots`.

## Part 2: "Done when" for every autopilot

Add `done_when` to `autopilots/schema.json`. It's a required array of 3–8 checks, and each check is objective and checkable: a file exists, a length, a count, no `[to confirm]` left unmarked, a test passes, a number matches the input. Nothing like "looks good". Every check can use `how_to_check` to say which tool or command proves it, for example `ffprobe duration`, `pytest`, `grep`, or opening the file.

Write `done_when` for all 46 autopilots from each one's own steps, outputs and `how` rules. Many of the rules in `how` are already checkable; lift them into checks. `scripts/autopilots.py` validates the checks, and an autopilot without them fails the build.

## Part 3: The judge

Add `autopilots/_judge/SKILL.md`. It's a shared skill that every autopilot's SKILL.md calls as its last step:

- Run it as a **separate subagent** where the runtime supports one (Claude Code: Task/Agent), otherwise as a fresh, clearly separated pass. It's given only the user's goal and inputs, the `done_when` list and the output files. It never sees the worker's reasoning or chat.
- For each check it returns `pass | fail | cant_check` with evidence, meaning what it ran or opened and what it saw. It checks with tools and doesn't guess. `cant_check` counts as a fail, with the reason given.
- Verdict: PASS only if every check passes. On FAIL, the autopilot reruns only the steps that produced the failing outputs, using the judge's notes, at most 2 times.
- Then it asks the user one question: "Is this what you wanted? (yes / no, and why)". A "no" counts as a FAIL even if the judge passed it.
- Write `autopilot-run.json` next to the outputs. It holds the slug and version, the skills used, the verdict per check with evidence, the retries and the user's answer.

Add the same judge step to workflows at each stage gate.

## Part 4: Failure → GitHub issue (opt-in, private by default)

When the final verdict is FAIL:

1. Draft an issue using `.github/ISSUE_TEMPLATE/autopilot-failure.yml`. It includes the autopilot and version, the failing step and skill, each failed check with the judge's evidence, the user's "why" paraphrased, the runtime/model/OS, and a fingerprint `slug:step:check-id`.
2. **Privacy:** the issue must never contain the user's files, content, URLs, file paths, names, numbers or secrets. Paraphrase everything. Show the full draft and file it only after the user says yes. Add the setting `SKILLWORLD_ISSUES=ask|never`, which defaults to `ask`.
3. File it with `gh issue create -R Hitendra1632/skillworld` and the labels `autopilot-failure` and `autopilot:<slug>`. If `gh` isn't there or isn't signed in, print a prefilled new-issue link that uses only template fields, with nothing private in the URL.
4. Dedupe: search open issues for the fingerprint first. If one already exists, add a comment with only the new evidence.
5. Only file on this repo. Never file on third-party skill repos automatically. If the cause looks upstream, say so in the issue and let the owner decide.

## Part 5: Weekly improvement (the owner approves everything)

Add `.github/workflows/autopilot-triage.yml`, which runs weekly and can also be started by hand:

- It groups open `autopilot-failure` issues by fingerprint. For any group with 3 or more reports, it opens a **draft PR** with a proposed fix. That might be tightening a step's `how`, adding a step or fallback, swapping a skill for a better-ranked winner, or fixing an unfair check. The PR links the issues and bumps `version`.
- It never merges anything itself. The owner reviews and merges.
- Write `data/autopilots_health.json` with the reported runs, passes and open failures per autopilot, and show a small "works X of Y reported runs" line on each site card. Only count runs people actually reported. Nothing is collected silently.

## Part 6: New autopilots from today's skills

Once Part 0's winners are in the final set, add these, each with steps, `done_when` and `examples/`. Use the real winner ids after evaluation.

1. `launch-video`: brag + hyperframes. Done when there's an mp4, 30–60s long, at least 1080p, with captions and no placeholder frames.
2. `edit-talking-head-video`: video-use + ffmpeg-skill. Done when the silences are cut, the captions match, loudness is about −14 LUFS and the platform exports exist.
3. `long-video-to-shorts`: autoclip + ffmpeg-skill. Done when there are 3–5 vertical clips, each under 60s, with a hook in the first 3s.
4. `product-demo-video`: video-shotcraft. Done when every shot is a real page capture, at the stated length.
5. `architecture-diagram-pack`: diagram-design. Done when there are system, sequence and data-flow diagrams from the repo, every component name exists in the code and the PNG exports are there.
6. `how-was-this-video-made`: rea-video. Done when there's a shot list with a technique per shot and a remake plan.

Link them into `paths.json` and the `next` links. `tests/test_autopilots.py` must pass.

## Part 7: Site and README

- Put Autopilots first on the site, in category sections. Each card shows the title, what you get, the skills used, the health line and a copy-paste start line (`/autopilot <slug>`).
- README hero: "World's best skills. Updated every day." followed by "Skills are tools. Autopilots do the job." Add a 3-step "How autopilots work": pick one, it runs, a judge checks it, and failures make it better.
- Colours must look good. Use a calm palette with good contrast and dark mode. The owner found the current colours bad.

## Done when

- The full CLAUDE.md pipeline and every test pass.
- The `grep` check in Part 1 is clean, and old recipe URLs redirect.
- Every autopilot has valid `done_when` checks.
- A test run of `/autopilot launch-video` on a small site gives per-check evidence. A forced failure (ask for a 5s video) produces an issue draft with no private data in it. **Show me the draft and don't file it.**
- The triage workflow runs in dry-run against fake issues and opens no real PRs.
- Push to `main` and print a 5-line summary: repos added, skills in and out, autopilots added, anything that needs my decision.
