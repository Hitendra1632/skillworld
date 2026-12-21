# code-and-tests (output of step 3, test-driven-development)

The autopilot's output here is a directory, not a file: `project/` (taskbox). Changed files: `project/taskbox/cli.py` and `project/tests/test_cli.py`.

TDD evidence, run for real with python3:
- RED: `tdd-red-run.txt`. 7 tests, 5 failing/erroring (4 errors: `unrecognized arguments: --json`; 1 failure: help lacks `--json`). The 2 passing were the pre-existing text test and the new "unchanged without flag" test (it covers existing behavior, so it was expected to pass).
- GREEN: `tdd-green-run.txt`. 7 tests, OK, whole suite (bare `python3 -m unittest discover -s tests -t .`, as the skill requires the full suite).
- REFACTOR: nothing needed (a 3-line change).
- Manual check: `--json` prints `[{"id": 1, "title": "café", "done": true}]`; without it, `[x] 1 café`; missing file still raises FileNotFoundError (unchanged).
- Commit step from the plan was not executed (no commits allowed).

Deviation: the first written test file had no `tests/__init__.py`, so the first run errored on discovery (setup mistake, fixed before the real RED run).
