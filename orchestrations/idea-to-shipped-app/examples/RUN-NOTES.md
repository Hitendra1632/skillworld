# RUN-NOTES: idea-to-shipped-app (tester played conductor, Python CLI "pantry")
Result: all 6 stages ran, 2 slices built tests-first (red then green, logs/), 5 tests pass, the slice gate branch "another" taken once. Nothing published or pushed.
## Broken handoffs / misfits
1. spec stage: `to-spec` says publish to an issue tracker and apply a label, and tells you to run /setup-matt-pocock-skills; it is also disable-model-invocation. Workflow says save spec.md. Needs a "save to file, do not publish" goal. `idea-refine` is interactive (AskUserQuestion, wants to write docs/ideas/*.md): outputs landed elsewhere; I condensed its one-pager into spec.md.
2. slice stage: autopilot ship-a-feature starts with its own `to-spec` + plan, duplicating stage 1 spec. It also saves into ./ship-a-feature-output/, not ./idea-to-shipped-app/. Its steps `pr` and `shipping-and-launch` reach other people / are web-oriented: only prepared here (SIMULATED).
3. No place to record the slice backlog, so resume at stage 3 and the "another" loop have no memory of which slice is next. STATE.md template lacks "Slices done / next slice".
4. docs: `doc-coauthoring` is an interactive 3-stage workflow; the autopilot overrides this with "one pass", the workflow stage does not. Conductor should say the same.
5. release: `ci-cd-and-automation` is GitHub Actions oriented (would write .github/workflows): fine as draft, but must not create it in a real repo or push. `shipping-and-launch` mostly web items (N/A).
6. post-release: `triage` is tracker-bound (labels, comments, disable-model-invocation); no tracker, so mapped to a plain list. Real feedback is needed; all items are EXAMPLE.
7. "architecture" stage has no gate, yet architecture decisions are costly; user could not veto.
## Simulated
Person's answers, the release ("released"), post-release feedback, PR body (never opened), CI file (never created). No network used.
## Suggested edits to orchestration.json
- stage `spec`: add `"goal": "Save to spec.md in the output folder; do not publish to any issue tracker; run idea-refine's questions in chat and keep its one-pager inside the spec."`
- stage `slice`: add `"goal": "Plan, test first, implement, review. The spec already exists: start the autopilot at the plan step, and use the saved spec. Do not open a PR or publish; draft the PR text only."` Add `"saves": ["code and tests for this slice", "slice list (done / next)"]`.
- stage `architecture`: add a gate `{"ask":"Approve the architecture?","options":{"approve":"slice","revise":"architecture"}}`.
- stage `docs`: change goal to "README and usage docs, written in one pass from the saved files; skip the interactive stages."
- stage `release`: change goal to "Draft CI config and the release checklist as files only; do not create workflows in a repo, push, tag or publish."
- stage `post-release`: goal "No tracker: write fix-list.md as a plain list; ask the person for real feedback first." Consider replacing `triage` (tracker-bound) with another final-set skill such as `code-review-and-quality`/`investigate`-style skill if one exists in skills/.
- templates/STATE.md: add a "## Slices (done / next)" section for the slice loop.

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
