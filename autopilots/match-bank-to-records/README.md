# Match your bank to your records each month

Paste a month of bank lines and your own list of sales and costs. See what matches, what is missing on either side, and whether the balance adds up.

**For:** freelancer · **Time:** 30 min · **Needs:** your bank lines and your own list of invoices and costs for the same month, as pasted text, CSV or a spreadsheet

## Steps

1. **xlsx** (anthropics): Put the bank lines in one clean sheet.
2. **xlsx** (anthropics): Put your own records in one clean sheet.
3. **pandas-pro** (Jeffallan): Match the two sheets.
4. **doc-coauthoring** (anthropics): List what is still open and what to do.
5. **xlsx** (anthropics): Check that the balance adds up.
6. **doc-coauthoring** (anthropics): Write a one-page summary of the month.
7. **doc-coauthoring** (anthropics): Tell you what to do now and each month.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `every-line-kept`: Every bank line given has one row in bank-lines.csv and every record given has one row in record-lines.csv, with the same amount apart from the plus or minus sign, or as the person later corrected it, or [to confirm]. Check it by: Count the lines in the input and compare counts and amounts with both files.
- `ids-used-once`: Every bank id with in period 'yes' and every record id appears in exactly one row of matches.csv. Check it by: Collect the ids with a short script and look for missing or repeated ones.
- `matched-equal`: Every row with status matched has a difference of zero, and each difference equals bank amount minus record amount where both exist. Check it by: Recompute with a short script.
- `open-listed`: Every row with status possible, bank only or record only in matches.csv has its ids in open-items.md. Check it by: Compare the ids in both files.
- `balance-honest`: In balance-check.csv, start balance plus money in plus money out equals the worked-out end balance, and the difference is shown; with a balance not given it says 'cannot check'. Check it by: Recompute from bank-lines.csv.
- `no-account-numbers`: No output file shows a full bank account or card number. Check it by: grep -nE '([0-9][ -]?){8,19}' on all output files and read each hit; dates, amounts and invoice numbers are fine.
- `next-clear`: next-steps.md has headings How this works, Today, This week and Every month. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the match-bank-to-records autopilot. I will paste my bank lines and my own records for one month.
