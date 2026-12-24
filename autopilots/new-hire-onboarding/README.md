# Get a new hire through their first 30 days

Turn a role into a first-30-days plan, a checklist, a welcome message and an FAQ, then see what to do each week.

**For:** founder · **Time:** 30 min · **Needs:** nothing: you describe the role in your own words or paste a job post

## Steps

1. **interview-me** (addyosmani): Agree what this person should be able to do by day 30.
2. **planning-and-task-breakdown** (addyosmani): Lay out the first 30 days.
3. **xlsx** (anthropics): Make one checklist everyone can tick off.
4. **copywriting** (coreyhaines31): Draft a warm welcome message.
5. **doc-coauthoring** (anthropics): Answer the questions a new person will likely ask.
6. **copy-editing** (coreyhaines31): Make everything plain, consistent and easy to read.
7. **doc-coauthoring** (anthropics): Tell you what to do now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven files exist and are not empty. Check it by: Run test -s on each file.
- `plan-sections`: 30-day-plan.md has headings Before day 1, Day 1, Week 1, Week 2, Weeks 3 to 4 and Day 30 check. Check it by: Run grep '^#' 30-day-plan.md.
- `checklist-columns`: checklist.csv starts with the header when, task, owner, done and every row has a task and an owner or [NAME]. Check it by: Open the CSV and read each row.
- `welcome-short`: welcome-message.md has fewer than 150 words. Check it by: Run wc -w welcome-message.md.
- `faq-grounded`: faq.md has 8 to 12 questions, and each answer comes from the inputs, role-brief.md or 30-day-plan.md, or is marked [to confirm]. Check it by: Count the questions and match each answer to its source.
- `next-clear`: next-steps.md has headings How this works, Now, Today, Every week and If something slips. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the new-hire-onboarding autopilot. I am hiring a <role>. I will describe the job and my team.
