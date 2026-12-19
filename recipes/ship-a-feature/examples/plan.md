# --json flag Implementation Plan

> Executed with test-driven-development (not the superpowers executor named in the plan header; see RUN-NOTES).

**Goal:** `taskbox list --json` prints the tasks as JSON.

**Architecture:** One new formatter `format_json(tasks)` in `taskbox/cli.py`; `main` selects the formatter from a new `--json` argparse flag. Tested only through `main(argv, out)`.

**Tech Stack:** Python 3 stdlib, unittest.

**Spec:** spec.md in this folder.

## Global Constraints
- Python stdlib only; no new dependencies.
- Output without `--json` must stay byte-identical (`"[x] 1 write spec\n[ ] 2 ship it\n"`).
- Test command: `python3 -m unittest discover -s tests -t .` (run from project/).

## Review Focus
1. Empty task list: expect `[]\n`.
2. Non-ASCII title: expect characters kept, not `\uXXXX`.
3. `--help` mentions `--json`.
4. Missing file: unchanged behavior (traceback today; see review.md).
5. Boolean stays boolean (`true`, not `"true"`).

---

### Task 1: JSON output for `list`

**Files:**
- Modify: `taskbox/cli.py`
- Test: `tests/test_cli.py`

**Interfaces:**
- Consumes: `load_tasks(path) -> list[dict]`, `main(argv, out) -> int`.
- Produces: `format_json(tasks) -> str`; flag `--json`.

- [ ] Step 1: Write failing tests: JSON equals input; empty list `[]`; non-ASCII kept; help mentions flag.
- [ ] Step 2: Run `python3 -m unittest discover -s tests -t .`; confirm the new tests fail because `--json` is an unknown argument.
- [ ] Step 3: Implement `format_json` and the flag in `main`.
- [ ] Step 4: Run tests; confirm all pass, including the unchanged text test.
- [ ] Step 5: Commit (NOT executed in this example: no commits allowed).

Checkpoint reached; approved in this example.
