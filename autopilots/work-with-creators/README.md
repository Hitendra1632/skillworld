# Work with creators without wasting your budget

Choose the kind of creator deal, check a shortlist, write personal messages, a brief with disclosure rules and a tracker to see what paid off.

**For:** marketer · **Time:** 45 min · **Needs:** nothing: you find, message and pay creators yourself; with web search Claude can also look up public profiles

## Steps

1. **influencer-marketing** (coreyhaines31): Choose the right kind of deal and creator.
2. **influencer-marketing** (coreyhaines31): List creators worth checking.
3. **influencer-marketing** (coreyhaines31): Check each one before you contact them.
4. **copywriting** (coreyhaines31): Write messages you will send yourself.
5. **influencer-marketing** (coreyhaines31): Write the brief and the deal points.
6. **xlsx** (anthropics): Make a sheet to see what paid off.
7. **doc-coauthoring** (anthropics): Tell you what to do and when.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `creators-sourced`: Every data row in shortlist.csv has 'you' or a web link in source, and no follower number without a source; if none were pasted or found, it has only the header. Check it by: Read each row; open links if web access exists.
- `messages-short`: Each message in outreach.md is under 100 words. Check it by: Count the words of each message.
- `disclosure`: creator-brief.md requires an #ad or paid-partnership disclosure, including for gifted product. Check it by: Run grep -i '#ad\|paid partnership' creator-brief.md and read the sentence.
- `tracker-columns`: creator-tracker.csv starts with name, status, cost_money, product_value, code_or_link, post_link, disclosed, sales, sales_value, notes. Check it by: Run head -n 1 creator-tracker.csv.
- `next-clear`: next-steps.md has headings How this works, Today, This week, After each post and If nobody replies. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the work-with-creators autopilot. I will tell you what I sell and my budget.
