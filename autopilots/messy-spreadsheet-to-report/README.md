# Turn a messy spreadsheet into a clear report

Find what is wrong in a messy spreadsheet, clean it with your approval, and get a summary workbook and a short report that answers your question.

**For:** anyone · **Time:** 30 min · **Needs:** code execution, a spreadsheet or CSV file

## Steps

1. **pandas-pro** (Jeffallan): Look through the data and list every problem, with a plain-language proposed fix for each, then restate your question and get approval.
2. **pandas-pro** (Jeffallan): Apply the approved fixes and save a clean copy; the original file stays untouched.
3. **xlsx** (anthropics): Build a summary workbook with totals that update by formula.
4. **doc-coauthoring** (anthropics): Write a one-page report that answers the question and lists what to fix at the source.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files exist in the output folder and are non-empty: data-issues.md, cleaned-data.csv, summary.xlsx (or summary.xlsx.md starting 'SIMULATED:' if the fallback was used), report.md. Check it by: Run ls -l in the output folder and confirm each of the four names is present with size above 0 bytes; if summary.xlsx is absent, head -1 summary.xlsx.md must start with 'SIMULATED:'.
- `approval-recorded-on-disk`: data-issues.md does not contain the text '(awaiting approval)' and its Approved choices block holds the person's own quoted words. Check it by: Run grep -c 'awaiting approval' data-issues.md (expect 0) and read the Approved choices block to confirm it contains a quoted reply, not an empty block.
- `no-unmarked-guesses`: data-issues.md opens with the line explaining that [to confirm] means a guess and lists at most 8 issue rows. Check it by: Read the first lines of data-issues.md for the '[to confirm] means I am guessing' sentence, and count the numbered issue rows in the table (expect 8 or fewer).
- `cleaned-csv-shape`: cleaned-data.csv has exactly the header Date,Store,Product,Units,Revenue and every Revenue value has two decimals. Check it by: Run head -1 cleaned-data.csv and compare to Date,Store,Product,Units,Revenue; run python3 to read the CSV and assert every Revenue matches ^\d+\.\d{2}$.
- `row-counts-reconcile`: Rows in the original input file equal rows in cleaned-data.csv plus rows on the 'Left out' sheet of summary.xlsx (adjusted for any duplicates the approved fixes merged and any header rows). Check it by: Count data rows in the user's input file and in cleaned-data.csv with python3, count rows on the 'Left out' sheet with openpyxl, and confirm the three numbers reconcile with the approved choices in data-issues.md.
- `workbook-totals-by-formula`: summary.xlsx contains a cleaned-data sheet, separate totals sheets using formulas (not typed numbers), a products sheet, and a 'Left out' sheet with the columns File line, date, store, product, why left out, Effect if put back. Check it by: Open summary.xlsx with openpyxl (data_only=False) and list sheet names and the 'Left out' header row; confirm at least one cell on each totals sheet starts with '='; if only summary.xlsx.md exists, confirm its first line starts 'SIMULATED:'.
- `report-numbers-match-data`: Every top shop and top product figure named in report.md matches totals recomputed from cleaned-data.csv. Check it by: Run python3 with csv to sum Revenue by Store and by Product in cleaned-data.csv, then compare the winners and amounts quoted on line 1 and in the body of report.md; any mismatch fails.
- `report-format-and-honesty`: report.md is about 25 lines, uses a dated period like 'in this file (1 to 7 March 2026)' with no 'this week', ends with 'Draft for you to check before using for decisions.', and states that summary.xlsx was checked for structure only or that no Excel file was built. Check it by: Run wc -l report.md (expect roughly 20 to 30), grep -ci 'this week' report.md (expect 0), tail -1 report.md for the exact closing sentence, and grep for 'checked for structure' or 'No Excel file was built here'.

## Try it

> Run the messy-spreadsheet-to-report autopilot. My file is <path>. I want to know: <your question>.
