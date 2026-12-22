# Build a starter financial model

Turn what you know about your business into assumptions, three 12-month cases, key numbers and a workbook, as a draft for your accountant to review.

**For:** legal-finance · **Time:** 40 min · **Needs:** code execution, a spreadsheet library (openpyxl or similar) or LibreOffice, for the .xlsx

## Steps

1. **startup-financial-modeling** (wshobson): Write down every assumption behind the model, with a source for each, in plain words.
2. **startup-financial-modeling** (wshobson): Work out customers, revenue, costs and cash month by month for each case.
3. **startup-metrics-framework** (wshobson): Work out the key numbers (what your regulars bring in per month and per year, what a regular is worth over time, cost to win one) and what to ask a professional.
4. **xlsx** (anthropics): Build a workbook with the assumptions as inputs and the results by formula.

## Works better connected (optional)

- **Stripe**: Uses your real revenue and churn instead of estimates. Without it: Asks you for last month's totals.
- **Xero or QuickBooks export**: Uses your real costs and cash. Without it: Asks you for your main costs and cash in the bank.
- **Google Sheets**: Starts from the numbers you already track. Without it: Saves a new spreadsheet file.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four output files exist in ./financial-model-starter-output/ and are non-empty: assumptions.md, projections.md, metrics.md and financial-model.xlsx. Only if no spreadsheet tool could be installed (pip and venv both tried): financial-model.csv (assumptions and monthly rows together, with cell references; the person is told it is a table, not a spreadsheet with inputs) or, as a last resort, financial-model.xlsx.md starting 'SIMULATED:'. Check it by: Run ls -l ./financial-model-starter-output/ and confirm each file has size above 0; if a fallback was used, confirm the file's first line says so (head -1).
- `cases-and-months`: projections.md covers exactly three cases (cautious, middle, hopeful) and its base-case table has 12 monthly rows. Check it by: grep -ci for 'cautious', 'middle' and 'hopeful' in projections.md (each at least 1), then open the base-case table and count the month rows (must be 12).
- `quotes-verbatim`: Every quoted fragment in the Source column of assumptions.md appears word for word in the user's messages; no number, range or word the user did not type appears inside quote marks. An input the user changed reads: first said X, changed to Y after seeing the plan. Check it by: Extract each quoted string from assumptions.md (grep -o '"[^"]*"') and search for it in the user's input text with grep -F; any quote with no match is a fail.
- `skipped-marked`: Every input the user skipped or left blank appears in assumptions.md as 'not given [to confirm]' (where an approved example stands in: 'not given [to confirm]; EXAMPLE value used: X'). No [to confirm] marker sits on a value the user did provide. If the user was 'not sure' whether the one-off costs are already paid, a separate row reads 'whether fit-out is already paid: not sure [to confirm]' and states the other opening figure. Check it by: Compare the user's inputs (a to f, cash, existing sales) against assumptions.md with grep -n 'to confirm'; each skipped item must have the marker and each given item must not. For a 'not sure' cash timing, the marker must be on the separate paid-or-not row, not on the cash figure.
- `projection-check`: projections.md says 'Check by code' only if end cash was recomputed a second way and the two results are equal; otherwise it says 'Not checked'. Each case line states lowest cash with month, cash at month 12, above or below zero, and the monthly change. With no bank figure, 'change since start' replaces cash and the file says no bank figure was given. Check it by: Open projections.md, grep -n 'Check by code\|Not checked'; if 'Check by code', re-run the monthly sum from the assumptions.md values (python3) and compare to the month-12 cash (or change since start).
- `numbers-match`: Month-12 cash (or change since start) per case and the key numbers in metrics.md (MRR, ARR, LTV, LTV/CAC where defined) equal what the assumptions.md inputs produce, and the workbook's inputs and formulas give the same month-12 figure per case as projections.md. Check it by: Recompute MRR = regulars x monthly spend, ARR = MRR x 12 and LTV = spend / stop share from assumptions.md with python3. Open the workbook with openpyxl (or recalculate with LibreOffice) and compare month-12 per case to projections.md. If the file holds no calculated values and LibreOffice is absent, this passes when the yellow input cells equal assumptions.md, the month formulas reference them, and month 12 recomputed in python3 from those cells matches projections.md; state in the evidence that Excel's own calculation was not run.
- `workbook-formulas`: Where a real .xlsx was produced, the assumptions sheet has input cells and the monthly results sheet holds formulas (not typed numbers) that reference them, plus a 'first negative cash month' row per case. With no bank figure, rows are labelled 'change since start' instead of cash and that row reads 'cannot be worked out, bank figure not given'. Check it by: Load financial-model.xlsx with openpyxl (data_only=False) and count cells whose value starts with '='; confirm that count is above 0 on the results sheet and that the 'first negative cash month' row exists for each case. Skip only if a fallback file was used and says so.
- `disclaimer-present`: metrics.md contains a section 'Questions for your accountant or adviser' and ends with the line 'Draft starter model for a finance professional to review. Not financial advice.' Check it by: grep -n 'Questions for your accountant or adviser' metrics.md and run tail -n 3 metrics.md to confirm the final line.

## Try it

> Run the financial-model-starter autopilot. My business is <describe it>. Numbers I know: <price, cash, costs>. This is a draft for my accountant to review.
