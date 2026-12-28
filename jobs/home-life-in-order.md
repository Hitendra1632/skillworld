# skillworld job: Get my home life in order

Workflow `home-life-in-order`, version 1.0.0.

Clear the inbox, build a budget that adds up, cancel what you do not use and end with one calm plan for the week. This is several jobs in a row (1 week, about 30 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Clear the inbox. Use `worry` only to choose which emails to start with. Ask for emails, today and tone. Private numbers stay out.
   - Use job `clear-my-inbox`.
   STOP and ask: Continue, revise, or skip the next one (sort out the money)?
2. Sort out the money. Show the bills and amounts in clear-my-inbox/priorities.md and todo.csv. Ask if each is new, yearly, one-off or a line already in spending: then use the new amount and count it once. Ask for income, spending, debts and goal; never estimate them. Not financial advice.
   - Use job `household-budget`.
   STOP and ask: Continue, revise, or skip the next one (cancel what is not used)?
3. Cancel what is not used. Use the dated rows in household-budget/spending.csv as statements. If there are none, or under two months, ask for more: one month cannot show what repeats. Ask for country, usage and a monthly amount to save. The person cancels.
   - Use job `cancel-unused-subscriptions`.
   STOP and ask: Continue, revise, or skip the next one (plan the week)?
4. Plan the week. Feed clear-my-inbox/todo.csv and the Today and This week tasks in both next-steps.md files to todo_list: merge repeats, strike out what is done. Dates in calendar-suggestions.md and money-calendar.md go to fixed_dates. Ask for free_time.
   - Use job `plan-my-week`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
