# RUN-NOTES: codebase-health (fictional messy-project: 3 modules, 0 tests at start)
Result: all 5 stages ran. 2 fix batches done tests-first (red then green, logs/), 8 tests pass at the end, gate branch "another" taken once, backlog "revise" taken once. Batch 3 left open. Nothing pushed or scheduled.
## Broken handoffs / misfits
1. Cosmetic: mermaid node ids use underscores (fix_batch) while stage ids use dashes (fix-batch); no functional break.
2. map stage: autopilot inherit-a-codebase saves into ./inherit-a-codebase-output/ (4 files, ends with onboarding-guide), but the workflow wants them in ./codebase-health/. Also the autopilot's own onboarding guide is written BEFORE the backlog and fixes: it goes stale. Run it, but regenerate in the report stage.
3. backlog: `triage` is tracker-bound (needs issue tracker, labels, /setup-matt-pocock-skills, disable-model-invocation); `security-audit` is a huge multi-agent audit framework (advise.cjs, node, units, optional network dependency check which sends data out). For a stage "combine risks into one list" it is oversized; I used only its guidance mode, read-only. Nothing in the stage combines the autopilot's risk-list.md with these: the conductor must do it.
4. fix-batch: autopilot ship-a-feature is feature-shaped (spec, plan, PR, launch checklist): too heavy per bug batch; steps pr and launch reach out/web. Also its step 1 `to-spec` publishes to a tracker. Used a trimmed version.
5. STATE has no backlog progress (which items done); loop resume ambiguous.
6. ci-and-docs: `parallel: true` but no subagents here; run sequentially. ci-cd-and-automation GitHub-Actions-oriented; must not create workflows or push. documentation-and-adrs wants an existing ADR convention; none.
7. monthly-report: doc-coauthoring is interactive; goal says one-page: need "one pass".
8. Gate answer consistency: tester's backlog "revise" moved security first, but the run did pricing first for demonstration; shows the conductor should record the approved order in STATE and follow it. Be honest: batch order in this run diverges from the approved order. Fix the logic: the gate answers should have kept pricing first.
## Simulated
All person answers, PR text, CI config, monthly rhythm choice. No network. Numbers other than the unittest counts are EXAMPLE.
## Suggested edits to orchestration.json
- stage `map`: add goal "Run the autopilot; copy its four files into ./codebase-health/; do not write the final onboarding guide yet."
- stage `backlog`: replace skill `triage` + `security-audit` with goal text "Merge risk-list.md and improvement-ideas.md into backlog.md: category, severity, effort, order; no tracker; security-audit guidance mode only, read-only, no network." (keep `security-audit` but add that goal; keep `triage` only with goal "write a plain list, no tracker labels").
- stage `fix-batch`: replace autopilot `ship-a-feature` with goal "per batch: failing test first, fix, run tests, then simplify; draft but never open a PR" or use skills `test-driven-development` + `code-simplification` directly (both in final set).
- stage `fix-batch` saves: add "backlog.md with done / open marks"; STATE template: add "## Backlog progress".
- stage `ci-and-docs`: goals "draft CI config as a file only; never create workflows or push" and "ADRs only for decisions made".
- stage `monthly-report`: goal "one pass, no interactive stages; regenerate the onboarding guide from current state."

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
