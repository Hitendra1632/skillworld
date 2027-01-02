# Check bills before you pay

Check the bills that came in for doubles, changed amounts and new bank details, and get one clear list to say yes or no to.

**For:** legal-finance · **Time:** 30 min · **Needs:** nothing

## Steps

1. **pdf** (anthropics): Write down every bill once.
2. **xlsx** (anthropics): Look for doubles, changes and new bank details.
3. **xlsx** (anthropics): Make one list to decide on.
4. **doc-coauthoring** (anthropics): Write down what was decided and what is open.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `each-bill-once`: Every bill the person gave (a reminder counts with its bill) has exactly one row in bills.csv, bill-checks.csv and approval-queue.csv. Check it by: Count the bills and compare the ids.
- `amounts-match`: Every amount, due date and bill number equals the bill, and every total adds up. Check it by: Compare with the bills; recompute with code.
- `bank-flagged`: Every bill whose bank details are new, changed or cannot be compared says 'Call them on a number you already have' and is 'hold' unless 'called' has the person's own words that the supplier confirmed them, or 'decision' has their yes to pay only the details they already had. Check it by: Filter the rows.
- `no-full-account`: No file shows more than the last four digits of a bank account or card. Check it by: grep -nE '[0-9]{6,}' and read each hit; bill numbers are fine.
- `decision-theirs`: Every decision is empty, starts with 'hold', or is the person's own words, and no flagged bill was approved by 'yes to all'. Check it by: Compare with the chat.
- `nothing-paid`: payment-note.md starts with 'Nothing was paid. You pay in your own bank.' and no file says a bill is paid, unless the person said so. Check it by: head -1; grep -ni 'paid' and read each hit.

## Try it

> Run the bills-to-approve autopilot. I will attach the bills and tell you what I usually pay.
