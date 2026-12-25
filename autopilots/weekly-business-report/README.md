# Turn weekly numbers into a one-page report

Paste or attach your weekly numbers and get a one-page digest that shows what changed, what looks odd and what to do next.

**For:** analyst · **Time:** 20 min · **Needs:** your weekly numbers, pasted or attached; earlier weeks help but are optional

## Steps

1. **pandas-pro** (Jeffallan): Put your numbers into one clean table and confirm what they mean.
2. **analytics** (coreyhaines31): Check the numbers before trusting them.
3. **pandas-pro** (Jeffallan): Work out what changed and what is unusual.
4. **doc-coauthoring** (anthropics): Write the one-page digest with next actions.
5. **doc-coauthoring** (anthropics): Tell you what happens now and each week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: numbers.csv, checks.md, changes.md, digest.md and next-steps.md all exist and are not empty. Check it by: Run test -s on each file.
- `values-match`: Every value in numbers.csv matches the input, or a correction by the person listed in checks.md, and blanks in the input are blank in numbers.csv. Check it by: Compare numbers.csv with the pasted or attached numbers cell by cell.
- `maths-right`: Each change and percent change in changes.md is correct, or says it cannot be calculated or has no earlier week. Check it by: Recalculate from numbers.csv.
- `digest-shape`: digest.md is under 400 words and has headings Headline, Key numbers, Unusual, Next actions and Data gaps. Check it by: Run wc -w digest.md and grep '^#' digest.md.
- `actions-sourced`: digest.md has at most 3 actions, each naming a number from changes.md or a gap from checks.md; with nothing unusual it says so. Check it by: Read Next actions and find each item in the two files.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the weekly-business-report autopilot. I will paste this week's numbers.
