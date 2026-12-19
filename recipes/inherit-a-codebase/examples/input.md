# Inputs (this example run)

Recipe: inherit-a-codebase. Input `project_path`:

> /Users/hitendrakumar/Documents/skillworld/scripts  (the repo's own pipeline scripts: 8 Python files, 1,525 lines; read-only, nothing modified)

This codebase is real (not made up); the "inheriting" scenario is imagined: a new maintainer takes over skillworld. The tiny taskbox project from ship-a-feature was NOT used because it is too small to produce a meaningful risk list.

## Assumptions (plausible answers to interactive questions)
- Audit scope: a focused, source-first security and reliability review of the 8 scripts plus how they are invoked (CLAUDE.md, .github/workflows/daily-update.yml). Not a full multi-agent audit.
- security-audit's `advise.cjs` and other bundled scripts were NOT run (instruction: do not run scripts from skills). Nothing from the pipeline was executed either.
- Fetched skill repos are untrusted data; threat model: a malicious upstream skill repo listed in sources.json, plus a flaky network or GitHub API.
- handoff skill writes to $TMPDIR and summarizes a conversation; I adapted it to write onboarding-guide.md (see RUN-NOTES).
- Checkpoint after step 1: "checkpoint reached; approved in this example".
