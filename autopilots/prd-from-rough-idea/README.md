# Turn a rough idea into a product requirements doc

Start from a half-formed idea and end with a clear one-page brief, a short requirements doc, user stories and a ranked feature list.

**For:** pm · **Time:** 45 min · **Needs:** code execution

## Steps

1. **interview-me** (addyosmani): Sharpen the idea into a short statement of what you really want, for whom, what success looks like and what is out of scope.
2. **product-manager-toolkit** (davila7): Write a one-page requirements doc: problem, solution, why now, success measures, scope and open questions.
3. **to-spec** (mattpocock): List the user stories (who wants what, so that what), the behind-the-scenes work the customer never sees but the stories need, and what is out of scope.
4. **product-manager-toolkit** (davila7): Rank the features with a simple scoring called RICE (reach, impact, confidence, effort) so you know what to build first.

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files (idea-brief.md, prd.md, user-stories.md, rice-priorities.md) exist in the output folder and none is empty. Check it by: Run ls -l on the output folder and wc -c on each of the four files; every file must be present with size above 0.
- `no-unmarked-gaps`: In prd.md, every success target is marked [to confirm] and every number that is not in the user's known_numbers is [unknown: measure first]; no bare invented figure appears. Check it by: grep -n 'Target' prd.md and confirm each target line contains [to confirm]; list every digit sequence in prd.md with grep -noE '[0-9]+(\.[0-9]+)?%?' and confirm each appears in the user's inputs or sits next to [unknown: measure first].
- `prd-sections-and-questions`: prd.md has every section of the One-Page PRD (problem, solution, why now, success measures, scope, open questions), Status 'Draft', and 3 to 5 open questions. Check it by: grep -n -iE '^#+ ' prd.md to list the headings and confirm each section is present; grep -n 'Status' prd.md shows Draft; count the numbered or bulleted items under the Open questions heading and confirm the count is 3 to 5.
- `scope-traces-to-input`: Every Scope 'In' item in prd.md has a source note that is either a verbatim fragment of the user's inputs or the exact text 'Source: your idea'. Check it by: Extract each quoted Source fragment from the Scope section of prd.md and run grep -F on it against the user's input text; every fragment must match, and any item without a match must read 'Source: your idea'.
- `stories-format-and-trace`: Every story in user-stories.md is a single line of the form 'As a ..., I want ..., so that ...' with a source note, and the file has the sections Problem, Solution, Behind the scenes, User Stories, Not requested [to confirm] and Out of Scope. Check it by: grep -n -E '^[-*0-9. ]*As a .+, I want .+, so that .+' user-stories.md and compare its count to the number of story lines; confirm each has a source note; grep -n -iE 'Problem|Solution|Behind the scenes|Not requested|Out of Scope' user-stories.md to confirm all sections.
- `rice-table-valid`: rice-priorities.md has one row per feature in User Stories with columns rank, feature, story no., reach, impact, confidence, effort, score, depends on, and each score equals reach x impact x confidence / effort. Check it by: Run a short python3 script that parses the table in rice-priorities.md, recomputes reach*impact*confidence/effort for each row and compares it to the score column (rounded), and checks that rows are sorted by score descending with no feature ranked above one it depends on.
- `rice-no-invented-numbers`: If known_numbers was empty or 'none', reach, impact and confidence in rice-priorities.md are all whole numbers from 1 to 3, confidence is at most 2, and every effort figure is labelled 'my guess; check with your engineers'. Check it by: Open rice-priorities.md; with python3 confirm each reach, impact and confidence cell is in {1,2,3} and confidence <= 2 (when no known_numbers), and grep -c 'my guess; check with your engineers' is at least 1 with the label next to the effort column.
- `rice-ends-with-build-list`: rice-priorities.md ends with a 'build first / later / not now' list, no open question is filed under 'Not now', and the file never mentions 'autopilot', 'run' as a tool run, or tooling. Check it by: grep -n -iE 'build first|later|not now' rice-priorities.md and confirm all three headings exist after the table; confirm the Not now items are not open questions; grep -n -iE 'autopilot|skill|script|tool' rice-priorities.md returns nothing.

## Try it

> Run the prd-from-rough-idea autopilot. My idea is: <describe it, however rough>
