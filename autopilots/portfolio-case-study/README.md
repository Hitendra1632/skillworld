# Turn a resume bullet into a portfolio case study

Expand one line from your resume into a full project story, make it sound like you, and plan where it sits on your portfolio page.

**For:** jobseeker · **Time:** 35 min · **Needs:** nothing

## Steps

1. **portfolio-case-study-writer** (davila7): Expand the bullet into a full case study: problem, process, solution, results, learnings, with blanks marked wherever you have not said enough.
2. **humanizer** (blader): Make the draft sound like you, not like a template, without changing any fact. You read the full result before the page plan is made.
3. **interactive-portfolio** (davila7): Plan how this case study appears on your portfolio page so a hiring manager gets it in 30 seconds.

## Works better connected (optional)

- **Google Drive**: Uses your real project documents. Without it: Asks you questions about the project.
- **GitHub**: Shows what you really built, from commits. Without it: Uses your description of your part.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: case-study.md, case-study-final.md and portfolio-page-plan.md all exist in the output folder and each is non-empty. Check it by: Run ls -l on the folder; confirm all three files are present with size above 0 bytes.
- `sections-present`: case-study.md contains all five sections: problem, process, solution, results and learnings, as headings. Check it by: grep -iE '^#+ .*(problem|process|solution|result|learning)' case-study.md; expect a heading for each of the five.
- `role-line-valid`: case-study.md has a Role line that is either the job title the person gave for this project (in project_facts or a later answer in this run) or the marker [ADD: your job title during this project]; it never states the current job as the project role. Check it by: grep -niE '^[*# -]*Role' case-study.md; compare with the project job title in project_facts or a later answer the person gave in this run; if they gave only a current job, the line must be the [ADD...] marker.
- `no-invented-numbers`: Every number, count, percentage and time span in case-study.md and case-study-final.md appears in the user's resume_bullet, project_facts or a later answer the person gave in this run, and every estimated figure is followed by [ADD: confirm]. Check it by: Extract digits with grep -oE '[0-9][0-9.,%]*' from both files and read both for number words; check each against resume_bullet, project_facts and the person's later answers; list any that are missing and lack [ADD: confirm].
- `markers-preserved`: Every [ADD...] and [IMAGE...] marker in case-study.md also appears in case-study-final.md, and the voice pass removed none. Check it by: Compare the marker lists: grep -o '\[\(ADD\|IMAGE\)[^]]*\]' case-study.md | sort vs the same on case-study-final.md; counts must match.
- `target-role-in-plan`: portfolio-page-plan.md names the job title the user wants and describes the hero, card and tag, with a no-photo option for each visual and an Open items section asking about photos. Check it by: Take only the job title from the target_role answer (drop 'moving from ...' and filler words) and grep -i for that title in portfolio-page-plan.md; also grep -i for hero, card, tag, 'Open items' and 'no-photo' (or 'without a photo').
- `plan-no-forbidden-words`: portfolio-page-plan.md contains none of the words 'looked at', 'researched', 'former', 'best work' or 'failed' unless the user used them in their inputs. Check it by: grep -inE 'looked at|researched|former|best work|failed' portfolio-page-plan.md; for any hit, grep the same phrase in the user's inputs.
- `blank-counts-match`: The last line of portfolio-page-plan.md is 'Not yet done: N blanks, N to confirm', where N blanks equals the number of [ADD markers in case-study-final.md and N to confirm equals the number of [to confirm] markers in portfolio-page-plan.md. Check it by: grep -o '\[ADD' case-study-final.md | wc -l; grep -o '\[to confirm\]' portfolio-page-plan.md | wc -l; compare both with tail -n 1 portfolio-page-plan.md.

## Try it

> Run the portfolio-case-study autopilot. My resume bullet is: <paste bullet>. I am applying for: <role>
