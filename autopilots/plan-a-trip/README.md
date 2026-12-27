# Plan a trip without forgetting anything

Get travel and area options, a day-by-day plan, a trip budget, a booking checklist and a packing list.

**For:** everyday · **Time:** 40 min · **Needs:** nothing: you book and pay yourself; with web search Claude can also look up public pages for times and prices

## Steps

1. **doc-coauthoring** (anthropics): Agree what the trip is and what matters.
2. **doc-coauthoring** (anthropics): Compare ways to get there and areas to stay.
3. **planning-and-task-breakdown** (addyosmani): Plan each day at a human pace.
4. **xlsx** (anthropics): See what the trip costs.
5. **planning-and-task-breakdown** (addyosmani): List what to book and check, in order.
6. **doc-coauthoring** (anthropics): Make a packing list that fits this trip.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `all-days`: itinerary.md has one heading for every day of the trip, travel days included. Check it by: Count day headings against the dates in trip-brief.md.
- `costs-labelled`: Every budget.csv row other than TOTAL has status paid, quoted, estimate or unknown. Check it by: Read the status column.
- `total-adds-up`: The budget.csv TOTAL equals the sum of the other amounts. Check it by: Sum the amount column without TOTAL using code.
- `prices-honest`: Every price or time in options.md has a link to a page or the words 'rough, check'. Check it by: Read each figure in options.md.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Before you go and While away. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the plan-a-trip autopilot. I will tell you where I want to go.
