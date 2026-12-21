# RUN-NOTES: pr-review-and-cleanup

Ran all 3 steps on a tiny invented project (examples/project) with a diff file. Tests were really run before, red, and after.

## Issues
- code-review-and-quality is long (five axes, dependency upgrades, etc.). It writes a checklist, not a file, so `how` asks for review.md with severity labels (Critical / Required / Suggestion / Nit).
- code-simplification must keep behaviour identical and must not touch unrelated code; I added "apply only approved items" to `how` and a checkpoint on the review.
- The review found a real bug (boundary). Simplification skill alone would have missed it, so review must come first, and the Required fix needs a test first (cleanup step handles that).
- pr skill gives a template with Summary / Evidence / Merge Danger; no git or gh commands are needed. `how` says do not open a PR.
- No `git diff` was available inside examples, so the change is a plain diff file; real use reads the current branch.
- Engineer-level skills: audience developer only.

## Simulated
Nothing. All code and the ticket are invented.

## Autopilot changes made
- Checkpoint on review.md; cleanup step applies only approved items.
- Added `how` to all steps; the PR step must not publish or open a PR.
