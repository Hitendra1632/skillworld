# SEO article from a keyword

Turn one search phrase and your own real experience into a brief, a finished article and the hidden page data that search engines read.

**For:** marketer · **Time:** 40 min · **Needs:** nothing

## Steps

1. **seo-content-brief** (AgriciDaniel): Plan the article: search intent, outline with section lengths, title and description, and what new value it adds. Hands on a brief the draft can follow section by section.
2. **copywriting** (coreyhaines31): Write the full article in one pass, following the brief and using only the person's own facts. Hands on a draft with every missing fact marked [ADD: ...].
3. **copy-editing** (coreyhaines31): Tighten the article, fix clarity and remove machine-sounding phrases.
4. **seo-schema** (AgriciDaniel): Generate the hidden page data (Article details that search engines read) for the page.

## Works better connected (optional)

- **Google Search Console**: Shows the searches where you are already close to page one. Without it: Works from the keyword you give, or from a Performance export if you attach one.
- **Google Analytics**: Shows which of your pages already do well. Without it: Uses your description of the business.
- **DataForSEO**: Shows the ten results that come up today for your phrase. Without it: Uses the links or notes you paste, or a web search if there is one.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are non-empty: article-brief.md, article-draft.md, article.md and article-schema.json. Check it by: Run ls -l on the output folder (or test -s for each file) and confirm all four names are present with size above 0.
- `title-description-limits`: The brief gives a title of 60 characters or fewer and a meta description of 155 characters or fewer. Check it by: Open article-brief.md, copy the title and the description lines, and count their characters with python3 len(); confirm 60 or fewer and 155 or fewer.
- `keyword-in-h1-and-first-sentence`: The exact keyword the user gave appears word for word in the H1 and in the first sentence of article.md. Check it by: Take the keyword from the user's inputs; grep -i -F it in the first '# ' heading line and in the first prose sentence of article.md, above any '---' line.
- `no-unmarked-gaps`: Every missing fact in article.md is marked as [ADD: ...] and no bare placeholder such as TODO, TBD, XXX or '[to confirm]' remains. Check it by: grep -n -E 'TODO|TBD|XXX|\[to confirm\]|\[ADD\]' article.md and confirm no match; every bracketed gap must use the form [ADD: text].
- `numbers-match-inputs`: Every price, duration and count in article.md comes from something the person typed (keyword, business_description, my_experience, extra_material or checkpoint answers), or is correct arithmetic on those figures, with their currency; no invented statistic, quote or percentage. Check it by: Give the judge the inputs and the checkpoint answers word for word. Extract figures from article.md above the '---' line with grep -o -E '[0-9]+([.,][0-9]+)*', ignoring list numbering and text inside [ADD: ...]. Trace each to those sources (number words count) or recompute it from them; fail on any figure or percentage that cannot be traced.
- `edit-notes-separated`: article.md has a '---' line followed by an 'Edit notes' section, and the article text above the line contains no edit notes. Check it by: grep -n '^---$' article.md and grep -n 'Edit notes' article.md; confirm the Edit notes heading comes after the '---' line and not before.
- `schema-valid-json`: article-schema.json parses as JSON with @type Article, a headline matching the article H1, and [ADD: ...] placeholders for author, dates and page URL. Check it by: Run python3 -c "import json;d=json.load(open('article-schema.json'));print(d['@type'],d['headline'])"; confirm @type is Article, the headline equals the H1 of article.md, and grep -c 'ADD:' article-schema.json is at least 3.

## Try it

> Run the seo-article-from-keyword autopilot. My keyword is: <search phrase>. My business: <one sentence>.
