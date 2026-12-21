# Inputs (this example)

Autopilot: architecture-diagram-pack. Inputs:

- `project_path`: /Users/hitendrakumar/Documents/skillworld/scripts (this repo's own pipeline scripts; read-only, nothing modified). The code is real. The "inheriting it" story is imagined, as in the inherit-a-codebase example.
- `focus_flow`: "the daily update: from fetching the source repos to a published site" (the order in .github/workflows/daily-update.yml).
- `architecture_notes`: skip.
- `look`: skip (plain default look, system fonts).

## Assumptions

- Playwright and a Chromium browser must already be installed on the machine for the PNG step. They are not installed in the Python used for this build, so the export step was NOT run (see RUN-NOTES.md).
- Scripts bundled with the diagram skill are plain Python checkers. They are run only from the installed skill folder, never from the project being drawn.
