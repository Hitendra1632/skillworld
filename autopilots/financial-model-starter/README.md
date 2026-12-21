# Build a starter financial model

Turn what you know about your business into assumptions, three 12-month cases, key numbers and a workbook, as a draft for your accountant to review.

**For:** legal-finance · **Time:** 40 min · **Needs:** code execution, a spreadsheet library (openpyxl or similar) or LibreOffice, for the .xlsx

## Steps

1. **startup-financial-modeling** (wshobson): Write down every assumption behind the model, with a source for each, in plain words.
2. **startup-financial-modeling** (wshobson): Work out customers, revenue, costs and cash month by month for each case.
3. **startup-metrics-framework** (wshobson): Work out the key numbers (what your regulars bring in per month and per year, what a regular is worth over time, cost to win one) and what to ask a professional.
4. **xlsx** (anthropics): Build a workbook with the assumptions as inputs and the results by formula.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files exist in ./financial-model-starter-output/ and are non-empty: assumptions.md, projections.md, metrics.md and financial-model.xlsx (or its fallback financial-model.csv, or financial-model.xlsx.md starting 'SIMULATED:'). Check it by: Run ls -l ./financial-model-starter-output/ and confirm each file has size above 0; if a fallback was used, confirm the file's first line says so (head -1).
- `cases-and-months`: projections.md covers exactly three cases (cautious, middle, hopeful) and its base-case table has 12 monthly rows. Check it by: grep -ci for 'cautious', 'middle' and 'hopeful' in projections.md (each at least 1), then open the base-case table and count the month rows (must be 12).
- `quotes-verbatim`: Every quoted fragment in the Source column of assumptions.md appears word for word in the user's inputs; no number, range or word the user did not type appears inside quote marks. Check it by: Extract each quoted string from assumptions.md (grep -o '"[^"]*"') and search for it in the user's input text with grep -F; any quote with no match is a fail.
- `skipped-marked`: Every input the user skipped or left blank appears in assumptions.md as 'not given [to confirm]', and no [to confirm] marker sits on a value the user did provide. Check it by: Compare the user's inputs (a to f, cash, existing sales) against assumptions.md with grep -n 'to confirm'; each skipped item must have the marker and each given item must not.
- `projection-check`: projections.md says 'Check by code' only if end cash was recomputed a second way and the two results are equal; otherwise it says 'Not checked'. Each case line states lowest cash with month and cash at month 12. Check it by: Open projections.md, grep -n 'Check by code\|Not checked'; if 'Check by code', re-run the monthly cash sum from the assumptions.md values (python3) and compare to the month-12 figure.
- `numbers-match`: Month-12 cash per case and the key numbers in metrics.md (MRR, ARR, LTV, LTV/CAC where defined) equal what the assumptions.md inputs produce, and the workbook's month-12 cash per case equals projections.md. Check it by: Recompute MRR = regulars x monthly spend, ARR = MRR x 12 and LTV = spend / stop share from assumptions.md with python3; open the workbook with openpyxl (or LibreOffice recalculation) and compare month-12 cash per case to projections.md.
- `workbook-formulas`: Where a real .xlsx was produced, the assumptions sheet has input cells and the monthly results sheet holds formulas (not typed numbers) that reference them, plus a 'first negative cash month' row per case. Check it by: Load financial-model.xlsx with openpyxl (data_only=False) and count cells whose value starts with '='; confirm that count is above 0 on the results sheet and that the 'first negative cash month' row exists for each case. Skip only if a fallback file was used and says so.
- `disclaimer-present`: metrics.md contains a section 'Questions for your accountant or adviser' and ends with the line 'Draft starter model for a finance professional to review. Not financial advice.' Check it by: grep -n 'Questions for your accountant or adviser' metrics.md and run tail -n 3 metrics.md to confirm the final line.

## Try it

> Run the financial-model-starter autopilot. My business is <describe it>. Numbers I know: <price, cash, costs>. This is a draft for my accountant to review.
