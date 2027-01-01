# Never miss a deadline

Read your contracts, licences and insurance papers, and get every end date, notice date and filing date on one list, with the page it comes from.

**For:** legal-finance · **Time:** 30 min · **Needs:** nothing

## Steps

1. **pdf** (anthropics): Find every date and quote it.
2. **xlsx** (anthropics): Work out the day to act.
3. **doc-coauthoring** (anthropics): Write the list for the next 90 days.
4. **xlsx** (anthropics): Make reminders for your calendar.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `quotes-real`: Every quote in dates-found.csv is word for word in the document on that page, or in the person's own answer. Check it by: Search each quote in the text.
- `every-paper`: Every document given has a row in dates-found.csv, or next-90-days.md says no date was found in it. Check it by: Compare the names.
- `dates-right`: Every deadline equals the quoted date, or the quoted rule worked out from it, and days_left is right for today. Check it by: Recompute with code.
- `unclear-marked`: Every date that the paper does not give clearly is [to confirm] in all files and has no reminder. Check it by: Read the quotes; compare the files.
- `passed-shown`: Every deadline before today is under Passed in next-90-days.md. Check it by: Filter with code.
- `not-advice`: next-90-days.md starts with 'Not legal advice.' and does not say whether to renew, cancel or sign. Check it by: head -1; read each line.

## Try it

> Run the deadline-watch autopilot. I will attach my contracts, licences and insurance papers.
