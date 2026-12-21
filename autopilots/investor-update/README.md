# Investor update

Turn your monthly numbers into a clear update with a metrics sheet and a PDF.

**For:** founder · **Time:** 30 min · **Needs:** code execution

## Steps

1. **startup-metrics-framework** (wshobson): Calculate the key startup metrics and what they mean.
2. **xlsx** (anthropics): Put the numbers and metrics into a tidy spreadsheet.
3. **doc-coauthoring** (anthropics): Write the investor update: headline, numbers, wins, problems, asks.
4. **pdf** (anthropics): Produce a one-to-two page PDF of the update.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four outputs exist and are non-empty: metrics.md, metrics.xlsx, investor-update.md, investor-update.pdf (or metrics.csv and/or investor-update.md only where the how rules name a stated fallback). Check it by: Run ls -l in the output folder and confirm each listed file has size above 0; if a fallback applied, confirm the run summary states it.
- `no-stray-files`: The output folder holds no venv, helper scripts or drafts beyond the four named outputs. Check it by: Run ls -A on the output folder and confirm every entry is one of the four outputs (or metrics.csv under the stated fallback).
- `no-unmarked-gaps`: Every figure that was not supplied in the user's inputs appears only as [to confirm] or 'not computed' and no invented figure appears in investor-update.md. Check it by: Read the user's figures, quarter_totals and highlights, then extract every number in investor-update.md and confirm each traces to an input or to a metric in metrics.md; grep for [to confirm] and confirm each marks a real gap.
- `metrics-arithmetic`: Net new MRR, MRR growth %, NRR, GRR, logo churn, burn multiple and runway in metrics.md match a recomputation from the user's figures. Check it by: Recompute each metric with python3 from the inputs (burn multiple = net burn / (net new MRR x 12); runway = cash / net burn) and compare to metrics.md within rounding; confirm 'not computed' is used where inputs were missing.
- `update-matches-metrics`: Every metric value in the Numbers table of investor-update.md equals the same metric in metrics.md. Check it by: Parse the table in investor-update.md and diff each value against metrics.md with grep or python3.
- `sender-and-footer`: investor-update.md uses the sender's name, company and currency, and ends with the line 'Draft for review. Figures have not been audited.' Check it by: grep the sender name, company and currency from the sender input in investor-update.md, and grep -F the exact footer sentence in both investor-update.md and the text of investor-update.pdf.
- `pdf-format`: investor-update.pdf is 1 or 2 pages, shows rendered tables and headings with no raw #, |, * or [ ] characters, and prints no file path or date header. Check it by: Run pdfinfo for the page count and pdftotext on the PDF, then grep the text for the characters '#', '|', '*' and '/Users' or '/tmp' and confirm none appear.
- `xlsx-formulas`: metrics.xlsx contains formulas for the metrics (or a Values column beside each formula) and a not-computed list and Notes sheet. Check it by: Open metrics.xlsx with openpyxl and confirm metric cells begin with '=' (or a Values column exists), and that sheets for figures, metrics, caveats, not-computed and Notes are present.

## Try it

> Run the investor-update autopilot. Here are my numbers: <paste figures>
