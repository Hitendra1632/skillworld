# Content week

A week of content from one topic: plan, article, social posts, newsletter and image ideas.

**For:** marketer · **Time:** 40 min · **Needs:** nothing

## Steps

1. **content-strategy** (coreyhaines31): Plan the week's content and the order to publish it.
2. **seo-content-brief** (AgriciDaniel): Write a detailed brief for the main article.
3. **doc-coauthoring** (anthropics): Co-write the main article from the brief.
4. **humanizer** (blader): Make the article sound like a person wrote it.
5. **social** (coreyhaines31): Turn the article into five social posts.
6. **copywriting** (coreyhaines31): Write a short newsletter that points to the article.
7. **image** (coreyhaines31): Write image briefs for the article header and social graphics.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All seven output files exist and are non-empty in ./content-week-output/. Check it by: Run ls -l content-week-output/ and confirm content-plan.md, article-brief.md, article-draft.md, article.md, social-posts.md, newsletter.md and image-briefs.md each have size > 0.
- `plan-seven-days`: content-plan.md lists exactly seven days, Monday to Sunday, each with one piece or a rest day. Check it by: Open content-plan.md and count the day headings or rows; grep -ciE '^(#+ |\| ?)?(monday|tuesday|wednesday|thursday|friday|saturday|sunday)' should find 7 distinct days.
- `article-word-count`: article.md word count is within 10% of the target word count stated in article-brief.md. Check it by: Read the target in article-brief.md, run wc -w on article.md body below the copy-ready block, and compute the percent difference.
- `social-five-posts`: social-posts.md contains exactly five numbered posts, and Post 1 is a single question sentence. Check it by: grep -ciE '^#+ *post [1-5]' social-posts.md returns 5; open Post 1 and confirm it is one sentence ending in '?'.
- `newsletter-length`: newsletter.md body has 3 to 5 sentences and exactly one [link: ...] article-address placeholder. Check it by: Open newsletter.md, count sentences in the body excluding greeting and sign-off, and run grep -o '\[link:' newsletter.md | wc -l.
- `no-invented-numbers`: Every number, length or duration in article.md, social-posts.md, newsletter.md and image-briefs.md appears in your_facts or the input topic, or sits in a [to confirm: ...] marker. Check it by: Run grep -noE '[0-9]+' on each output file and compare each hit with the user's inputs; any number absent from the inputs and not inside a [to confirm] marker fails.
- `hedges-and-markers-kept`: Every figure the user hedged (I think, about, roughly) keeps the hedge or an own-line [to confirm: ...] marker in article.md, social-posts.md and newsletter.md, and no marker was removed between article-draft.md and article.md. Check it by: grep -c '\[to confirm' article-draft.md and article.md and compare counts (article.md >= draft); grep the user's hedged figures in each output and confirm the hedge or marker is adjacent.
- `must-fill-ends-image-briefs`: image-briefs.md ends with the sections 'Must fill before publishing', 'Optional' and 'Do this first', and the 'Do this first' action equals the first 'Must fill' item. Check it by: Open image-briefs.md, grep -n 'Must fill before publishing\|Optional\|Do this first' to confirm order at the end, and compare the first Must fill item with the Do this first line.

## Try it

> Run the content-week autopilot for: <topic and audience>
