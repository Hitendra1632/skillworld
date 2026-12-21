# Data to board deck

Clean a spreadsheet, find what it says and turn it into a themed slide deck.

**For:** analyst · **Time:** 45 min · **Needs:** code execution (pandas, openpyxl, python-pptx or pptxgenjs; if missing, use the step fallbacks)

## Steps

1. **xlsx** (anthropics): Clean the data and save a tidy copy.
2. **pandas-pro** (Jeffallan): Group, summarise and chart the data to answer the question.
3. **theme-factory** (anthropics): Pick one clean theme for the deck and say why.
4. **pptx** (anthropics): Turn the analysis into a short themed slide deck with speaker notes.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All four outputs exist and are non-empty: clean-data.xlsx, analysis.md, theme-choice.md, board-deck.pptx (or, if .pptx or .xlsx was impossible, the stated fallbacks clean-data.csv and board-deck.md, with the plan saying so once). Check it by: Run ls -l in the output folder and confirm each file has size > 0; if a fallback name is present, grep the plan text for the one-line statement that .pptx/.xlsx was not possible.
- `clean-counts-match`: The cleaned table's row count equals the input row count minus the removals the cleaning list states with exact counts, and no cleaning change is listed without a number. Check it by: Load the input data_file and clean-data.xlsx with python3 (openpyxl or pandas), count rows in each, and compare the difference to the counts in the cleaning change list.
- `analysis-totals-match`: Region, product and quarter totals (orders and revenue) in analysis.md each sum to the revenue and order totals recomputed from clean-data.xlsx. Check it by: Recompute group sums with python3 (pandas groupby, or csv module) on clean-data.xlsx and compare to each table in analysis.md; every figure must match exactly after rounding.
- `analysis-first-line`: The first line of analysis.md is a plain answer to the question or the words 'cannot answer yet' with what is missing, and any budget lean in it is marked as a candidate with 'revenue only, no cost data'. Check it by: Read the first non-heading line of analysis.md; grep it for 'cannot answer yet' or an answer sentence, and if a budget lean is present, grep that line for 'revenue only, no cost data'.
- `unconfirmed-marked`: Every figure that is not confirmed (such as a working target) carries the literal text [to confirm] in analysis.md, in board-deck.pptx slide text and in its speaker notes, and no [to confirm] appears on a figure taken directly from the data. Check it by: Extract text and notes from board-deck.pptx with python-pptx (or unzip and grep the slide and notesSlide XML); grep analysis.md, slides and notes for the target figure and for '[to confirm]' and compare locations.
- `deck-numbers-match`: Every number shown on a slide or in the speaker notes appears in analysis.md or in the user's inputs (question, target); no figure is invented and no trend wording contradicts a partial period flagged in analysis.md. Check it by: Extract all numbers from board-deck.pptx slides and notes with python-pptx, and grep each one in analysis.md and the user's input text; list any number with no match, and check the partial-period month is not described as a trend.
- `deck-structure`: board-deck.pptx opens, has speaker notes on every slide, and its last slide states the user's own question as the decision line. Check it by: Open the file with python-pptx: count slides, check each slide has a non-empty notes_slide text, and compare the last slide text with the question input.
- `closing-block`: The final message ends with 'Still open', then a line starting 'First action:', then the full output folder path, with nothing bracketed after the path. Check it by: Read the last lines of the run's final message; grep for 'Still open' and 'First action:' in that order and check the last line is an absolute path that exists (ls) with no trailing [ ] text.

## Try it

> Run the data-to-board-deck autopilot. The question is: <my question>
