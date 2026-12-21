# Ship a feature

From a feature request to a spec, plan, tested code, review, PR text and launch checklist.

**For:** developer · **Time:** 60 min · **Needs:** a terminal

## Steps

1. **to-spec** (mattpocock): Turn the request into a spec the person has read and agreed to.
2. **writing-plans** (obra): Turn the spec into a multi-step plan.
3. **test-driven-development** (obra): Write tests first, then the code, step by step.
4. **code-review-and-quality** (addyosmani): Review the change from several angles.
5. **pr** (mattpocock): Write a clear pull request description.
6. **shipping-and-launch** (addyosmani): Prepare the launch checklist and rollback plan.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: spec.md, plan.md, code-and-tests.md, review.md, pr-description.md and launch-checklist.md all exist in the output folder and are non-empty. Check it by: Run ls -l in the output folder; each of the six names must be listed with size above 0.
- `one-to-confirm`: Across all six files there is at most one [to confirm] marker in total, and no bare placeholder such as TODO, TBD or ___ remains. Check it by: Run grep -c '\[to confirm\]' on each file and sum the counts (must be 0 or 1); run grep -nE 'TODO|TBD|___' on the six files and expect no hits.
- `so-that-from-user`: Every 'so that' and 'you said' in spec.md repeats the person's own words from their messages, or the story reads 'Reason not given [assumed]' or '(protects existing behaviour)' with no 'so that'. Check it by: Run grep -n -e 'so that' -e 'you said' spec.md and compare each hit with the feature_request and the person's replies; flag any invented reason or persona.
- `plan-tests-cover-spec`: plan.md has a table with a spec item, test name and 'fails first' or 'passes already' for each row, and every spec.md decision and story maps to at least one test row. Check it by: Open plan.md and spec.md; list each spec decision and story, then confirm each appears in a table row of plan.md with a test name and a 'fails first' or 'passes already' label.
- `tests-green`: code-and-tests.md records a red run of the new tests followed by a green run in which every test passes, with the red-run line stating N of M new tests failed. Check it by: Run grep -nE 'of [0-9]+ new tests failed' code-and-tests.md, then re-run the person's test_command (or the detected runner named in the file) in project_path and confirm exit code 0 with zero failures.
- `diff-commands-work`: code-and-tests.md has one diff command per changed file, tests included, using absolute output-folder paths, and review.md and launch-checklist.md copy them word for word. Check it by: List changed files (git status --short in project_path, or ls <out>/new/); grep each file name in code-and-tests.md for a diff -u line; run each diff command from a different folder and confirm it prints a diff without a path error; grep the same commands in review.md.
- `review-blocks-unfixed`: review.md lists any spec.md decision with no named test under Must-fix and does not say 'approve' while a Must-fix item is open, and it states the same assistant wrote the code and the review. Check it by: Open review.md; for each spec.md decision confirm a named test exists in plan.md or code-and-tests.md, else it appears under Must-fix; grep -n -i 'approve' review.md and 'same assistant' review.md.
- `pr-standalone`: pr-description.md starts with a Summary, has no H1 title, never cites spec.md, review.md or any .log file, and includes Known gaps, an out-of-scope list and 'Risk to merge'. Check it by: Run head -3 pr-description.md and grep -n '^# ' pr-description.md (expect no hits); grep -nE 'spec\.md|review\.md|\.log' pr-description.md (expect none); grep -n -e 'Known gaps' -e 'Risk to merge' pr-description.md.

## Try it

> Run the ship-a-feature autopilot for: <describe the feature>
