# RUN-NOTES: seo-article-from-keyword

Run with a made-up candle studio. No web access, so the competitor and SERP parts of the brief are marked UNVERIFIED. All numbers are EXAMPLE.

## What did not fit
- seo-content-brief wants live SERP and sitemap fetches. Added a `how`: mark those parts UNVERIFIED and never invent URLs, rankings or volumes. Added optional inputs `website_url` and `competitor_notes`.
- copywriting is a page-copy skill and asks many questions. Added a `how`: write the full article in one pass from the brief and `my_experience`, leave [ADD: ...] for missing facts.
- seo-schema's detection part runs a plugin script that is not present here. Generation needs no script, so `how` says generate only, with placeholders for URL and dates.
- copy-editing runs seven sweeps; `how` asks for the full edited article plus short edit notes, no new facts.
- The brief's 1,100-word target is too long for the facts supplied; the run used about 600. The person should add more of their own material for longer pieces.

## Simulated
- Competitor research in the brief (no network).

## Changes made to autopilot.json
Added the `how` notes and optional inputs above, made the brief and the edit checkpoints, and listed fallbacks for edit and draft.
