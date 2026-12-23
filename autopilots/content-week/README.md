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

## Works better connected (optional)

- **Google Drive**: Uses your real source material and past pieces. Without it: Asks you to paste your facts.
- **Notion**: Uses your content calendar so nothing repeats. Without it: Asks what you published recently.
- **Social scheduler**: Saves the posts as drafts in your scheduler. Without it: Saves the posts as text files you can copy.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All seven output files exist and are non-empty in ./content-week-output/. Exception: if your_facts is still 'none' or blank after the one re-ask, only content-plan.md is required, and the check passes when it exists, is non-empty and no article, post, newsletter or image file was written. Check it by: Run ls -l content-week-output/ and confirm content-plan.md, article-brief.md, article-draft.md, article.md, social-posts.md, newsletter.md and image-briefs.md each have size > 0.
- `plan-seven-days`: content-plan.md lists exactly seven days, Monday to Sunday, each with one piece or a rest day. Check it by: Open content-plan.md and count the day headings or rows; grep -ciE '^(#+ |\| ?)?(monday|tuesday|wednesday|thursday|friday|saturday|sunday)' should find 7 distinct days.
- `article-word-count`: article.md word count, not counting [to confirm: ...] markers, is within 10% of the number on the 'Target words: N' line in article-brief.md. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: grep 'Target words:' article-brief.md. Take the article.md body below the copy-ready block, strip markers with sed 's/\[to confirm[^]]*\]//g', run wc -w, and confirm the difference from N is at most 10% of N.
- `social-five-posts`: social-posts.md contains exactly five numbered posts, and Post 1 is a single question sentence. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: grep -ciE '^#+ *post [1-5]' social-posts.md returns 5; open Post 1 and confirm it is one sentence ending in '?'.
- `newsletter-length`: newsletter.md body has 3 to 5 sentences and exactly one [link: add the article address] placeholder; one [link: your sign-up page] line is also allowed and is not counted as a sentence. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: Count body sentences, excluding greeting, sign-off and the sign-up link line. grep -o '\[link: add the article address' newsletter.md | wc -l prints 1; grep -o '\[link: your sign-up page' newsletter.md | wc -l prints 0 or 1.
- `no-invented-numbers`: Every factual figure (quantity, length, duration, price or result) in article.md, social-posts.md, newsletter.md and image-briefs.md appears in something the user typed (topic, facts, place or any other input) or sits in a [to confirm: ...] marker. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: Run grep -nE '[0-9]+' on the four files and compare each factual figure with all user inputs. Skip heading and list numbering, image pixel sizes and aspect ratios, character limits, web or link addresses and merge tags.
- `hedges-and-markers-kept`: Every figure the user hedged (I think, about, roughly) keeps the hedge or an own-line [to confirm: ...] marker in article.md, social-posts.md and newsletter.md, and no marker was removed between article-draft.md and article.md. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: grep -c '\[to confirm' article-draft.md and article.md and compare counts (article.md >= draft); grep the user's hedged figures in each output and confirm the hedge or marker is adjacent.
- `must-fill-ends-image-briefs`: image-briefs.md ends with the sections 'Must fill before publishing', 'Optional' and 'Do this first', and the 'Do this first' action equals the first 'Must fill' item. If your_facts is still 'none' or blank after the one re-ask, no article is written: this check passes as not applicable. Check it by: Open image-briefs.md, grep -n 'Must fill before publishing\|Optional\|Do this first' to confirm order at the end, and compare the first Must fill item with the Do this first line.

## Try it

> Run the content-week autopilot for: <topic and audience>
