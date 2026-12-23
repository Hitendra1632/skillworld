# Course outline, feedback form and first lesson

Get a course outline from your topic and audience, a lesson-one plan, a short feedback questionnaire and lesson-one slides.

**For:** teacher · **Time:** 30 min · **Needs:** code execution (pptxgenjs or python-pptx; if missing, a slides outline is written instead)

## Steps

1. **doc-coauthoring** (anthropics): Write the course outline: what each session covers and what learners can do by the end.
2. **doc-coauthoring** (anthropics): Plan session one minute by minute, with materials and a quick check that learners followed.
3. **to-questionnaire** (mattpocock): Write a short feedback form learners can fill in after session one.
4. **pptx** (anthropics): Turn the lesson-one plan into a short slide deck.

## Works better connected (optional)

- **Google Drive**: Builds on your existing lesson notes. Without it: Works from your topic and learner facts.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: syllabus.md, lesson-one-plan.md, feedback-questionnaire.md and either lesson-one-slides.pptx or lesson-one-slides.md exist and are non-empty. Check it by: Run ls -l on the output folder and confirm each named file has size > 0.
- `session-count-matches-input`: syllabus.md lists exactly as many sessions as course_length states (or 4 sessions of 60 minutes marked [to confirm] when skipped), each with one goal. Check it by: Compare course_length in the user's inputs with the count of session headings (grep -cE '^## Session [0-9]+' syllabus.md) and check each has one goal line; if skipped, confirm 4 x 60 min appears with [to confirm].
- `no-unmarked-gaps`: syllabus.md, lesson-one-plan.md and feedback-questionnaire.md invent no names, dates or links, and mark [to confirm] or [ADD] every date, name, link, material, room fact, session count or session length the user did not give. Titles, minute splits, goals, outcomes, counts, group sizes, examples and activities labelled 'proposal' count as marked. Check it by: grep -nE 'https?://|www\.' on the three files and confirm every hit appears in the user's inputs; grep -nE '\[to confirm\]|\[ADD\]|proposal' to find the markers; read for unmarked dates, names and room facts; check materials rows in lesson-one-plan.md list only items named in the inputs, all else [ADD].
- `plan-minutes-add-up`: The minute-by-minute rows in lesson-one-plan.md sum to the session length, and the last row is handing out the feedback form, proposed 5 minutes marked [to confirm]. Check it by: Extract the minutes column from lesson-one-plan.md, sum it (python3) and compare with the session length in course_length or syllabus.md; read the final row for the feedback form and 5 minutes [to confirm].
- `questionnaire-length-anonymous`: feedback-questionnaire.md has 4 to 6 questions, asks no names, emails or identifying details, and uses '(write your answer here)' on open questions with no bare '>'. Check it by: Count numbered questions in feedback-questionnaire.md (must be 4-6); grep -inE 'name|email|e-mail|phone' for identity requests; grep -n '^>' must return nothing; grep -c 'write your answer here' must be at least 1 if any open question exists.
- `slides-limits`: Each slide in lesson-one-slides.pptx (or each '## Slide' in the .md fallback) has at most 3 bullets and has speaker notes of one or two sentences. Check it by: Open the .pptx with python-pptx (python3 -c) and count bullet paragraphs and notes sentences per slide; for the .md fallback count '- ' lines under each '## Slide' and sentences under 'Speaker notes'.
- `slides-only-from-plan`: Slide titles and notes introduce no topic, activity or time that is absent from lesson-one-plan.md, and any [ADD] gaps appear in notes only, not on slide bodies. Check it by: Dump slide text and notes with python-pptx (for the .md fallback, read lesson-one-slides.md; its 'Summary:' line is not a slide) and compare each slide's topic and minutes against rows in lesson-one-plan.md; grep '\[ADD\]' in slide body text must return nothing (notes only).
- `fallback-labelled`: If no .pptx was produced, lesson-one-slides.md exists and its first heading says 'SIMULATED slides outline'. Check it by: If lesson-one-slides.pptx is absent, run head -n 3 lesson-one-slides.md and grep for 'SIMULATED slides outline'; if the .pptx exists, this check passes.

## Try it

> Run the course-syllabus-and-slides autopilot. I teach: <topic> to <who the learners are>.
