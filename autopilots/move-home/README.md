# Move home without forgetting anything

Get a dated moving plan, a list of who needs your new address, a fair way to compare movers, a packing plan, a budget and messages ready to send.

**For:** everyday · **Time:** 40 min · **Needs:** nothing: you book, pay and send everything yourself; a tenancy agreement or mover quotes help if you have them

## Steps

1. **doc-coauthoring** (anthropics): Agree what the move is and what could go wrong.
2. **planning-and-task-breakdown** (addyosmani): Put every task on a date.
3. **xlsx** (anthropics): List everyone who needs your new address.
4. **xlsx** (anthropics): Compare movers fairly.
5. **planning-and-task-breakdown** (addyosmani): Plan the packing room by room.
6. **xlsx** (anthropics): Work out what the move costs.
7. **copywriting** (coreyhaines31): Write the messages you will need.
8. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All eight output files exist and are not empty. Check it by: Run test -s on each file.
- `plan-dated`: Every task in moving-plan.csv has a date that is not before today, or says 'do now', and the rows are in date order with 'do now' first. Check it by: Read the 'do by' column from top to bottom.
- `prices-honest`: Every amount in mover-comparison.csv and moving-budget.csv was given by the person or is calculated from such amounts (total, left); all others are blank, 'ask', [get quote] or [get price]. Check it by: List the amounts and find each in the input; recompute the total.
- `no-invented-rules`: No output file states a notice period or legal deadline that is not in the input; these say [check: ...] instead. Check it by: grep -niE 'notice|deadline|by law|legally' on all files and trace each hit to the input.
- `dates-match`: Every date in packing-plan.md and messages.md is in moving-plan.csv or in the input, using the latest move date the person gave. Check it by: List the dates in both files and find each one.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Moving week and After you move. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the move-home autopilot. I am moving from <town> to <town> around <date>.
