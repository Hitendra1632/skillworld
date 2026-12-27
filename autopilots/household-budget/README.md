# Make a household budget you can keep

Sort your spending, set a monthly budget that adds up, plan one debt or saving goal and see when bills leave.

**For:** everyday · **Time:** 35 min · **Needs:** your income and a few weeks of spending, pasted or listed; remove account and card numbers first

## Steps

1. **doc-coauthoring** (anthropics): Write down your money picture and aim.
2. **xlsx** (anthropics): Sort your spending into groups.
3. **xlsx** (anthropics): Set a monthly budget that adds up.
4. **xlsx** (anthropics): Plan the debt or saving goal.
5. **planning-and-task-breakdown** (addyosmani): Know what leaves your account when.
6. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `only-your-rows`: Every row in spending.csv matches a line the person gave. Check it by: Compare rows with the spending input.
- `budget-adds-up`: In budget.csv, LEFT OVER equals the income figure in money-brief.md (the lowest, if it varies) minus the planned total. Check it by: Recompute with code.
- `no-account-numbers`: No output file contains an account or card number, including one split by spaces or hyphens. Check it by: Search every output for long digit runs, ignoring spaces and hyphens inside them; dates and amounts do not count.
- `goal-affordable`: No month in goal-plan.csv pays or saves more than the planned debt and savings amounts in budget.csv plus LEFT OVER (counted as zero if negative). Check it by: Compare goal-plan.csv with budget.csv.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Each month and If it goes wrong. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the household-budget autopilot. I will paste my income and spending.
