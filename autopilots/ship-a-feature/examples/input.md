# Inputs (MADE UP for this example run)

Autopilot: ship-a-feature. Input `feature_request`:

> Add a --json output flag to a small CLI.

Input `project_path`:

> `project/` (a local folder, no .git)

Input `test_command` (optional):

> `python3 -m unittest discover -s tests -t .`

Codebase: `project/` (a tiny invented task-list CLI called taskbox, Python 3 stdlib only, created for this run). Baseline state before the feature: `taskbox list --file tasks.json` prints `[x] 1 write spec` lines; one passing test (see `project/` git-less baseline described in plan.md).

## Assumptions (plausible answers to interactive questions)
- to-spec says "do NOT interview" and wants a published issue-tracker issue. No tracker exists here, so the spec was saved to spec.md instead; "seams" were assumed approved: the single seam is `main(argv, out)`.
- writing-plans says to save under docs/superpowers/plans/ and to hand over to superpowers skills; plan saved to plan.md instead. No commits made (instruction), so plan "commit" steps are listed but not executed.
- Test runner: stdlib unittest via `python3 -m unittest discover -s tests -t .`.
- Checkpoints after spec and plan: "checkpoint reached; approved in this example".
- Stakeholder answers assumed: JSON should be a pretty-less single-line array of task objects with the same fields as the input file; empty list prints `[]`.

## Note on the example project
`project/` already contains the finished --json feature and its tests (post-feature state). The red run (tdd-red-run.txt) was made by stripping the feature from a scratch copy, so TDD was only partly met. A real run starts from a project without the feature.
