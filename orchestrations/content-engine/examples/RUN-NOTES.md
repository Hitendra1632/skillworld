# RUN-NOTES: content-engine (played by Claude as conductor, fictional user Tidewell)
## Result
Ran end to end, with a "change" loop at stage 1 and a resume test after stage 2. It works as a skeleton but only the writing steps are real; every web/data step is SIMULATED. Honest rating: usable for planning and drafting, weak for SEO audit and monthly review.
## What was simulated or placeholder
- search-foundation (all 5 files): no network; seo-audit/technical/schema/sitemap findings are templates; technical needs `${CLAUDE_PLUGIN_ROOT}/scripts/claude-seo`, which is not shipped with the skill folder.
- pillar-brief.md and article-brief.md: no SERP research; competitor analysis left empty.
- monthly-review.md: all numbers are EXAMPLE.
- Images: briefs only. No email/social tools used.
## Broken handoffs and misfits
1. Stage `strategy` is `parallel: true` but `seo-content-brief` needs the "top pillar" from `content-strategy`, so they are not independent; a parallel run would brief a guessed topic.
2. Stage `search-foundation` autopilot saves to `./seo-site-audit-output/`, `weekly-production` to `./content-week-output/`; the conductor says save into `./content-engine/`. The `saves` entries "seo audit" and "weekly content" are not filenames, so state cannot list files exactly.
3. Duplicate work: seo-site-audit step 3 (briefs) and content-week steps 1-2 (`content-strategy`, `seo-content-brief`) redo stage 1 work. Weekly autopilot should read content-strategy.md and take the next topic from it; the conductor never says so, and autopilot input `topic_and_audience` is asked again every week.
4. "Only if there is a website to audit" has no skip path in the map or gate; the conductor has to improvise.
5. `analytics` skill does tracking plans/GA4/UTMs, not "read the month's numbers"; no data source exists. `ab-testing` needs traffic; a new site cannot reach sample size (skill itself warns).
6. `social` skill offers scheduling/"publishing from your agent"; had to be overridden by rule 5. `image` asks about API keys. `doc-coauthoring` is interactive (autopilot overrides). `content-strategy` asks ~10 context questions that the two inputs do not cover.
7. STATE template: no field for autopilot output folder, current topic, or loop count; "stage 3 of 4" repeats misleadingly for loops.
## Suggested edits to orchestration.json
- stage `strategy`: set `"parallel": false` (or drop it).
- stage `strategy`, run[1]: replace `seo-content-brief` goal with "Turn the top pillar from content-strategy.md into a content brief." ; optionally add `{"skill":"seo-cluster","goal":"Group the pillar keywords into hub-and-spoke clusters."}` (seo-cluster is in the final set).
- stage `search-foundation`: saves -> ["seo-site-audit-output/audit.md","seo-site-audit-output/content-briefs.md"] and goal "Skip this stage (say so) if there is no website."
- stage `weekly-production`: add goal "Take the next unwritten topic from content-strategy.md; do not re-plan the strategy." ; saves -> ["content-week-output/article.md","social-posts.md","newsletter.md"].
- stage `monthly-review`: replace `analytics` with `seo-google` (reads Search Console/GA4 organic data, final set) and keep `analytics` only as goal "Set up UTMs and events so next month has data"; ab-testing goal -> "Pick one test only if traffic allows; otherwise pick a subject-line test".
- inputs: add optional `weekly_hours` ("How many hours a week can you spend on content?") and `formats` so content-strategy needs fewer questions.

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
