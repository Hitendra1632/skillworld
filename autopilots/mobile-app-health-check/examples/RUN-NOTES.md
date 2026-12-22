# RUN-NOTES: mobile-app-health-check

A made-up example, written by hand to the autopilot's steps; the skills themselves were not run end to end.

## Tested
- stack-detected: package.json declares react-native. Pass.
- findings-cite-lines: all 7 path:line cites checked to exist by script. Pass (C1 names the line as it was before the fix).
- top-fixes-ranked: 5 numbered fixes, all IDs exist in the findings. Pass.
- tests-pass: with `node --test`, the new test failed before the change and passes after; rerun exit 0. Pass.
- fixes-listed: the two changed files are named in fix-report.md (read by eye; no git repo in the example).

## Not tested here
Anything on a device or simulator; the WalkList.tsx findings are from reading the code; no crash reporter.
