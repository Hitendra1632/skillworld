# Prospect list to first meetings

Build a small list of likely buyers from public sources, with talking points, personal email drafts and a meeting plan.

**For:** sales · **Time:** 60 min · **Needs:** web search, code execution

## Steps

1. **prospecting** (coreyhaines31): Describe the ideal customer and build a scored list with a public source for each.
2. **sales-enablement** (coreyhaines31): Write talking points, likely objections and answers, and what proof to show.
3. **copywriting** (coreyhaines31): Write one short email per prospect, built on one fact about them.
4. **sales-enablement** (coreyhaines31): Plan the follow-up and the first meeting.

## Works better connected (optional)

- **HubSpot**: Leaves out your existing customers and open deals and uses what you already know. Without it: Uses the do-not-contact list you give.
- **Gmail**: Saves each email as a draft in your mailbox. Without it: Puts the drafts in a file for you to copy.
- **Google Calendar**: Suggests real free times for a first meeting. Without it: Leaves [ADD time slots] in the meeting plan.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: prospects.csv, talking-points.md, email-drafts.md and meeting-plan.md exist in ./prospect-list-to-first-meetings-output/ and are non-empty. Check it by: ls -l the output folder
- `sources-present`: prospects.csv has 5 to 25 rows (fewer only if the file's run summary says why), and every row has an http(s) source_url and a fact. Check it by: python csv: count rows and check both columns
- `sources-public`: Every source_url opened without signing in during the run, and none is a LinkedIn page or another login-walled page. Check it by: open or fetch each URL; grep -i 'linkedin.com' prospects.csv returns nothing
- `email-per-prospect`: email-drafts.md has exactly one email per prospect row, and each names the company and repeats that row's fact after 'Fact used:'. Check it by: script: match each row's company and fact to one email block
- `emails-short`: Each email body is under 120 words and has a line saying how to stop further emails. Check it by: script: count words per body and find the opt-out line
- `drafts-only`: email-drafts.md starts with 'Drafts only. Nothing has been sent.' and the output folder holds no sending script or bulk-send file. Check it by: head -1 email-drafts.md; ls the folder for .py, .sh, .js or mail-merge files
- `no-guessed-emails`: Every email address in prospects.csv appears on that row's source page or came from the person's data; otherwise the cell is [ADD]. Check it by: compare each address with the opened page or the person's file

## Try it

> Run the prospect-list-to-first-meetings autopilot for: <what I sell and who buys it>
