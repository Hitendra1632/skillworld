# Run notes: home-life-in-order 1.0.0

One full run with a made-up person, made-up emails and made-up money. The same AI played the person, did the work and checked it. Every verdict below is therefore a **self-check**, which is weaker than the separate checker the workflow asks for.

## Verdict per stage

| Stage | Verdict | First try |
|---|---|---|
| clear-my-inbox | PASS, 7 of 7 checks | passed |
| household-budget | PASS, 6 of 6 | passed |
| cancel-unused-subscriptions | PASS, 6 of 6, both runs | passed; run twice because the person said revise |
| plan-my-week | PASS, 8 of 8 | **failed** `daily-starter-and-budget`, passed after 1 retry |

**The failure:** the first week plan listed steps such as "Save the confirmation" without saying for which job. None of the 9 jobs could be found on a day. The job name now comes before every step.

**A checker mistake:** in stage 3 the checking script first flagged 14 correct amounts, because it read the full stop after a price as part of it. The stage 3 evidence had also been written before the script was run. The script was fixed, shown to catch a wrong amount put in on purpose, and the evidence was rewritten from its real result. The check itself was not changed.

## Awkward moments
- **A bill that does not match.** The email says energy is £142.60. The spending list says £118.00. The person was asked and said it is the same bill, gone up. It is counted once.
- **Only one month of spending.** Stage 3 asked for more and got October and November. That showed energy rising (£104.00, £104.00, £118.00) and the gym price going up.
- **Revise at gate 3.** The person remembered what an unknown charge was. The decisions, savings, cancel messages, tracker and next steps were redone. Possible savings went from £35.49 to £45.48 a month.

## Stop and resume
Stopped after gate 2. Stage 3 then started from STATE.md, the saved files and the new answers. It worked, because `spending.csv` keeps the dated lines. It was the same AI session, not a truly fresh one.

## Hand-over problems in the `goal` lines (version 1.0.0)
This run worked around all of these. The stage results would be worse if the lines were followed to the letter.

1. **Into household-budget: bills go missing.** The goal reads only `todo.csv`. A Direct Debit needs no action, so the £142.60 bill was only in `priorities.md`.
2. **Into household-budget: bills counted twice.** "Add only the ones the person confirms" adds the bill beside the line already in the list, and puts a yearly bill into one month. Worked out here: December's spending would be £2,654.65 instead of £2,002.05. Added rows would also fail `amounts-match` in stage 3, because they are not on a statement.
3. **Into cancel-unused-subscriptions: wrong kind of goal.** "Clear the StoreCard" is not an amount to save each month, which is what that stage asks for.
4. **Into cancel-unused-subscriptions: pasted lines.** The goal points at what the person pasted, which is gone in a new session. `spending.csv` has it. After "skip the next one" at gate 1 there are no lines at all.
5. **Into plan-my-week: appointments go missing.** The dentist and the lunch are in `calendar-suggestions.md`, which the goal does not name. The plan would miss them and still pass its checks.
6. **Into plan-my-week: no "This week" heading.** The `next-steps.md` from the subscriptions stage has Today, Next month and Every few months. Two jobs also came in twice.

### Suggested wording
- household-budget: "Show the bills and amounts in clear-my-inbox/priorities.md and todo.csv. Ask if each is new, yearly, one-off or a line already in spending: then use the new amount and count it once. Ask for income, spending, debts and goal; never estimate them. Not financial advice."
- cancel-unused-subscriptions: "Use the dated rows in household-budget/spending.csv as statements. If there are none, or under two months, ask for more: one month cannot show what repeats. Ask for country, usage and a monthly amount to save. The person cancels."
- plan-my-week: "Feed clear-my-inbox/todo.csv and the Today and This week tasks in both next-steps.md files to todo_list: merge repeats, strike out what is done. Dates in calendar-suggestions.md and money-calendar.md go to fixed_dates. Ask for free_time."
- Add `calendar-suggestions.md` to the first stage's `saves`, and `money-brief.md` to the second's.

One gap no goal line covers: the budget is not updated after the cancellations. The next steps tell the person to do it.

## Not tested
- A separate, independent checker, and a real person's answers.
- Skipping a stage at a gate, a "no" to "Is this what you wanted?", and a second retry.
- Calendar or task-list connections, the live progress log, choosing models per step, and a personal settings file.
- Real bank files or PDFs. The lines were pasted text.
- Real cancellation pages. Nothing was looked up, sent, paid or cancelled.
- The skills in full. The steps followed each autopilot's own instructions. Only `i-have-adhd` was read in full and `humanizer` in part; the other skills were opened only at the top or not at all, and small scripts made the sheets.

## Changed after this run

The hand-over instructions between the steps were reworded from the problems found here. The new wording has not had its own run yet.
