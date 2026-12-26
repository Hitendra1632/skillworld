# Audit my ads

Upload an export from your ad account and see where the money goes, what is being wasted, and what to fix first.

**For:** marketer · **Time:** 40 min · **Needs:** code execution

## Steps

1. **pandas-pro** (Jeffallan): Check what is in the export and work out the real totals.
2. **ads** (coreyhaines31): Run the audit checks and put a money figure on each problem.
3. **attribution** (coreyhaines31): Say whether the conversion numbers can be trusted.
4. **ad-creative** (coreyhaines31): Draft three new ad ideas for the campaign with the lowest return among those that convert.
5. **docx** (anthropics): Write a two-page report you can act on.

## Works better connected (optional)

- **Google Ads**: Reads campaign numbers straight from the account. Without it: Works from the CSV export you attach.
- **Meta Ads**: Reads Facebook and Instagram campaign numbers straight from the account. Without it: Works from the CSV export you attach.
- **Google Analytics**: Compares the ad platform's conversions with what your site recorded. Without it: Says the ad platform's numbers could not be cross-checked.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: data-check.md, ads-audit.md, tracking-check.md, new-ads.md and ads-audit-report.docx exist and are not empty. Check it by: ls -l on the five files.
- `total-spend-matches`: Total spend in the report equals the sum of the export's cost column, within 0.01. Check it by: Recompute in code from the export, leaving out total rows, and compare.
- `fails-name-campaigns`: Every 'FAIL |' line in ads-audit.md names a campaign that appears in the export, with its spend. Check it by: Match each line against the export in code.
- `top-campaigns-recompute`: Cost per conversion and return for the top 5 campaigns by spend (all, if fewer) match a recomputation, within rounding; a figure the export cannot give (no value column, no real value data, no conversions) is marked as such, not computed. Check it by: Recompute in code and compare with data-check.md.
- `no-invented-negatives`: If no search terms report was given, no file suggests a word to block or exclude. Check it by: grep -iE 'negative|block|exclude' in all outputs; any hit must only say none are suggested or name the check.
- `missing-columns-listed`: Every column under 'Missing columns:' in data-check.md also appears under 'What I couldn't check' in the report. Check it by: Extract the report text and compare.
- `five-fixes-at-most`: The report lists at most 5 fixes, each with a campaign (or 'All campaigns'), an action and a reason. Check it by: Extract the report text and count the numbered fixes.

## Try it

> Run the audit-my-ads autopilot. Here is my campaign export: <attach CSV>. A conversion means <what>. The most I would pay for a customer is <amount or 'I don't know'>.
