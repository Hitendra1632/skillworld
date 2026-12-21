# SEO site audit

Find why a site is not ranking and get a prioritised fix list.

**For:** marketer · **Time:** 40 min (less if your site cannot be opened) · **Needs:** internet access, code execution (optional; if the skill helper scripts are missing, fetch pages directly)

## Steps

1. **seo-audit** (coreyhaines31): Find why the site lost traffic or is not ranking. 'Do this first' is exactly one action, never a choice. If what_changed names a move, redesign or new address, it is the old-address test: type three old page addresses and see whether each lands on the right new page (a redirect sends an old address to the new one). Otherwise it is the Search Console check, unless search_console is a plain yes ('yes i think' is not sure): sign in with the Google account you or your helper would have used; if your shop is listed at search.google.com/search-console you have it; else Google asks you to prove the site is yours [to confirm on Google's page]; choose the whole web address, ask the helper first. Reports stay empty for days. The other action goes under 'Do this second'; the old-address test goes under 'If you learn something was moved'.
2. **seo-technical** (AgriciDaniel): Check speed, how pages look on a phone, and security headers (safety settings the site sends to browsers).
3. **seo-content-brief** (AgriciDaniel): Write briefs for the three pages named in 'Pages used by later steps' in audit.md.
4. **schema** (coreyhaines31): Check and suggest structured data for the key pages.
5. **seo-sitemap** (AgriciDaniel): Check the sitemap and note what to change.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: All five files audit.md, technical.md, content-briefs.md, schema-fixes.md and sitemap-notes.md exist in seo-site-audit-output/ and none is empty. Check it by: Run ls -l seo-site-audit-output/ and confirm all five names are listed with size above 0.
- `do-this-first-single`: audit.md has a 'Do this first' section containing exactly one action, with no 'or' choice and no second action. Check it by: Open audit.md, find the 'Do this first' heading and count the actions under it (must be 1); grep -n -i ' or ' within that section.
- `audit-restates-inputs`: audit.md has a 'What you told me' section that restates the user's website_url, and writes 'not answered' for every skipped input. Check it by: Open audit.md and compare the section line by line with the user's inputs; grep -c 'not answered'.
- `no-admin-addresses`: No output file contains /admin, /wp-admin or /login addresses, and no password or credential appears. Check it by: grep -n -i -E '/admin|/wp-admin|/login|password' audit.md technical.md content-briefs.md schema-fixes.md sitemap-notes.md must return nothing that echoes a user address.
- `briefs-match-audit-pages`: content-briefs.md covers exactly the pages listed under 'Pages used by later steps' in audit.md and uses no other page or keyword. Check it by: Extract page names from the audit.md table and from the content-briefs.md headings and diff the two lists.
- `unverified-marked`: Every search volume, word count, menu path and Google-page instruction is marked [to confirm], and schema-fixes.md has no bare placeholder price: each unfilled value is written as REPLACE_ and preceded by 'Do not paste until every REPLACE_ value is filled in.' Check it by: grep -n -E '[0-9]+ ?(searches|words)' content-briefs.md and check each hit carries [to confirm]; grep -c 'REPLACE_' schema-fixes.md and grep -c 'Do not paste until every REPLACE_' schema-fixes.md (the second count must be at least the number of JSON-LD blocks).
- `schema-json-valid`: Every JSON-LD block in schema-fixes.md parses as valid JSON. Check it by: Extract each fenced json block from schema-fixes.md and run python3 -c 'import json,sys; json.load(sys.stdin)' on it; all must exit 0.
- `unopenable-site-honest`: If the site could not be opened, the files say so (audit.md contains 'I could not open it from here', technical.md has at most 8 'Check yourself' lines, schema-fixes.md says it is a blank form, sitemap-notes.md says nothing here is measured); otherwise no file contains those phrases. Check it by: grep -n -i 'could not open it from here|blank form|nothing here is measured' across the outputs and count lines under 'Check yourself' in technical.md.

## Try it

> Run the seo-site-audit autopilot for: <my website address>. If you cannot open the site, still give me a plan from my description and say clearly what you could not check.
