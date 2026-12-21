# RUN-NOTES: content-week
Run with made-up input; interactive questions assumed away; no live research.

Handoffs: all 7 steps ran and each read file existed. Step 1 article-brief output fine.
Issues:
- Step 3 `doc-coauthoring` is a 3-stage interactive workflow (context dump, section-by-section, reader test). For a one-shot autopilot it does not fit; I produced a straight draft from the brief. Recommend autopilot text for step 3: "Draft the article from the brief in one pass; skip the reader-testing stage unless the person asks." Consider swapping to `copywriting` or a plain writing skill for the draft.
- Step 2 `seo-content-brief` expects live SERP/sitemap fetch; with no site (new topic, no URL) the Website Relevance Rule has nothing to read. Recommend adding optional input `website_url` to autopilot.json inputs, or note "if no site, rely on topic only".
- Step 7 `image` assumes image-generation keys/tools; briefs were the only realistic output. Autopilot already says briefs; OK.
- Step 4 humanizer: worked, small edits only.
- Step 1 `content-strategy` asks many questions; autopilot collects only topic_and_audience. Recommend adding inputs `goal` and `product_name` (optional) to autopilot.json.
