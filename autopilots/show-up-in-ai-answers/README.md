# Show up in AI answers

See who AI assistants name when customers ask about what you sell, find what holds your pages back, and get three rewritten pages and a plan to check again.

**For:** marketer · **Time:** 45 min · **Needs:** web search, to see who gets named today (without it, you paste answers from the AI apps you use)

## Steps

1. **ai-seo** (coreyhaines31): Ask the customer questions and record who gets named, with the source of every answer.
2. **seo-geo** (AgriciDaniel): Check whether the key pages can be read and quoted, and say what the named pages have that yours do not.
3. **copywriting** (coreyhaines31): Write the fixes in order, and rewrite the three pages that matter most so the answer comes first.
4. **schema** (coreyhaines31): Write the hidden page details that say who the business is and what each rewritten page is.
5. **ai-seo** (coreyhaines31): Plan the next check so a real change can be told from luck.

## Works better connected (optional)

- **Google Search Console**: Shows clicks and impressions from Google's AI results. Without it: Works from your pages and the answers alone, or from an export if you attach one.
- **DataForSEO**: Shows who ChatGPT and Google's AI name for your questions. Without it: Asks you to paste answers from the AI apps you use.
- **Firecrawl**: Opens more of your pages, including ones built by scripts. Without it: Opens your key pages directly.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All five output files exist and are not empty. Check it by: Run test -s on each file.
- `every-question-recorded`: ai-answers.csv has at least one row for every agreed question, and every row has where_asked, date, seen_by and a yes, no or 'not checked' in you_named and you_linked. Check it by: Load the CSV, compare the questions with the agreed list and count blank cells in those columns (must be 0).
- `no-untested-app`: No file says what ChatGPT, Perplexity, Gemini or Google answered unless that answer was pasted by the person or returned by DataForSEO, and its row says so. Check it by: Search every file for those names and trace each claim to a row whose seen_by is 'you pasted' or 'DataForSEO'.
- `fixes-tied`: Every fix in page-fixes.md names a page address or is labelled 'new page' and rests on a finding in page-check.md or a row in ai-answers.csv. Check it by: List the fixes and find the finding or row for each.
- `rewrites-answer-first`: page-fixes.md has three rewrites, or says the site has fewer pages and has one for each; each opens with an answer of 40 to 60 words, not counting [ADD: ...] text. Check it by: Count the rewrites and the words of each first answer with code.
- `facts-traced`: Every price, number, qualification and result in the rewrites and page-details.md is in the person's answers or on the opened page, or is marked [ADD] or REPLACE_. Check it by: Extract the figures and claims and trace each one.
- `details-valid`: Every JSON block in page-details.md is valid JSON, and a block with REPLACE_ has 'Do not paste until every REPLACE_ value is filled in.' above it. Check it by: Extract each block and run json.loads; look at the line above each block that has REPLACE_.
- `no-promise`: No file promises a ranking, a mention or more visitors, and recheck-plan.md lists the same questions word for word with a date or '30 days after the changes go live'. Check it by: Search for 'guarantee', 'will rank', 'will be named' and 'will get'; compare the questions with ai-answers.csv.

## Try it

> Run the show-up-in-ai-answers autopilot. My website is: <address>. We sell: <what, to whom, where>.
