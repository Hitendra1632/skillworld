# Find and cancel the subscriptions you are wasting money on

Paste your bank or card lines and get every repeating charge, what it costs a year, what to cancel and how to prove you cancelled.

**For:** everyday · **Time:** 30 min · **Needs:** your bank or card statement lines, as pasted text, CSV or PDF; you cancel everything yourself

## Steps

1. **pdf** (anthropics): Pick out every charge that repeats.
2. **xlsx** (anthropics): Put them in one sheet with the yearly cost.
3. **doc-coauthoring** (anthropics): Decide what to keep and what to cancel.
4. **copywriting** (coreyhaines31): Show how to cancel each one and what to say.
5. **xlsx** (anthropics): Total what you would save.
6. **xlsx** (anthropics): Make a sheet to follow each cancellation.
7. **doc-coauthoring** (anthropics): Tell you what to do now and later.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `amounts-match`: Every charge amount and date in charges-found.md, and each amount and last_charged in subscriptions.csv, appears in the statements (yearly_cost is calculated). Check it by: Compare each row with the pasted or attached lines.
- `every-row-decided`: Every name in subscriptions.csv appears in decisions.md as keep, cancel, cheaper plan or unsure. Check it by: Match names between the two files.
- `totals-add-up`: Each total in savings.md equals the sum of yearly_cost, per currency, over status 'repeating' rows (all, cancel, unsure); cheaper-plan savings equal old yearly_cost minus the stated new yearly cost. Check it by: Recompute with a short script or by hand.
- `tracker-matches`: cancel-tracker.csv has its header and one row for each item marked cancel or cheaper plan in decisions.md. Check it by: Count and match the names.
- `next-clear`: next-steps.md has headings What happens now, Today, Next month and Every few months. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the cancel-unused-subscriptions autopilot. I will paste my bank and card lines with numbers covered.
