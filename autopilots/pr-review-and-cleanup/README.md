# Review a change and clean it up

Review a code change from several angles, fix what must be fixed, simplify it, and write the pull request description.

**For:** developer · **Time:** 30 min · **Needs:** code execution, access to your project folder

## Steps

1. **code-review-and-quality** (addyosmani): Review the change for correctness, readability, design, safety and speed.
2. **code-simplification** (addyosmani): Apply the approved fixes and simplify the code without changing what it does.
3. **pr** (mattpocock): Write the pull request description with evidence and the risk of merging.

## Works better connected (optional)

- **GitHub**: Reads the pull request, its comments and checks. Without it: Reviews the local diff and writes the pull request text to a file.
- **Sentry**: Checks the change against errors already happening. Without it: Reviews the code alone.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: review.md, cleanup-notes.md and pr-description.md all exist and are not empty. Check it by: Run ls -l on the output folder and confirm all three files are present with size above 0.
- `review-names-sources`: review.md opens with a legend naming Critical, Required, Suggestion and Nit, names the full folder and the diff or files reviewed with where each came from, states the test result in words, and ends with a verdict line. Check it by: Read the opening lines for the four legend words and the last lines for a verdict. Confirm review.md names the full folder actually reviewed, that it exists (ls), and that it is the folder the person gave (~ expanded) or one marked as found by search and confirmed by them. Read the diff source and test result lines against the inputs.
- `hedges-copied`: Every hedge the user put on the ticket ID or a number appears in the 'Hedged by the user' line of review.md and is copied unchanged into pr-description.md, with no hedged ID written bare. Check it by: Compare the hedged words in the user's change_goal with review.md's 'Hedged by the user' line, then grep pr-description.md for the ID and confirm each occurrence carries its [to confirm] note.
- `cleanup-test-evidence`: cleanup-notes.md records the test result before and after; each approved Critical or Required fix that a test can show has a failing then passing result, any other case says 'no red test: <reason>', and the final run has no failure the first run did not have. Check it by: Confirm tests-before.txt and tests-final.txt exist and that every failing test in the final file also fails in the before file. For each approved Critical or Required fix a test can show, confirm tests-red.txt shows it failing and tests-green-after-fix.txt shows it passing. For any other approved fix, or when none was approved, find 'no red test:' in cleanup-notes.md; the red and green files are then not required for it.
- `cleanup-before-after-real`: cleanup-notes.md shows a before/after block for each changed function and lists each changed file by full path. Check it by: Check each before block against the original file text and each after block against the edited file text, and confirm every listed path exists with ls.
- `pr-door-blast-marked`: pr-description.md has Door and Blast radius lines of one plain sentence each, ending in [to confirm] unless callers, stored data and a real diff were all checked; Door says one-way if the change deletes, migrates or rewrites stored data, sends messages or changes a public interface. Check it by: grep pr-description.md for the Door and Blast radius lines, confirm each ends with a [to confirm] note or the review shows the checks were done, and compare the Door line with the diff for those one-way actions.
- `pr-open-findings`: Every Critical or Required finding in review.md that cleanup-notes.md does not record as fixed is listed under Merge Danger in pr-description.md as 'Still open: ...'. Check it by: List the Critical and Required findings in review.md, strike those cleanup-notes.md records as fixed, and confirm each one left is named on a 'Still open' line in pr-description.md. If none are left, this passes.
- `pr-where-things-are`: pr-description.md ends with a 'Where things are (for you; do not paste)' section giving Folder, Edited files with full paths, and a Next line saying to paste everything above the section; nothing above it contains a personal path. Check it by: Read the end of pr-description.md, then search the text above that heading for /Users/, /home/ and ~/ and confirm there is no match.

## Try it

> Run the pr-review-and-cleanup autopilot. The change is <branch or files>. It is meant to <goal>. The code is in <folder>. Tests run with <command>.
