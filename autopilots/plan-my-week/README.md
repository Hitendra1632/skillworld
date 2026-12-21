# Turn an overwhelming to-do list into a calm week

Break a big to-do list into small steps, get a realistic one-week plan with an easy first task each day, and a gentle plan for a bad day.

**For:** everyday · **Time:** 20 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Sort out what is fixed, how much time you really have, and the 3 things that matter most this week.
2. **planning-and-task-breakdown** (addyosmani): Split every item into small steps of 5 to 30 minutes, each with a clear finish line.
3. **i-have-adhd** (ayghri): Lay the steps across the week in a workable order, with an easy starter each day and a gentle plan for a bad day, and finish by naming the first job to do.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: All three output files exist in the output folder and are non-empty: what-matters.md, small-steps.md, week-plan.md. Check it by: Run ls -l in the output folder and confirm each of the three files is listed with size above 0.
- `top-three-named`: what-matters.md names exactly 3 top priorities for the week, each taken from an item in the user's todo_list. Check it by: Open what-matters.md, count the items under the top-3 heading (expect 3), and match each to a todo_list item in the user's inputs.
- `step-length-and-finish`: Every step in small-steps.md has a time of 5 to 30 minutes and every item has a 'done looks like' line. Check it by: Open small-steps.md, list each step's minutes with grep, confirm all fall between 5 and 30, and confirm each todo item has one 'done looks like' line.
- `no-invented-facts`: Every place, person, date and routine in the three files comes from the user's inputs; anything unstated is marked [to confirm]. Check it by: Compare each named place, person and date in the files against the user's inputs; grep for unmarked guesses (for example school, guest or shop-opening assumptions with no [to confirm]).
- `fixed-dates-correct`: Every fixed date or time the user gave (deadline, appointment, shift, arrival) appears in week-plan.md on the correct weekday and date, and dated items are scheduled the day before. Check it by: Open week-plan.md and the user's fixed_dates input, and check each given date and time appears on the matching day, with its prep step the day earlier.
- `daily-starter-and-budget`: Each day in week-plan.md has a starter under 10 minutes listed first, and each day's total minutes does not exceed the user's stated free time (30 minutes a day if none was given, marked as a guess). Check it by: Open week-plan.md, read each day's starter minutes (expect under 10) and add the day's step minutes; compare the total with the free_time input.
- `bad-day-plan`: week-plan.md has a bad-day plan of exactly 3 one-action steps, with no phone calls in it. Check it by: Open week-plan.md, find the bad-day section, count its steps (expect 3) and grep for call or phone (expect none).
- `first-job-line`: The last lines of week-plan.md give a one-line result, the absolute output folder path, and 'Your first job:' matching the Day 1 starter. Check it by: Run tail on week-plan.md, confirm the three lines exist, the folder path starts with /, and the first-job text equals the Day 1 starter.

## Try it

> Run the plan-my-week autopilot. Here is everything on my to-do list, in any order: <paste it here>
