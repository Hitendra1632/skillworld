# Turn a resume bullet into a portfolio case study

Expand one line from your resume into a full project story, make it sound like you, and plan where it sits on your portfolio page.

**For:** jobseeker · **Time:** 35 min · **Needs:** nothing

## Steps

1. **portfolio-case-study-writer** (davila7): Expand the bullet into a full case study: problem, process, solution, results, learnings, with blanks marked wherever you have not said enough.
2. **humanizer** (blader): Make the draft sound like you, not like a template, without changing any fact. You read the full result before the page plan is made.
3. **interactive-portfolio** (davila7): Plan how this case study appears on your portfolio page so a hiring manager gets it in 30 seconds.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: case-study.md, case-study-final.md and portfolio-page-plan.md all exist in the output folder and each is non-empty. Check it by: Run ls -l on the folder; confirm all three files are present with size above 0 bytes.
- `sections-present`: case-study.md contains all five sections: problem, process, solution, results and learnings, as headings. Check it by: grep -iE '^#+ .*(problem|process|solution|result|learning)' case-study.md; expect a heading for each of the five.
- `role-line-valid`: case-study.md has a Role line that is either the job title the person gave for this project or the marker [ADD: your job title during this project]; it never states the current job as the project role. Check it by: grep -n '^Role' case-study.md; compare with the job title in the user's project_facts input; if the input gave only a current job, the line must be the [ADD...] marker.
- `no-invented-numbers`: Every number, count, percentage and time span in case-study.md and case-study-final.md appears in the user's resume_bullet or project_facts, and every estimated figure is followed by [ADD: confirm]. Check it by: Extract digits and number words with grep -oE '[0-9][0-9.,%]*' from both files; check each against the inputs by grep; list any that are missing and lack [ADD: confirm].
- `markers-preserved`: Every [ADD...] and [IMAGE...] marker in case-study.md also appears in case-study-final.md, and the voice pass removed none. Check it by: Compare the marker lists: grep -o '\[\(ADD\|IMAGE\)[^]]*\]' case-study.md | sort vs the same on case-study-final.md; counts must match.
- `target-role-in-plan`: portfolio-page-plan.md names the target role the user gave and describes the hero, card and tag, with a no-photo option for each visual and an Open items section asking about photos. Check it by: grep -i the exact target_role string and the words hero, card, tag, 'Open items' and 'no-photo' (or 'without a photo') in portfolio-page-plan.md.
- `plan-no-forbidden-words`: portfolio-page-plan.md contains none of the words 'looked at', 'researched', 'former', 'best work' or 'failed' unless the user used them in their inputs. Check it by: grep -inE 'looked at|researched|former|best work|failed' portfolio-page-plan.md; for any hit, grep the same phrase in the user's inputs.
- `blank-counts-match`: The 'Not yet done: N blanks, N to confirm' line in the final summary matches the real counts of [ADD markers and [to confirm] markers in the three files. Check it by: grep -c across case-study.md, case-study-final.md and portfolio-page-plan.md for '\[ADD' and for '\[to confirm\]'; compare to the numbers in the summary line.

## Try it

> Run the portfolio-case-study autopilot. My resume bullet is: <paste bullet>. I am applying for: <role>
