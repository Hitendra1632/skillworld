# SEO site audit

Find why a site is not ranking and get a prioritised fix list.

**For:** marketer · **Time:** 40 to 60 min (less if your site cannot be opened) · **Needs:** internet access, code execution (optional; if the skill helper scripts are missing, fetch pages directly), a browser tool (optional; without it speed and phone view are not measured)

## Steps

1. **seo-audit** (coreyhaines31): Check whether Google can find the site and what is wrong on its pages, and record every real problem seen. If the person's answer about what changed names a move, redesign or new address, type up to three old page addresses and see whether each lands on the right new page (a redirect sends an old address to the new one); find old addresses in past emails, social posts, browser history, bookmarks or printed material, and if you find none, ask whoever moved the site for a list; never guess or construct one.
2. **seo-technical** (AgriciDaniel): Check speed, how pages look on a phone, and security headers (safety settings the site sends to browsers).
3. **seo-content-brief** (AgriciDaniel): Write a brief for each page in 'Pages used by later steps' in audit.md (often just the one product); never add a page to reach a number.
4. **schema** (coreyhaines31): Check and suggest structured data for the key pages.
5. **seo-sitemap** (AgriciDaniel): Check the sitemap and note what to change.
6. **seo-audit** (coreyhaines31): Turn everything the earlier steps found into one complete, ranked fix list in plain words. 'Do this first' is exactly one action, never a choice.

## Works better connected (optional)

- **Google Search Console**: Uses real searches, clicks and indexing problems. Without it: Audits from the public pages alone, or from a Performance export if you attach one.
- **Google Analytics**: Ranks fixes by the traffic each page gets. Without it: Ranks fixes by the key pages you name.
- **Microsoft Clarity**: Shows where visitors get stuck. Without it: Skips behaviour data and says so.
- **Firecrawl**: Opens more of your pages, including ones built by scripts. Without it: Reads the sitemap and the key pages directly.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All six files fix-list.md, audit.md, technical.md, content-briefs.md, schema-fixes.md and sitemap-notes.md exist in seo-site-audit-output/ and none is empty. Check it by: Run ls -l seo-site-audit-output/ and confirm all six names are listed with size above 0.
- `fix-list-complete`: fix-list.md lists every problem recorded in audit.md, technical.md, schema-fixes.md and sitemap-notes.md (merged by cause), ranked, each with what is wrong (or what to check), why it matters, how to fix, who can do it and effort; it has no problem that those files do not support (the Check Search Console step is allowed: it is a check, not a problem). There is no minimum number. If audit.md has a 'Search Console data' section, every address with an indexing error there is in fix-list.md and each group puts first the pages that lost most impressions (one period only: most impressions), with items that have no page figures last; if there is no such section, pages the person named come first in their group. Check it by: List the problems in the four files and tick each against a numbered item in fix-list.md; then trace each item back to a file; check all five labelled lines on every item. Compare the order and the error addresses with 'Search Console data' in audit.md, or with the named pages.
- `do-this-first-single`: fix-list.md has a 'Do this first' section containing exactly one action, with no choice between two different actions and no second action. Sub-steps of that action (signing in, finding old addresses, what to do if none are found) count as part of it. Check it by: Open fix-list.md and read the whole 'Do this first' section: count the actions (must be 1) and fail it if it offers a choice between two different actions. Judge by reading; the word 'or' on its own is not a failure.
- `audit-restates-inputs`: audit.md has a 'What you told me' section that restates the website address the user gave, and writes 'not answered' for every skipped input. Check it by: Open audit.md and compare the section line by line with the user's inputs; grep -c 'not answered'.
- `no-admin-addresses`: No output file contains /admin, /wp-admin or /login addresses, and no password or credential appears. Check it by: grep -n -i -E '/admin|/wp-admin|/login|password' fix-list.md audit.md technical.md content-briefs.md schema-fixes.md sitemap-notes.md must return nothing that echoes a user address.
- `briefs-match-audit-pages`: content-briefs.md covers exactly the pages listed under 'Pages used by later steps' in audit.md and uses no other page or keyword. Check it by: Extract page names from the audit.md table and from the content-briefs.md headings and diff the two lists.
- `unverified-marked`: Every search volume, word count, menu path and Google-page instruction is marked [to confirm], and schema-fixes.md has no bare placeholder price: each unfilled value is written as REPLACE_ and preceded by 'Do not paste until every REPLACE_ value is filled in.' Every JSON-LD block in schema-fixes.md is valid JSON. Check it by: grep -n -E '[0-9]+ ?(searches|words)' content-briefs.md and check each hit carries [to confirm]; grep -c 'REPLACE_' schema-fixes.md and grep -c 'Do not paste until every REPLACE_' schema-fixes.md (the second count must be at least the number of JSON-LD blocks that contain REPLACE_). Extract each fenced json block and run python3 -c 'import json,sys; json.load(sys.stdin)' on it; all must exit 0.
- `unopenable-site-honest`: If the site could not be opened, the files say so (audit.md contains 'I could not open it from here', technical.md has at most 8 'Check yourself' lines, schema-fixes.md says it is a blank form, sitemap-notes.md says nothing here is measured). If it opened, no file contains 'could not open it from here', 'blank form' or 'nothing here is measured'. Check it by: In seo-site-audit-output/ run grep -n -i -E 'could not open it from here|blank form|nothing here is measured' fix-list.md audit.md technical.md content-briefs.md schema-fixes.md sitemap-notes.md, and for an unopened site count the 'Check yourself' lines in technical.md.

## Try it

> Run the seo-site-audit autopilot for: <my website address>. If you cannot open the site, still give me a plan from my description and say clearly what you could not check.
