# RUN-NOTES: bug-to-fix-with-tests

Ran all 3 steps on a tiny invented project (examples/project). Tests were really run: red (2 failures) then green (5 OK); output saved in red-run.txt and green-run.txt.

## Issues
- systematic-debugging says "no fixes before root cause" and has 4 phases; fine, but it has no output file. Needed a `how` telling it to write root-cause.md and stop for approval.
- test-driven-development says "write code first? delete it"; fine for a bug fix. It has no output file either, so fix-notes.md records the red and green runs.
- verification-before-completion needs the tests run again in the same step; the `how` says so and asks for a table.
- Interactive risk: the other TDD skill (`tdd`) asks the person to approve test "seams" first, so it is a fallback only, with a note.
- A non-engineer should not use this autopilot (engineer-level skills); audience is developer.

## Simulated
Nothing simulated. The project is invented (a bill splitter); no real people or numbers.

## Autopilot changes made
- Checkpoint on root-cause.md before any code changes.
- `how` added to all three steps; code edits happen in the project folder, notes go to the output folder.
- Added `project_location` input.
