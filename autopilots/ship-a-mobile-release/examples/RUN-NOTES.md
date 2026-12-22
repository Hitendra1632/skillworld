# RUN-NOTES: ship-a-mobile-release

A made-up example, written by hand to the autopilot's steps; the skills themselves were not run end to end.

## Tested
- local-checks-and-build: `node --test` in project/ exit 0; report has the 'Store build not run:' line. Pass.
- notes-match-changes: each of the 4 commit hashes from `git log v1.3.0..HEAD` (throwaway repo) appears once in release-notes.md. Pass. The repo is not shipped, so this cannot be rerun from examples/.
- screenshot-sizes: PNG headers read for all 3 files, sizes match the table; missing captures have 'Capture needed' rows. Pass for the placeholders (flat colour, not app captures; no real export was made).
- listing-within-limits: every field counted by script, at or under its limit. Pass.
- workflow-parses: PyYAML parses it with name, on (read as True) and jobs. Pass.
- no-secrets: grep found nothing. Pass.
- nothing-sent-without-yes: report says build not run and submission not done. Pass.

## Not tested here
EAS workflow validation, a real build, TestFlight or Play submission (need accounts); the screenshot editor (needs package installs).
