# Data to board deck

Clean a spreadsheet, find what it says and turn it into a themed slide deck.

**For:** analyst · **Time:** 45 min · **Needs:** code execution (pandas, openpyxl, python-pptx or pptxgenjs; if missing, analyse with the Python standard library csv module and use the .csv or .md stand-ins)

## Steps

1. **xlsx** (anthropics): Clean the data and save a tidy copy.
2. **pandas-pro** (Jeffallan): Group, summarise and chart the data to answer the question.
3. **theme-factory** (anthropics): Pick one clean theme for the deck and say why.
4. **pptx** (anthropics): Turn the analysis into a short themed slide deck with speaker notes.

## Works better connected (optional)

- **Google Sheets**: Reads the live numbers instead of an old export. Without it: Uses the data file you attach.
- **Stripe**: Checks revenue figures against your billing. Without it: Uses only the figures in your file.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four outputs exist and are non-empty: clean-data.xlsx, analysis.md, theme-choice.md, board-deck.pptx. If .xlsx or .pptx could not be made, clean-data.csv or board-deck.md stands in and a line in analysis.md says which format could not be made. Check it by: Run ls -l in the output folder and confirm each file has size > 0; if clean-data.csv or board-deck.md is present instead, grep analysis.md for the line naming the .xlsx or .pptx that could not be made.
- `clean-counts-match`: The cleaned table's row count equals the input row count minus the removals in the saved cleaning change list (the 'Changes' sheet of clean-data.xlsx, or the 'Cleaning changes' section of analysis.md with clean-data.csv), and every change listed has an exact count or the list says 'none'. Check it by: With python3 (openpyxl, pandas or csv), count the rows in the input data_file and in the data sheet of clean-data.xlsx (or clean-data.csv), then compare the difference with the removal counts in the 'Changes' sheet (or the 'Cleaning changes' section of analysis.md).
- `analysis-totals-match`: analysis.md has a region, product and quarter table wherever the data's columns support it, and each table, including any 'Excluded' row (unfinished month or other rows left out) and '(blank)' group, sums to the order and revenue totals of the cleaned data. When rows are not single orders (such as monthly totals), only the money or value totals are compared and no order count is required. Check it by: Recompute order and revenue totals and group sums with python3 (pandas or csv module) from clean-data.xlsx (or clean-data.csv); for each table in analysis.md, add its groups and 'Excluded' row and compare; figures must match exactly after rounding.
- `analysis-first-line`: The first line of analysis.md is a plain answer to the question or the words 'cannot answer yet' with what is missing, and any budget lean in it is marked as a candidate with 'revenue only, no cost data'. Check it by: Read the first non-heading line of analysis.md; grep it for 'cannot answer yet' or an answer sentence, and if a budget lean is present, grep that line for 'revenue only, no cost data'.
- `unconfirmed-marked`: Every figure that is not confirmed (such as a working target) carries the literal text [to confirm] in analysis.md and in the slide text and speaker notes of board-deck.pptx (or board-deck.md), and no [to confirm] appears on a figure taken directly from the data. Check it by: Extract slide text and notes from board-deck.pptx with python-pptx (or unzip and grep the XML), or read board-deck.md if it was used; grep analysis.md, slides and notes for the target figure and for '[to confirm]' and compare locations.
- `deck-numbers-match`: Every number shown on a slide or in the speaker notes appears in analysis.md or in the user's inputs (question, target); no figure is invented and no trend wording contradicts a partial period flagged in analysis.md. Check it by: Extract all numbers from slides and notes (board-deck.pptx with python-pptx, or board-deck.md), and grep each one in analysis.md and the user's input text; list any number with no match, and check the partial-period month is not described as a trend.
- `deck-structure`: board-deck.pptx opens (or board-deck.md was used), has speaker notes on every slide, and its last slide states the user's own question as the decision line. Check it by: Open board-deck.pptx with python-pptx (or read board-deck.md): count slides, check each has non-empty speaker notes, and compare the last slide text with the question input.
- `closing-block`: analysis.md ends with a 'Still open' section followed by a last line starting 'First action:'. Check it by: Read the end of analysis.md; grep -n for 'Still open' and 'First action:' and confirm they appear in that order and the last non-empty line starts 'First action:'.

## Try it

> Run the data-to-board-deck autopilot. The question is: <my question>
