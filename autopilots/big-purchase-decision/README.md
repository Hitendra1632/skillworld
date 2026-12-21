# Decide on a big purchase

Work out what you need, score your options in a spreadsheet and get a tough second opinion before you spend.

**For:** everyday · **Time:** 30 min · **Needs:** code execution, Python library openpyxl (for the spreadsheet step; a .csv table is made without it)

## Steps

1. **interview-me** (addyosmani): Write down what you really need, what is a hard no, and how much each thing counts.
2. **xlsx** (anthropics): Build a scoring sheet (a spreadsheet, or a table file if the spreadsheet tool is missing) that scores each option and, if you gave the years you will keep it, shows the cost over those years.
3. **idea-refine** (addyosmani): Stress-test the leading choice: the strongest case against it, what you may be assuming, and whether to wait.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: All three outputs exist and are non-empty: needs.md, options-matrix.xlsx (or options-matrix.csv when openpyxl is missing) and second-opinion.md. Check it by: ls -l the output folder; each file size > 0. Open the xlsx with python3 openpyxl (or read the .csv, which must start with a UTF-8 BOM).
- `needs-shares-100`: needs.md lists criteria with percentage shares that add up to exactly 100, and each criterion has one scale line. Check it by: grep the share numbers in needs.md, sum them with python3 and confirm the sum is 100; count scale lines equals count of criteria.
- `needs-why-quotes-typed`: Every quoted phrase in the Why column of needs.md appears word for word in the user's inputs, or the cell reads 'Proposed by me, you said fine' or 'Proposed by me, not yet answered'. Check it by: Extract each quoted phrase from needs.md and grep it in the user's inputs (what_to_buy, budget_and_limits); any quote with no match fails.
- `matrix-one-row-per-option`: The matrix has exactly one row per option the user gave, and every field the user did not type is marked UNKNOWN, not guessed. Check it by: Count option names in the user's options input and rows in the matrix with python3; for each row compare price, memory, guarantee, delivery and returns against the input and confirm blanks read UNKNOWN.
- `matrix-numbers-match-inputs`: Each option's price and extras in the matrix equal the figures the user typed, and each total cost equals price plus known extras plus yearly running costs times the years given. Check it by: Recompute each total with python3 from the user's inputs and compare with the matrix cells (values or formulas recalculated); every difference fails.
- `scores-follow-scales`: Every score is an integer or one-decimal value from 1 to 10, cost scores follow 10 times the lowest fully known total divided by this total (UNKNOWN extras score 0 now), and options over the hard limit read 'over your limit' with no up-to score. Check it by: Read score cells with openpyxl; assert 1 <= score <= 10, recompute the cost score by the formula and compare, and grep 'over your limit' for each option whose price exceeds the stated limit.
- `second-opinion-verdict-top`: second-opinion.md gives a verdict within its first 3 lines and ends with the sentence 'Check prices and reviews yourself before you pay; this does not look them up.' Check it by: head -3 second-opinion.md shows a verdict naming one option; tail -3 contains the exact closing sentence.
- `no-unknown-called-safe`: second-opinion.md never calls an UNKNOWN 'safe', and each option with UNKNOWNs has a line of the form 'scores X now, up to Y only if ...' whose X matches the matrix. Check it by: grep -i -n 'safe' second-opinion.md near UNKNOWN mentions (none allowed); grep 'up to' per UNKNOWN option and compare X with the matrix score via python3.

## Try it

> Run the big-purchase-decision autopilot. I am thinking of buying: <item> and my options are: <list>
