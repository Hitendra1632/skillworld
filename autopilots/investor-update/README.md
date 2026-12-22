# Investor update

Turn your monthly numbers into a clear update with a metrics sheet and a PDF.

**For:** founder · **Time:** 30 min · **Needs:** code execution

## Steps

1. **startup-metrics-framework** (wshobson): Calculate the key startup metrics and what they mean.
2. **xlsx** (anthropics): Put the numbers and metrics into a tidy spreadsheet.
3. **doc-coauthoring** (anthropics): Write the investor update: headline, numbers, wins, problems, asks.
4. **pdf** (anthropics): Produce a one-to-two page PDF of the update.

## Works better connected (optional)

- **Stripe**: Uses your real revenue and churn instead of typed figures. Without it: Asks you to paste this month's totals.
- **Xero or QuickBooks export**: Uses real spend and cash. Without it: Asks you for spend and cash in the bank.
- **Google Sheets**: Adds to the metrics sheet you already keep. Without it: Saves a new spreadsheet file.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four outputs exist and are non-empty: metrics.md, metrics.xlsx, investor-update.md, investor-update.pdf (metrics.csv may replace metrics.xlsx, and the PDF may be absent, only where a step's stated fallback was used). Check it by: Run ls -l in the output folder and confirm each listed file has size above 0; if a fallback applied, confirm the run summary states it.
- `no-stray-files`: The output folder holds no venv, helper scripts or drafts: only the four outputs (or metrics.csv), autopilot-run.json and earlier copies of those outputs. Check it by: Run ls -A on the output folder and confirm every entry is one of the four outputs, metrics.csv under the stated fallback, autopilot-run.json, or a dated or numbered earlier copy of one of those outputs.
- `no-unmarked-gaps`: Every figure that was not supplied in the user's inputs appears only as [to confirm] or 'not computed' and no invented figure appears in investor-update.md. Check it by: Read the user's figures, sender, quarter_totals and highlights, then extract every number in investor-update.md and confirm each traces to an input or to a metric in metrics.md; grep for [to confirm] and confirm each marks a real gap.
- `metrics-arithmetic`: Net new MRR, MRR growth %, NRR, GRR, logo churn, burn multiple and runway in metrics.md match a recomputation from the user's figures, and read 'not computed' where an input is missing or the formula has no meaning. Check it by: Recompute with python3 (burn multiple = net burn / (net new MRR x 12); runway = cash / net burn) and compare within rounding. Expect 'not computed' for burn multiple if net new MRR <= 0, for runway and burn multiple if net burn <= 0, and for percentages based on a starting MRR or customer count of 0.
- `update-matches-metrics`: Every metric value in the Numbers table of investor-update.md equals the same metric in metrics.md. Check it by: Parse the table in investor-update.md and diff each value against metrics.md with grep or python3.
- `sender-and-footer`: investor-update.md uses the sender's name, company, currency and reporting month ([to confirm] if no month was given), and ends with the line 'Draft for review. Figures have not been audited.' Check it by: grep the name, company, currency and month from the sender input in investor-update.md, and grep -F the exact footer sentence in investor-update.md and in the PDF text (pdftotext, pypdf or reading the pages). If the stated no-PDF fallback was used and the run summary says so, check the .md only and pass.
- `pdf-format`: investor-update.pdf is 1 or 2 pages, shows rendered tables and headings with no raw markdown syntax ([to confirm] markers and a # or * in the person's own wording are allowed), and has no added file path or print-date header. Check it by: Use pdfinfo and pdftotext, or if absent python3 with pypdf installed in a temp venv, or read the PDF pages directly. Confirm no line starts with '# ', '## ', '|' or '- [ ]', and '**', '](', '/Users' and '/tmp' do not appear; check page margins for a print date. If the stated no-PDF fallback was used and the run summary says so, check investor-update.md only and pass.
- `xlsx-formulas`: metrics.xlsx has sheets named Figures, Metrics, Caveats, Not computed and Notes, and every computable metric cell is a formula. Check it by: Open metrics.xlsx with openpyxl (in a temp venv if absent); confirm the five sheet names and that each computable metric cell on Metrics begins with '=' ('not computed' cells are exempt; a Values column beside is fine). If the stated metrics.csv fallback was used and the run summary says so, check the csv holds the figures, metrics, caveats and not-computed list, and pass.

## Try it

> Run the investor-update autopilot. Here are my numbers: <paste figures>
