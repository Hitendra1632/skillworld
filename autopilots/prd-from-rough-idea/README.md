# Turn a rough idea into a product requirements doc

Start from a half-formed idea and end with a clear one-page brief, a short requirements doc, user stories and a ranked feature list.

**For:** pm · **Time:** 45 min · **Needs:** code execution

## Steps

1. **interview-me** (addyosmani): Sharpen the idea into a short statement of what you really want, for whom, what success looks like and what is out of scope.
2. **product-manager-toolkit** (davila7): Write a one-page requirements doc: problem, solution, why now, success measures, scope and open questions.
3. **to-spec** (mattpocock): List the user stories (who wants what, so that what), the behind-the-scenes work the customer never sees but the stories need, and what is out of scope.
4. **product-manager-toolkit** (davila7): Rank the features with a simple scoring called RICE (reach, impact, confidence, effort) so you know what to build first.

## Works better connected (optional)

- **Notion**: Builds on your existing specs and notes. Without it: Works from your rough idea.
- **Notion, Linear or Todoist**: Checks what is already planned. Without it: Writes the stories to a file.
- **PostHog**: Uses real usage numbers for the problem. Without it: Marks numbers [to confirm].

## Done when

Every check must hold before the job counts as done:

- `four-files-exist`: All four output files (idea-brief.md, prd.md, user-stories.md, rice-priorities.md) exist in the output folder and none is empty. Check it by: Run ls -l on the output folder and wc -c on each of the four files; every file must be present with size above 0.
- `no-unmarked-gaps`: In prd.md, every Target cell in the success metrics table contains [to confirm], and every factual quantity (amount, count, percentage, date or duration) comes from the user's inputs or answers (or is computed from them) or is marked [unknown: measure first], [to confirm] or 'my guess'. The Date line, list and step numbering, story numbers and row references are exempt. Check it by: In the success metrics table only, read the Target cell of each data row (skip the header, separator, legend and prose lines) and confirm it contains [to confirm]. Then run grep -n '[0-9]' prd.md and, ignoring the exempt numbers, confirm each quantity appears in or is computed from the user's inputs or answers, or has one of the three marks in the same cell or sentence.
- `prd-sections-and-questions`: prd.md has every section of the One-Page PRD (problem, solution, why now, success measures, scope, open questions), Status 'Draft', and 3 to 5 open questions. Check it by: grep -n -iE '^#+ ' prd.md to list the headings and confirm each section is present; grep -n 'Status' prd.md shows Draft; count the numbered or bulleted items under the Open questions heading and confirm the count is 3 to 5.
- `scope-traces-to-input`: Every Scope 'In' item in prd.md has a source note that is either a verbatim fragment of the user's inputs or the exact text 'Source: your idea'. Check it by: Extract each quoted Source fragment from the Scope section of prd.md and run grep -F on it against the user's input text; every fragment must match, and any item without a match must read 'Source: your idea'.
- `stories-format-and-trace`: Every story in user-stories.md is a single line of the form 'As a ..., I want ..., so that ...' with a source note, and the file has the sections Problem, Solution, Behind the scenes, User Stories, Not requested [to confirm] and Out of Scope. Check it by: grep -n -E '^[-*0-9. ]*As a .+, I want .+, so that .+' user-stories.md and compare its count to the number of story lines; confirm each has a source note; grep -n -iE 'Problem|Solution|Behind the scenes|Not requested|Out of Scope' user-stories.md to confirm all sections.
- `rice-table-valid`: rice-priorities.md has one row per feature in User Stories with columns rank, feature, story no., reach, impact, confidence, effort, score, depends on; each score equals reach x impact x confidence / effort; rows go by score, except that a feature comes after everything it depends on. Check it by: Run a short python3 script that parses the table in rice-priorities.md, recomputes reach*impact*confidence/effort for each row and compares it to the score column (rounded). Walking down the table, confirm every row number in 'depends on' is already listed, and that no later row whose dependencies are all already listed has a higher score than the current row.
- `rice-no-invented-numbers`: In rice-priorities.md, impact and confidence are whole numbers from 1 to 3, and reach is too unless the user gave a reach figure for every row (then each reach equals that figure and its source is named). Confidence is 3 only where a note names evidence the user gave. Every effort figure is labelled 'my guess; check with your engineers'. Check it by: With python3 confirm each impact and confidence cell is in {1,2,3}. Confirm each reach cell is in {1,2,3}, or, if the user's inputs or answers give a reach figure for every row, matches that figure with its source named. For each confidence of 3, find the named evidence in the inputs or answers. grep -n 'my guess; check with your engineers' rice-priorities.md and confirm the label covers the effort column.
- `rice-ends-with-build-list`: rice-priorities.md ends with a 'build first / later / not now' list, no open question is filed under 'Not now', and no sentence refers to this autopilot, its run or the software used to produce the file. Product words from the user's inputs are allowed. Check it by: grep -n -iE 'build first|later|not now' rice-priorities.md and confirm all three headings exist after the table; confirm the Not now items are not open questions. Run grep -n -iwE 'autopilot|skill|script|tool' rice-priorities.md and read any hit in context: fail only if it refers to how the file was produced.

## Try it

> Run the prd-from-rough-idea autopilot. My idea is: <describe it, however rough>
