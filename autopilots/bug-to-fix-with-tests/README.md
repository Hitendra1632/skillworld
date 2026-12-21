# Fix a bug and prove it

Find the real cause of a bug, write a test that fails because of it, fix it, and show the tests now pass.

**For:** developer · **Time:** 30 min · **Needs:** code execution, access to your project folder

## Steps

1. **systematic-debugging** (obra): Reproduce the bug and find its real cause before touching any code.
2. **test-driven-development** (obra): Write a test that fails because of the bug, make the smallest fix, and watch it pass.
3. **verification-before-completion** (obra): Re-run everything and confirm the original problem is really gone.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: The output folder contains root-cause.md, fix-notes.md and verification.md, and all three are non-empty. Check it by: Run ls -l in the output folder and confirm the three files exist with size above 0.
- `root-cause-sections`: root-cause.md has sections for symptom, reproduction, root cause and proposed fix, and the reproduction shows the bug reproduced by running the code. Check it by: Open root-cause.md and confirm all four headings exist; confirm the reproduction quotes a real command and its output, not 'cannot reproduce'.
- `no-unmarked-assumptions`: Every open assumption in root-cause.md is marked [to confirm], and root-cause.md has no line that states a decision the person has not made (the extra-cent rule line must end in '(chosen by you)' or the person's own rule, or be marked as default/not yet confirmed). Check it by: Run grep -n -i 'rule' and grep -n 'to confirm' on root-cause.md; compare each decision line with the person's answers in their inputs.
- `regression-test-red-then-green`: A new regression test exists in fix-copy/, the saved red run in logs/ shows it failing on the original code, and the saved green run shows it passing after the fix. Check it by: Open the logs/ files; grep for FAIL/FAILED in the red log and OK/passed in the green log; grep the test name in fix-copy/ test file.
- `diff-matches-saved`: The diff pasted in the Change summary of fix-notes.md is identical to logs/fix.diff. Check it by: Extract the diff block from fix-notes.md and run diff against logs/fix.diff; the result must be empty.
- `fresh-full-test-run`: Running the project's full test command inside fix-copy/ now exits 0 with no failing tests. Check it by: cd into fix-copy/ and run the test command from the inputs (or the one recorded in verification.md); check exit code 0 and the pass count in the output.
- `original-bug-gone`: The bug example from the person's bug_report, run on the fixed code, gives the expected result they stated. Check it by: Run the pasteable command from the verification.md table against fix-copy/ with the numbers from bug_report; compare the printed result with the expected value in bug_report.
- `verification-table-and-copy-status`: verification.md has a claim / command / result table with a stated working directory, and fix-notes.md has a 'Status:' line that says one of: not copied yet, copied on your yes, you chose not now. Check it by: Open verification.md and confirm the table columns and one working directory; grep -n 'Status:' fix-notes.md and confirm one of the three exact phrases.

## Try it

> Run the bug-to-fix-with-tests autopilot. The bug is: <what goes wrong>. The code is in <folder> and the tests run with <command>.
