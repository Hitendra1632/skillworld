# Study for an exam with a plan that fits your time

Turn an exam date and a topic list into a realistic study plan, short notes from your own material, practice questions with answers and a mistake log.

**For:** student · **Time:** 40 min · **Needs:** nothing: a topic list is enough; your notes or book chapters make the study notes and questions much better

## Steps

1. **xlsx** (anthropics): Sort the topics by what needs work.
2. **planning-and-task-breakdown** (addyosmani): Make a plan that fits your real time.
3. **doc-coauthoring** (anthropics): Write short notes for the hardest topics.
4. **doc-coauthoring** (anthropics): Write practice questions.
5. **doc-coauthoring** (anthropics): Write the answers, with reasons.
6. **xlsx** (anthropics): Make a log to learn from mistakes.
7. **doc-coauthoring** (anthropics): Tell you what to do now and on the day.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `topics-kept`: Every topic the person gave is in topic-map.csv, and each one is in study-plan.csv or named as left out with a reason in study-plan.csv or next-steps.md. Check it by: Match the topic list with both files.
- `time-kept`: No day or week in study-plan.csv has more minutes than the person's latest stated hours, and no session is on a blocked day or on or after the exam date. Check it by: Add up the minutes per day and week and compare with the input, or with any later change the person made.
- `answers-match`: Every question number in practice-questions.md has one answer in answer-key.md, and practice-questions.md holds no answers. Check it by: Compare the numbers in both files and read the questions.
- `source-named`: Every topic in study-notes.md and every answer in answer-key.md names the person's material or says it is general knowledge to check. Check it by: Read each topic and answer for its source line.
- `next-clear`: next-steps.md has headings How this works, Today, Every study day, If you fall behind, The day before and Exam day. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the study-for-an-exam autopilot. My exam is <exam> on <date>. I will paste the topics.
