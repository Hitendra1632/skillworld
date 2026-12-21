# Review a change and clean it up

Review a code change from several angles, fix what must be fixed, simplify it, and write the pull request description.

**For:** developer · **Time:** 30 min · **Needs:** code execution, access to your project folder

## Steps

1. **code-review-and-quality** (addyosmani): Review the change for correctness, readability, design, safety and speed.
2. **code-simplification** (addyosmani): Apply the approved fixes and simplify the code without changing what it does.
3. **pr** (mattpocock): Write the pull request description with evidence and the risk of merging.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: review.md, cleanup-notes.md and pr-description.md all exist and are not empty. Check it by: Run ls -l on the output folder and confirm all three files are present with size above 0.
- `review-has-legend-and-verdict`: review.md starts with a severity legend naming Critical, Required, Suggestion and Nit, and ends with a verdict line. Check it by: Open review.md; grep for the four legend words in the opening lines and read the last lines for a verdict.
- `review-names-sources`: review.md names the folder and the diff or files reviewed, says where each came from, and states the test result in words. Check it by: grep review.md for the folder path given in project_location and read the sources and test-result lines against the user's inputs.
- `hedges-copied`: Every hedge the user put on the ticket ID or a number appears in the 'Hedged by the user' line of review.md and is copied unchanged into pr-description.md, with no hedged ID written bare. Check it by: Compare the hedged words in the user's change_goal with review.md's 'Hedged by the user' line, then grep pr-description.md for the ID and confirm each occurrence carries its [to confirm] note.
- `cleanup-test-evidence`: cleanup-notes.md records the test result before and after the changes, and each Required fix has a failing-then-passing test recorded. Check it by: Open cleanup-notes.md and the saved files tests-before.txt, tests-red.txt, tests-green-after-fix.txt and tests-final.txt; confirm each exists and the red file shows a failure and the final file shows a pass.
- `cleanup-before-after-real`: cleanup-notes.md shows a before/after block for each changed function and lists each changed file by full path. Check it by: Check each before block against the original file text and each after block against the edited file text, and confirm every listed path exists with ls.
- `pr-door-blast-marked`: pr-description.md has Door and Blast radius lines of one plain sentence each, ending in [to confirm] unless callers, stored data and a real diff were all checked. Check it by: grep pr-description.md for the Door and Blast radius lines and confirm each ends with [to confirm] or the review shows the checks were done.
- `pr-where-things-are`: pr-description.md ends with a 'Where things are' section giving Folder, Edited files with full paths, and a Next line, and its test command has no personal paths. Check it by: Read the end of pr-description.md; grep the test command line for /Users/ or ~/ and confirm there is none.

## Try it

> Run the pr-review-and-cleanup autopilot. The change is <branch or files>. It is meant to <goal>. The code is in <folder>. Tests run with <command>.
