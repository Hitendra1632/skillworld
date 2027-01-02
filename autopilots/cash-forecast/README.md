# See your cash for 13 weeks

See week by week how much money will be in the bank for the next 13 weeks, which week is tightest and what that rests on.

**For:** legal-finance · **Time:** 45 min · **Needs:** code execution

## Steps

1. **xlsx** (anthropics): List every sum that comes in or goes out.
2. **startup-financial-modeling** (wshobson): Build the 13-week sheet.
3. **xlsx** (anthropics): Check the sums another way.
4. **doc-coauthoring** (anthropics): Say what it means in plain words.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: cash-lines.csv, forecast-check.md and cash-note.md exist and are not empty, and so does cash-forecast.xlsx or cash-forecast.csv. Check it by: Run test -s on each file.
- `opening-matches`: The first opening balance equals the bank balance the person gave, on that date. Check it by: Compare the cell with the answer.
- `live-formulas`: Opening (from week 2), money in, money out and closing are formulas in all 13 weeks, and none gives an error. Check it by: Open the file with openpyxl, or unzip it and read the sheet; count the formulas.
- `closings-match`: The 13 closings worked out with code from cash-lines.csv, without the 'maybe' rows, equal those in forecast-check.md. Check it by: Recompute with code.
- `guesses-labelled`: Every line that is not 'known' is named in the Guesses sheet (in the .csv: the sure column) and under 'What it rests on', and every amount comes from the person. Check it by: Compare the lists; trace the amounts.
- `not-advice`: cash-note.md starts with 'A forecast, not a promise, and not financial advice.' and never says to borrow, dismiss someone or skip tax or wages. Check it by: head -1; read the 'What you could look at' part.

## Try it

> Run the cash-forecast autopilot. In the bank today: <amount and date>.
