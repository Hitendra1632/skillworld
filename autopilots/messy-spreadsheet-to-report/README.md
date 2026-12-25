# Turn a messy spreadsheet into a clear report

Find what is wrong in a messy spreadsheet, clean it with your approval, and get a summary workbook and a short report that answers your question.

**For:** anyone · **Time:** 30 min · **Needs:** code execution, a spreadsheet or CSV file

## Steps

1. **pandas-pro** (Jeffallan): Look through the data and list every problem, with a plain-language proposed fix for each, then restate your question and get approval.
2. **pandas-pro** (Jeffallan): Apply the approved fixes and save a clean copy; the original file stays untouched.
3. **xlsx** (anthropics): Build a summary workbook with totals that update by formula.
4. **doc-coauthoring** (anthropics): Write a one-page report that answers the question and lists what to fix at the source.

## Works better connected (optional)

- **Google Sheets**: Reads the live sheet instead of an export. Without it: Uses the file you attach.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files exist in the output folder and are non-empty: data-issues.md, cleaned-data.csv, summary.xlsx (or summary.xlsx.md starting 'SIMULATED:' if the fallback was used), report.md. Check it by: Run ls -l in the output folder and confirm each of the four names is present with size above 0 bytes; if summary.xlsx is absent, head -1 summary.xlsx.md must start with 'SIMULATED:'.
- `approval-recorded-on-disk`: data-issues.md does not contain the text '(awaiting approval)' and its Approved choices block holds the person's own quoted words. Check it by: Run grep -c 'awaiting approval' data-issues.md (expect 0) and read the Approved choices block to confirm it contains a quoted reply, not an empty block.
- `no-unmarked-guesses`: data-issues.md opens with the line explaining that [to confirm] means a guess, and its table has one numbered row per kind of problem found. Check it by: Read the first lines of data-issues.md for the '[to confirm] means I am guessing' sentence; profile the input file with python3 (blanks, duplicates, mixed formats, spelling variants) and confirm each kind found appears in the table.
- `cleaned-csv-shape`: The header of cleaned-data.csv matches the input's column names (trimmed), except for renames or removals approved in data-issues.md, and every non-blank value in a money column has two decimals. Check it by: With python3, read the input header (for .xlsx use openpyxl if installed, else zipfile on the sheet XML) and the header of cleaned-data.csv and compare them; assert every non-blank value in each money column matches ^-?\d+\.\d{2}$.
- `row-counts-reconcile`: Rows in the original input file equal rows in cleaned-data.csv plus left-out rows (adjusted for any duplicates the approved fixes merged and any header rows). Check it by: Count data rows in the input file and cleaned-data.csv with python3. Count 'Left out' sheet rows with openpyxl if installed, else from the sheet XML with python3 zipfile; if only summary.xlsx.md exists, count the '- File line' bullets under '## Left out'. Reconcile with the approved choices in data-issues.md.
- `workbook-totals-by-formula`: summary.xlsx has a cleaned-data sheet, at least one totals sheet using formulas (not typed numbers), and a 'Left out' sheet with File line, the row's original columns, why left out and Effect if put back; or, if the fallback was used, summary.xlsx.md starts 'SIMULATED:' and has a '## Left out' section. Check it by: List sheet names, the 'Left out' header and totals-sheet formulas with openpyxl (data_only=False) if installed, else read the workbook XML with python3 zipfile (formulas are <f> elements). If only summary.xlsx.md exists, run head -1 and grep '## Left out' on it.
- `report-numbers-match-data`: Every total and winner quoted in report.md matches a recomputation from cleaned-data.csv of the measure it names (revenue, units, row count and so on), and if the question asks about a measure, line 1 uses that measure. Check it by: Recompute each quoted measure and grouping from cleaned-data.csv with python3 and compare figures and winners on line 1 and in the body; compare left-out effects with data-issues.md. Any mismatch fails.
- `report-format-and-honesty`: report.md has at most 30 non-blank lines, never says 'this week', gives any data period as 'in this file (...)', ends with 'Draft for you to check before using for decisions.', and says summary.xlsx was checked for structure only or that no Excel file was built. Check it by: Run grep -c . report.md (expect 30 or fewer), grep -ci 'this week' report.md (expect 0), tail -1 report.md for the exact closing sentence, grep for 'checked for structure' or 'No Excel file was built here', and read any period stated.

## Try it

> Run the messy-spreadsheet-to-report autopilot. My file is <path>. I want to know: <your question>.
