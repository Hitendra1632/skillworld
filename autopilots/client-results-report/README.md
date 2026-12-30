# Tell the client what happened

Turn your exports into a monthly client report in plain words, where every number can be traced to its source.

**For:** marketer · **Time:** 45 min · **Needs:** code execution

## Steps

1. **pandas-pro** (Jeffallan): Clean the exports and check the totals.
2. **analytics** (coreyhaines31): Compare with last month and the target.
3. **doc-coauthoring** (anthropics): Explain what changed, what did not work and what is next.
4. **pptx** (anthropics): Make the slides.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: numbers.csv, changes.md and report-draft.md exist and are not empty, and so does monthly-report.pptx, or monthly-report.md when slides could not be made. Check it by: Run test -s on each file.
- `numbers-traced`: Every number in the slides is in numbers.csv, is worked out in changes.md from rows there, or is a target, date or count the person gave, and each numbers.csv row names its source file and row or range. Check it by: Extract slide text with python-pptx, or with zipfile if it is missing, match each number, then open 5 source ranges.
- `maths-right`: Every change and percent in changes.md equals a fresh calculation from numbers.csv, within rounding. Check it by: Recompute each row with python.
- `says-what-went-wrong`: report-draft.md names at least one thing that did not go well, or says why there is none. Check it by: Read the 'What did not go well' section.
- `causes-honest`: A cause is stated as fact only where the data itself shows it; every other reason says 'may' or 'might'. Check it by: grep -niE 'because|due to|thanks to|caused|led to|drove' report-draft.md changes.md and the slide text, read each hit.
- `dates-and-currency`: Every slide with numbers shows the period, and every amount shows its currency. Check it by: Read the text of each slide.

## Try it

> Run the client-results-report autopilot. I will attach this month's exports.
