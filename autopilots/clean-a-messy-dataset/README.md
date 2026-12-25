# Clean a messy dataset

Agree the quality rules, clean a copy of your data, and get a log of every change plus a pass or fail report.

**For:** developer · **Time:** 30 min · **Needs:** code execution, a CSV, spreadsheet or read-only table

## Steps

1. **data-quality-frameworks** (wshobson): Profile the data and write numbered pass or fail rules.
2. **pandas-pro** (Jeffallan): Clean a copy by the approved rules.
3. **pandas-pro** (Jeffallan): List every dropped row and changed cell with its reason.
4. **data-quality-frameworks** (wshobson): Re-run every rule on the cleaned data and report pass or fail.
5. **dataset-curation** (wshobson): Write a short card so the next person knows what this data is.

## Works better connected (optional)

- **Google Sheets**: Reads the live sheet, so you skip the export. Without it: Asks you to download the sheet as CSV and attach it.
- **Your database (read-only)**: Profiles the real table and its column types. Without it: Asks you to export the table as CSV.
- **Airtable**: Reads the base you name with its field types. Without it: Asks you to export the view as CSV.

## Done when

Every check must hold before the job counts as done:

- `cleaned-exists`: cleaned-data.csv exists, parses as CSV and has a source_row column with no repeated number. Check it by: read it with a CSV parser
- `original-untouched`: The SHA-256 of the input data file (input-snapshot.csv for a connected sheet or table) equals the one recorded in data-rules.md. Check it by: shasum -a 256 on the input file and compare
- `rows-reconciled`: Input data rows equal cleaned-data.csv rows plus the rows marked dropped in change-log.csv, and no source_row is in both. Check it by: count both files with a CSV parser and compare the source_row sets
- `every-change-logged`: Each cell that differs between the input and cleaned-data.csv, and each missing row, has a change-log.csv line with a non-empty rule and reason. Check it by: script a cell by cell comparison by source_row and look each difference up in change-log.csv
- `no-invented-values`: No cell that was empty in the input is filled in cleaned-data.csv unless its change-log.csv line names an approved rule that derives it from other data. Check it by: compare empty input cells to the output
- `report-per-rule`: quality-report.md gives PASS or FAIL for every rule number in data-rules.md, and the verdicts match a fresh run of the rules on cleaned-data.csv. Check it by: list the rule numbers in both files, then re-run the checks

## Try it

> Run the clean-a-messy-dataset autopilot on: <file or table>
