# Plan an event without forgetting anything

Get a plan with deadlines, a budget sheet, a guest list, invitation messages, a timed schedule for the day and a backup plan.

**For:** anyone · **Time:** 40 min · **Needs:** nothing: you book, pay and invite people yourself; with web search Claude can also look up public venue pages

## Steps

1. **doc-coauthoring** (anthropics): Agree what the event is and what matters.
2. **planning-and-task-breakdown** (addyosmani): Work backwards into tasks with dates.
3. **xlsx** (anthropics): See where the money goes.
4. **xlsx** (anthropics): Track who is coming.
5. **copywriting** (coreyhaines31): Write the invitations and reminders.
6. **doc-coauthoring** (anthropics): Plan the day itself.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `tasks-dated`: Every row in timeline.md has a due date, a 'weeks before' value, 'now' or 'after the event'. Check it by: Read the table.
- `costs-labelled`: Every budget.csv row other than TOTAL has status quoted, estimate or unknown, and each 'quoted' amount matches the person's quotes. Check it by: Compare rows with the inputs.
- `total-adds-up`: The TOTAL row equals the sum of the other rows' amounts. Check it by: Sum the amount column without TOTAL.
- `messages-short`: Each message in invitations.md is under 80 words. Check it by: Count the words of each message.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Before the day and After. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the plan-an-event autopilot. I will tell you what I am organising.
