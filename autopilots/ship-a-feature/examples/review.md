# Review (code-review-and-quality, five axes)

Scope: `project/taskbox/cli.py` and `project/tests/test_cli.py` against spec.md.

**Verdict: Approve with two follow-ups (neither blocks).**

## Correctness
- Matches spec stories 1-10: JSON equals input, bool stays bool, `[]` for empty, order preserved, non-ASCII kept, one document with trailing newline, help lists the flag. All covered by tests; suite is 7/7 green.
- Gap (Important, non-blocking): a missing file, or malformed JSON, still ends in a Python traceback. With `--json` a script gets no JSON error object. Pre-existing and out of scope per spec, but story 8 only promises "same as before".

## Readability and simplicity
- The change is 3 small edits (formatter, flag, selector). No new abstraction beyond one 1-line function. Good.
- Nit: `import contextlib` sits inside a test method; move to the top.

## Architecture
- Fits the existing one-module shape; the formatter selection is a single conditional, not bolted onto an unrelated flow.

## Security
- No user input reaches a shell or eval; the file path is user-provided by design. Titles are serialized by `json.dumps`, so no injection into the JSON.
- Note: `ensure_ascii=False` can raise `UnicodeEncodeError` if stdout is not UTF-8 (e.g. a cp1252 Windows console or `LC_ALL=C` with older Pythons). Suggest follow-up: catch it or reconfigure stdout to UTF-8.

## Performance
- Entire file is loaded in memory; fine for a task list. Not a concern.

## Tests
- Test files created with `tempfile.mkstemp` are never deleted (temp-file leak). Nit; use `addCleanup(os.remove, path)`.
- Tests assert external behavior through `main`, as the spec's testing decisions require.

## Follow-ups to track
1. Decide on error behavior for `--json` (structured error vs traceback).
2. Handle non-UTF-8 stdout.
3. Test cleanup and import placement.
