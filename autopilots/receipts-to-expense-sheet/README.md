# Turn receipts into an expense sheet for your accountant

Paste your receipts and invoices and get a sorted expense sheet, a list of problems to fix, monthly totals and a note for your accountant.

**For:** everyday · **Time:** 30 min · **Needs:** your receipts or invoices, as pasted text, PDFs or clear photos

## Steps

1. **pdf** (anthropics): Read every receipt and copy down what it says.
2. **xlsx** (anthropics): Put every receipt into one sheet with a category.
3. **pandas-pro** (Jeffallan): List everything that needs your attention.
4. **xlsx** (anthropics): Total your spending by month and category.
5. **doc-coauthoring** (anthropics): Write a short cover note for your accountant.
6. **doc-coauthoring** (anthropics): Tell you what to do now and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `every-document-listed`: Every document given has one id in receipts-log.md and one row in expenses.csv. Check it by: Count the documents in the input and compare with the ids in both files.
- `values-match`: Every amount and date in expenses.csv appears in the source document, or was given by the person and the note says so, or is blank or [to confirm]. Check it by: Compare each row with its source document; date format and the minus sign on refunds may differ.
- `totals-add-up`: Each total in monthly-summary.csv equals the sum of counted rows in expenses.csv for that month, currency and category. Check it by: Recompute with a short script or add the rows by hand.
- `gaps-listed`: Every row with a blank or [to confirm] date, supplier, amount or currency, or counted 'no', has its id in problems.md. Check it by: Compare ids between expenses.csv and problems.md.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the receipts-to-expense-sheet autopilot. I will paste or attach my receipts.
