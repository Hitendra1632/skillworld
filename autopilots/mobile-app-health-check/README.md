# Mobile app health check

Find what is wrong in your mobile app, with file and line for each finding, rank the five fixes that matter most, and fix the ones you pick with tests still passing.

**For:** developer · **Time:** 45 min · **Needs:** code execution, your app's code folder, the flutter-expert or swift-expert skill instead of react-native-expert for Flutter or Swift apps

## Steps

1. **code-review-and-quality** (addyosmani): Detect the stack and review the code for correctness, safety and speed.
2. **react-native-expert** (Jeffallan): Check the framework-specific problems for this app's stack.
3. **ui-review** (rshankras): Check accessibility and interface rules on the main screens.
4. **planning-and-task-breakdown** (addyosmani): Rank the five fixes worth doing first.
5. **test-driven-development** (obra): Apply the chosen fixes with a failing test first, then run all tests.

## Works better connected (optional)

- **GitHub**: Sees recent changes and open issues, so it looks where problems started. Without it: Reads the code folder you point it to.
- **Sentry**: Ranks fixes by the crashes people really hit. Without it: Attach a crash report export or file, or it ranks from the code alone.

## Done when

Every check must hold before the job counts as done:

- `stack-detected`: code-findings.md starts with a 'Stack:' line naming a file in the project that shows that stack. Check it by: open that file and confirm it declares the framework
- `findings-cite-lines`: Every finding in code-findings.md, stack-findings.md and ui-findings.md has a path:line that exists in the project. Check it by: script: for each path:line, the file exists and has at least that many lines; open a sample and compare
- `top-fixes-ranked`: top-fixes.md has a numbered list of at most 5 fixes, each naming a finding ID that exists, and fewer than 5 only if the file says there are no more worth ranking. Check it by: count the numbered headings and grep each ID in the findings files
- `tests-pass`: The '## Tests after' section of fix-report.md shows a test run after the last change with no failure that is not already in '## Tests before', or fix-report.md says no code was changed. Check it by: run the test command again and compare the failing test names with '## Tests before'
- `fixes-listed`: Every changed file is listed in fix-report.md with the fix number it belongs to. Check it by: git diff --stat (or diff against the copy) and compare with fix-report.md

## Try it

> Run the mobile-app-health-check autopilot for: <my app folder>
