# Turn an overwhelming to-do list into a calm week

Break a big to-do list into small steps, get a realistic one-week plan with an easy first task each day, and a gentle plan for a bad day.

**For:** everyday · **Time:** 20 min · **Needs:** nothing

## Steps

1. **interview-me** (addyosmani): Sort out what is fixed, how much time you really have, and the 3 things that matter most this week.
2. **planning-and-task-breakdown** (addyosmani): Split every item into small steps of 5 to 30 minutes, each with a clear finish line.
3. **i-have-adhd** (ayghri): Lay the steps across the week in a workable order, with an easy starter each day and a gentle plan for a bad day, and finish by naming the first job to do.

## Works better connected (optional)

- **Google Calendar**: Plans around your real appointments. Without it: Asks you for fixed dates and free time.
- **Notion, Linear or Todoist**: Starts from your real task list. Without it: Asks you to paste your to-do list.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: All three output files exist in the output folder and are non-empty: what-matters.md, small-steps.md, week-plan.md. Check it by: Run ls -l in the output folder and confirm each of the three files is listed with size above 0.
- `top-three-named`: what-matters.md names exactly 3 top priorities for the week, or every item if todo_list has fewer than 3, each taken from an item in the user's todo_list. Check it by: Open what-matters.md, count the items under the top-3 heading (expect 3, or the number of todo_list items if fewer), and match each to a todo_list item in the user's inputs.
- `step-length-and-finish`: Every step in small-steps.md has a time of 5 to 30 minutes and every item has a 'done looks like' line. Check it by: Open small-steps.md, list each step's minutes with grep, confirm all fall between 5 and 30, and confirm each todo item has one 'done looks like' line.
- `no-invented-facts`: Every place, person, date and routine in the three files comes from the user's inputs; anything unstated is marked [to confirm]. Calendar dates counted from the 'Plan starts:' line, and public holiday names marked [to confirm], are allowed. Check it by: Read the 'Plan starts:' line in what-matters.md and week-plan.md (they must match) and check each calendar date counts correctly from it; compare other places, people, dates and routines with the user's inputs and look for unmarked guesses.
- `fixed-dates-correct`: Each date or time the user gave that falls inside the plan's days appears in week-plan.md on the correct weekday and date, and any preparation step for it sits on an earlier day (or under 'Not this week' with the shortfall stated at the top). No prep step is needed if there is nothing to prepare or no earlier day. Given dates outside the plan are listed under 'Later dates'. Check it by: Open week-plan.md and the user's fixed_dates input; check each date inside the days after 'Plan starts:' appears on that day with any prep step earlier, and find each date outside them under 'Later dates'.
- `daily-starter-and-budget`: Each day in week-plan.md lists a starter under 10 minutes first, and its free-time budget steps total no more than the user's free time that day (30 minutes, marked as a guess, if free_time gives no number). 'Needs daytime' lines, steps in a stated daytime slot (which must fit it) and fixed appointments or shifts are not counted. No todo_list item is missing: each is on a day or under 'Needs daytime', 'Later dates' or 'Not this week'. Check it by: Open week-plan.md, read each day's starter minutes (expect under 10), add only the free-time budget steps, compare with 'Budget total: N min' and the free_time input, check daytime-slot steps fit their slot, and tick off every todo_list item.
- `bad-day-plan`: week-plan.md has a bad-day plan of exactly 3 one-action steps, with no phone calls in it. Check it by: Open week-plan.md, find the bad-day section, count its steps (expect 3) and grep for call or phone (expect none).
- `first-job-line`: The last lines of week-plan.md give a one-line result, the absolute output folder path, and 'Your first job:' matching the Day 1 starter. Check it by: Run tail on week-plan.md, confirm the three lines exist, the folder path starts with /, and the first-job text equals the Day 1 starter.

## Try it

> Run the plan-my-week autopilot. Here is everything on my to-do list, in any order: <paste it here>
