# Plan a week of meals and one shopping list

Get dinners that fit your people and your time, an ingredient check against food rules, one shopping list and a prep plan.

**For:** everyday · **Time:** 25 min · **Needs:** nothing: you shop and cook yourself

## Steps

1. **doc-coauthoring** (anthropics): Note who eats and what is off the table.
2. **planning-and-task-breakdown** (addyosmani): Choose dinners that fit the week.
3. **doc-coauthoring** (anthropics): Check every ingredient against the food rules.
4. **xlsx** (anthropics): Make one shopping list.
5. **planning-and-task-breakdown** (addyosmani): Plan any cooking ahead.
6. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `days-covered`: meal-plan.md has a dinner for every day the person asked for. Check it by: Compare the table with the days input.
- `rules-kept`: No meal contains a listed allergen, and no portion served to a person contains a food they avoid. Check it by: Read every ingredient against meal-brief.md.
- `list-complete`: Every ingredient in meal-plan.md, except water, is in shopping-list.csv or is food the person said they have. Check it by: Compare the two ingredient lists.
- `labels-warning`: allergen-check.md says to read packet labels. Check it by: Run grep -i 'label' allergen-check.md.
- `next-clear`: next-steps.md has headings How this works, Before you shop, Today, During the week and Next week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the plan-weekly-meals autopilot. I will tell you who I cook for.
