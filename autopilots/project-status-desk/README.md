# See where every project stands

See which client projects are late, who is waiting for whom, and get an honest update ready for each client.

**For:** freelancer · **Time:** 30 min · **Needs:** nothing

## Steps

1. **planning-and-task-breakdown** (addyosmani): List every project once.
2. **xlsx** (anthropics): Work out what is late and who is stuck.
3. **doc-coauthoring** (anthropics): Say who has to do what now.
4. **copywriting** (coreyhaines31): Write an honest update for each client.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `every-project`: Every project the person named is in projects.csv and status.csv exactly once. Check it by: Count the named projects and compare the ids.
- `late-from-dates`: Every status follows the date rule in the step: with today, due and last_news, late, due soon, on time and no news come out the same with code. Check it by: Recompute with code.
- `bad-news-first`: The first sentence of the update for every late project says it is late and gives the due date. Check it by: Read each late update.
- `stuck-has-name`: Every row that is stuck names who it waits for and since when, or [to confirm]. Check it by: Filter status.csv.
- `no-made-up-date`: Every new date in client-updates.md was given by the person, or is [NEW DATE]. Check it by: Trace each date.
- `not-sent`: client-updates.md says 'Drafts, not sent'. Check it by: grep the line.

## Try it

> Run the project-status-desk autopilot. I will paste my projects, the latest news and today's date.
