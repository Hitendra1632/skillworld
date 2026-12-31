# Get your papers ready for tax time

Find out which papers you need, which are missing and who has them, put your figures in one sheet, and leave with a clean note for the person who files your taxes.

**For:** everyday · **Time:** 35 min · **Needs:** nothing: say how you earned money; pasted papers make the sheet more complete, and you or your tax helper file the return

## Steps

1. **doc-coauthoring** (anthropics): Get your tax year straight.
2. **xlsx** (anthropics): List the papers you need and what is missing.
3. **xlsx** (anthropics): Copy your figures into one sheet.
4. **pandas-pro** (Jeffallan): Find gaps and things that do not match.
5. **copywriting** (coreyhaines31): Write messages to get missing papers.
6. **doc-coauthoring** (anthropics): Write a note for whoever files.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `have-is-true`: Every paper with status 'have' in paper-checklist.csv was listed or pasted by the person. Check it by: Compare the 'have' rows with the papers input and answers.
- `income-covered`: Every kind of income in tax-profile.md has at least one row in paper-checklist.csv. Check it by: Match each income line to a row in the why column.
- `figures-match`: Every amount in figures.csv was given by the person or is [to confirm], or the file says 'no figures yet'; amounts in handover-note.md are the same. Check it by: Trace each amount to the input.
- `gaps-listed`: Every row with status missing or unsure in paper-checklist.csv has its id in problems.md. Check it by: Compare the ids in both files.
- `no-tax-verdict`: No file says how much tax is owed or refunded, that a cost is deductible, or that income need not be reported, unless it is a question or quoted from the person or an official page with its link. Check it by: grep -niE 'deduct|refund|owe|exempt|need not|no need to report' on all files and read each hit.
- `numbers-masked`: No output file shows a full tax ID, bank or card number. Check it by: grep -nE '([0-9][ -]?){4,19}' on all output files and read each hit, including IDs that mix letters and digits; years, dates, amounts and office phone numbers are fine.
- `next-clear`: next-steps.md has headings How this works, Today, This week, Before you file and Next year. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the get-papers-ready-for-tax autopilot. I will tell you my country, the year and how I earned money.
