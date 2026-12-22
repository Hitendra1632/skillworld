# RUN-NOTES: clean-a-messy-dataset

All input is made up. Run by hand following the five steps, with Python 3 standard library (pandas is not installed here, so `how` allows the csv module). The approval at the first checkpoint is simulated.

## done_when checks tested with tools
- cleaned-exists: PASS (csv module parse; source_row unique, asserted in check.py).
- original-untouched: PASS (`shasum -a 256 orders.csv` equals the value in data-rules.md).
- rows-reconciled: PASS (check.py: 11 in = 10 out + 1 dropped).
- every-change-logged: PASS (check.py cell by cell comparison).
- no-invented-values: PASS (check.py asserts no empty input cell was filled).
- report-per-rule: PASS (R1 to R7 in both files; counts match the check.py run).

## Not tested
Google Sheets, database and Airtable connections (no accounts). The skills' own tools (Great Expectations, pandas) were not run.
