# Slice 1 (autopilot ship-a-feature, run inside examples/, output folder normally ./ship-a-feature-output/)
Autopilot steps: spec (to-spec) -> plan (writing-plans) -> build (TDD) -> review -> pr -> launch.
- spec: reused ../spec.md slice "add + list" (autopilot step 1 would duplicate stage 1; see RUN-NOTES).
- plan: 2 tasks: (1) tests for add/list/persist/blank-name, (2) Store.
- build: tests first, RED then GREEN. logs/slice1-red.log (ModuleNotFoundError), logs/slice1-green.log (3 tests OK).
- review: correctness OK; note: add() rewrites whole file (ADR 0001); no file locking; corrupt JSON raises raw error (see fix-list).
- pr: SIMULATED. PR body drafted only: "Add Store.add/list with JSON persistence. Tests: 3 new. Two-way door (easy to revert)." Not opened.
- launch: N/A (library slice, nothing deployed).
