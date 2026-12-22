# Decide on a big purchase

Work out what you need, score your options in a spreadsheet and get a tough second opinion before you spend.

**For:** everyday · **Time:** 30 min · **Needs:** code execution, Python library openpyxl (for the spreadsheet step; a .csv table is made without it)

## Steps

1. **interview-me** (addyosmani): Write down what you really need, what is a hard no, and how much each thing counts.
2. **xlsx** (anthropics): Build a scoring sheet (a spreadsheet, or a table file if the spreadsheet tool is missing) that scores each option and, if you gave the years you will keep it, shows the cost over those years.
3. **idea-refine** (addyosmani): Stress-test the leading choice: the strongest case against it, what you may be assuming, and whether to wait.

## Works better connected (optional)

- **Google Sheets**: Uses your own budget or comparison sheet. Without it: Asks you to type the budget and options.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: All three outputs exist and are non-empty: needs.md, options-matrix.xlsx (or options-matrix.csv when openpyxl is missing) and second-opinion.md. Check it by: ls -l the output folder; each file size > 0. Open the xlsx with python3 openpyxl (or read the .csv, which must start with a UTF-8 BOM).
- `needs-shares-100`: needs.md lists criteria with percentage shares that add up to exactly 100, and each criterion has one scale line. Check it by: grep the share numbers in needs.md, sum them with python3 and confirm the sum is 100; count scale lines equals count of criteria.
- `needs-why-quotes-typed`: Every quoted phrase in the Why column of needs.md appears word for word in the user's inputs or in the 'Your answers' section of needs.md (their replies, copied verbatim), or the cell reads 'Proposed by me, you said fine' or 'Proposed by me, not yet answered'. Check it by: Extract each quoted phrase from the Why column and search for it in what_to_buy, budget_and_limits, options and the 'Your answers' section; any quote with no match fails.
- `matrix-one-row-per-option`: The matrix has exactly one row per option the user gave, and every field the user did not type is marked UNKNOWN, not guessed. Check it by: Count option names in the user's options input and rows in the matrix with python3; for each row compare price, memory, guarantee, delivery and returns against the input and confirm blanks read UNKNOWN.
- `matrix-numbers-match-inputs`: Each option's price and extras in the matrix equal the figures the user typed. Each total equals price plus known extras plus yearly running costs times the years given; with no years given it is price plus known extras, and yearly costs are listed separately as not included. A total with an UNKNOWN part reads UNKNOWN, including a yearly cost typed for some options but not this one when years are given. Check it by: Recompute each total with python3 from the user's inputs and compare with the matrix cells (openpyxl data_only=True after recalculation, written values, or the .csv); every difference fails.
- `scores-follow-scales`: Known non-cost scores are integers or one-decimal values from 1 to 10; a current score is 0 where its value is UNKNOWN. Cost score is 10 times the lowest fully known total divided by this total (one decimal); UNKNOWN total: 0 now. Up to uses the top scale score for UNKNOWN criteria and, for an UNKNOWN total, this price in place of the total, capped at 10. If no total is fully known, the lowest typed price is the up-to baseline and the ranking is labelled provisional. No price: no up-to. Options over the hard limit read 'over your limit', and must-have or need-by failures read 'fails: <which>'; neither has an up-to or ranks as favourite. Check it by: Read score cells with openpyxl data_only=True (or the .csv); assert 1 <= score <= 10 only for known non-cost scores, recompute each cost score and up-to by the formulas, and check every option that breaks the stated price limit, a must-have or the need-by date carries its label.
- `second-opinion-verdict-top`: second-opinion.md gives a verdict within its first 3 lines that names one option which does not fail the limit or a must-have, or says 'none qualifies' or 'wait' with the reason, and ends with the sentence 'Check prices and reviews yourself before you pay; this does not look them up.' Check it by: head -3 second-opinion.md shows an option name, 'none qualifies' or 'wait' with a reason, and the named option is not marked excluded in the matrix; tail -3 contains the exact closing sentence.
- `no-unknown-called-safe`: second-opinion.md never calls an UNKNOWN 'safe'. Each option within the limit and must-haves that has UNKNOWNs has a line 'scores X now, up to Y only if ...' (with no price: 'scores X now' only) whose X matches the matrix; excluded options state why they are excluded. Check it by: grep -i -n 'safe' second-opinion.md near UNKNOWN mentions (none allowed); for each qualifying option with UNKNOWNs grep its 'scores' line and compare X with the matrix via python3; for each excluded option find the stated reason.

## Try it

> Run the big-purchase-decision autopilot. I am thinking of buying: <item> and my options are: <list>
