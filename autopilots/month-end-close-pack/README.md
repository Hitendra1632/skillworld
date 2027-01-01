# Get the month ready to close

Match the bank to the books, list everything still open, and pack the month for an accountant to review.

**For:** legal-finance · **Time:** 45 min · **Needs:** code execution

## Steps

1. **pandas-pro** (Jeffallan): Count both lists and check their totals.
2. **pandas-pro** (Jeffallan): Match the bank to the books, line by line.
3. **xlsx** (anthropics): List everything still open.
4. **doc-coauthoring** (anthropics): Pack the month for review.
5. **copywriting** (coreyhaines31): Write the questions for the client or owner.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are not empty. Check it by: Run test -s on each file.
- `every-line-once`: Every bank line and every book line given appears in exactly one row of matched-lines.csv with its amount unchanged. Check it by: Compare the ids and sums with the inputs, with code.
- `matched-equal`: Every row marked matched has a difference of 0. Check it by: Filter and sum with code.
- `gap-adds-up`: The sum of the difference column equals bank movement minus books movement in totals-check.csv, and close-pack.md shows that figure or 'not explained' with the rest. Check it by: Recompute with code.
- `open-listed`: Every row that is possible, bank only or books only is in open-items.csv once. Check it by: Compare row numbers.
- `marked-for-review`: The first line of close-pack.md is 'For an accountant to review. Not signed off.' and no file says the month is closed, posted or approved. Check it by: head -1; grep -niE 'closed|posted|approved' and read each hit.
- `no-account-numbers`: No file shows a full bank account or card number. Check it by: grep -nE '[0-9]{8,}' and read each hit.

## Try it

> Run the month-end-close-pack autopilot. I will attach the bank lines and the books for the month.
