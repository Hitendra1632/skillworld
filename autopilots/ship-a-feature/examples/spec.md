# Spec: `--json` output flag for taskbox

(to-spec template; saved locally instead of published to an issue tracker. Label `ready-for-agent` would be applied there.)

Checkpoint reached; approved in this example.

## Problem Statement
As someone scripting around taskbox, I can only get human-formatted lines like `[x] 1 write spec`, which I have to parse with fragile regexes.

## Solution
`taskbox list --file tasks.json --json` prints the tasks as machine-readable JSON on stdout. Without the flag, output is exactly as today.

## User Stories
1. As a script author, I want `--json` on `list`, so that I can pipe output into `jq` without regexes.
2. As a script author, I want the JSON to contain id, title and done for every task, so that I need no second lookup.
3. As a script author, I want `done` to be a real boolean, so that I do not compare strings.
4. As a script author, I want an empty task file to print `[]`, so that my parser never sees an empty string.
5. As an existing user, I want output without the flag unchanged, so that nothing I rely on breaks.
6. As a script author, I want the task order preserved, so that results are deterministic.
7. As a script author, I want non-ASCII titles kept readable (not `\u` escapes), so that output is usable by people too.
8. As a script author, I want the exit code 0 on success and the same error behavior as before on a missing file, so that error handling stays predictable.
9. As a script author, I want JSON output to be exactly one document ending in a newline, so that line-oriented tools work.
10. As a maintainer, I want `--json` documented in `--help`, so that it is discoverable.

## Implementation Decisions
- Add an optional boolean flag `--json` to the argument parser in the CLI module.
- Introduce one formatter for JSON next to the existing text formatter; `main` picks one by the flag.
- JSON is the task list serialized as-is: array of objects with `id`, `title`, `done`.
- `ensure_ascii=False`; compact separators not required; single newline at end.

## Testing Decisions
- Test external behavior only, through the one seam `main(argv, out)`; capture output in a StringIO.
- Cases: text output unchanged; JSON content equals input; empty list gives `[]`; non-ASCII title; flag appears in `--help`.
- Prior art: existing `TextOutputTests` in `tests/test_cli.py`.

## Out of Scope
- `--json` on other commands (only `list` exists), pretty-printing options, filtering, a JSON-lines mode, changing the input file format.

## Further Notes
- Seam check: proposed single seam `main(argv, out)`; assumed approved.
- Review focus (carried into the plan): empty list, non-ASCII title, tasks missing optional fields (none exist today).
