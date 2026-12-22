# Fix a bug and prove it

Find the real cause of a bug, write a test that fails because of it, fix it, and show the tests now pass.

**For:** developer · **Time:** 30 min · **Needs:** code execution, access to your project folder

## Steps

1. **systematic-debugging** (obra): Reproduce the bug and find its real cause before touching any code.
2. **test-driven-development** (obra): Write a test that fails because of the bug, make the smallest fix, and watch it pass.
3. **verification-before-completion** (obra): Re-run everything and confirm the original problem is really gone.

## Works better connected (optional)

- **GitHub**: Reads the issue, recent commits and related pull requests. Without it: Works from your bug report and the local code.
- **Sentry**: Uses the real stack trace and how often it happens. Without it: Asks you to paste the error message and steps.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: The output folder contains root-cause.md, fix-notes.md and verification.md, and all three are non-empty. Check it by: Run ls -l in the output folder and confirm the three files exist with size above 0.
- `root-cause-sections`: root-cause.md has sections for symptom, reproduction, root cause and proposed fix, and the reproduction shows the bug reproduced by running the code. Check it by: Open root-cause.md and confirm all four headings exist; confirm the reproduction quotes a real command and its output, not 'cannot reproduce'.
- `no-unmarked-assumptions`: Every open assumption in root-cause.md is marked [to confirm]. Any behaviour choice in root-cause.md is on a 'Rule:' line ending '(chosen by you)' or '(my default, not yet confirmed)'; no such line is needed if the fix involved no choice. Check it by: Run grep -n 'Rule:' and grep -n 'to confirm' on root-cause.md; read the proposed fix for behaviour choices and compare each with the person's inputs and answers.
- `regression-test-red-then-green`: A regression test for this bug exists in fix-copy/ and passes. If it is new, logs/ shows it failing on the original code first. If it already existed, fix-notes.md names it and logs/ shows it passing, with no red run required. Check it by: Grep the test name in the fix-copy/ test files. For a new test, find it failing in the red log and passing in the green log; for an existing one, find its name in fix-notes.md and a passing run in logs/.
- `diff-matches-saved`: The diff pasted in the Change summary of fix-notes.md is identical to logs/fix.diff. Check it by: Extract the diff block from fix-notes.md and run diff against logs/fix.diff; the result must be empty.
- `fresh-full-test-run`: The regression tests pass in fix-copy/, and a fresh full test run shows no failure that the saved baseline test run did not already show. Check it by: cd into fix-copy/, run the test command recorded in verification.md, and compare each failing test name with logs/baseline.txt.
- `original-bug-gone`: The bug example run on the fixed code gives the expected result the person stated or confirmed at the checkpoint, or, if they gave only an error, that error no longer occurs. Check it by: Run the pasteable bug-example command from the verification.md table in its stated directory; compare the output with the person's expected result, or confirm the reported error is absent.
- `verification-table-and-copy-status`: verification.md has a claim / command / result table with a stated working directory, and fix-notes.md has a 'Status:' line that says one of: not copied yet, copied on your yes, you chose not now. Check it by: Open verification.md and confirm the table columns and one working directory; grep -n 'Status:' fix-notes.md and confirm one of the three exact phrases.

## Try it

> Run the bug-to-fix-with-tests autopilot. The bug is: <what goes wrong>. The code is in <folder> and the tests run with <command>.
