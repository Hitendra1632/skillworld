# Segment: marketing and content (blog, social, newsletter, repurposing)

Assessed 2026-12-25. Weighted total: **3.65 / 5**.

## 1. Supply in the catalogue

**How membership was decided** (judgment, not a data field): an autopilot is core if its main output is text content to publish through a blog, social account, newsletter or podcast page. A skill is core if it plans, writes, edits, humanizes or illustrates that content. The final set means the 346 entries in `data/skills.json` with a `local_path`.

**Core skills: 15, mean score 87.2.**
content-strategy, social, copywriting, copy-editing 93.8; image 92.8; seo-content-brief 89.1; seo-cluster 88.9; humanizer 88.0; baoyu-article-illustrator, baoyu-cover-image, baoyu-post-to-wechat 84.7; transcribe 82.0; avoid-ai-writing 80.3; ai-writing-detector 79.0; content-humanizer 78.6.

Adjacent skills (video, growth, SEO publishing) add at least 17 more, e.g. ai-seo 96.9, marketing-plan 93.7, video 93.8, autoclip 73.9.

**Core autopilots: 7.** Autopilots have no score of their own, so the figures are the mean and minimum of their step skills' scores.

| Autopilot | Stated time | Steps | Mean | Min |
|---|---|--:|--:|--:|
| repurpose-one-into-ten | 40 min | 4 | 93.5 | 92.8 |
| podcast-episode-kit | 35 min | 4 | 93.5 | 92.8 |
| weekly-newsletter | 45 min | 6 | 93.1 | 89.9 |
| content-week | 40 min | 7 | 92.1 | 88.0 |
| seo-article-from-keyword | 40 min | 4 | 91.4 | 88.9 |
| video-to-written-content | 30 min | 5 | 90.5 | 82.0 |
| make-writing-human | 15 min | 4 | 85.3 | 79.0 |

Adjacent autopilots: lead-magnet-and-signup-page, ad-creative-set, brand-kit, long-video-to-shorts, idea-to-short-video, idea-to-explainer-video.

**What the scores do not show.** They measure stars, freshness, format, written instructions and safety (`METHODOLOGY.md`), not output quality. `data/autopilots_health.json` has zero reported runs for these autopilots.

## 2. Demand evidence

### GitHub (read with `gh api` on 2026-12-25)

| Repo | Stars | Last push |
|---|--:|---|
| [blader/humanizer](https://github.com/blader/humanizer) | 84,361 | 2026-12-24 |
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 68,415 | 2026-12-22 |
| [sergebulaev/linkedin-skills](https://github.com/sergebulaev/linkedin-skills) | 6,822 | 2026-12-23 |
| [conorbronsdon/avoid-ai-writing](https://github.com/conorbronsdon/avoid-ai-writing) | 7,043 | 2026-12-25 |
| [charlie947/social-media-skills](https://github.com/charlie947/social-media-skills) | 5,024 | 2026-12-24 |
| [Jakeschincariol/linkedin-agent-skill](https://github.com/Jakeschincariol/linkedin-agent-skill) | 4,876 | 2026-09-17 |
| [AgriciDaniel/claude-repurpose](https://github.com/AgriciDaniel/claude-repurpose) | 186 | 2026-04-10 |

- Writing that sounds human and LinkedIn/social draw large numbers.
- Repurposing by name is weak: the top result of one search ("content repurposing claude", 86 results) has 186 stars; newsletter search ("claude skill newsletter", 147 results) tops out at 145.
- Stars count interest, not use, and I did not check them for inflation.

### Product Hunt (points from the Product Hunt connector)

- [Postiz](https://www.producthunt.com/products/postiz): 1,156 (2024), 525 (May 2026), has an MCP server.
- [Narrato AI Content Genie](https://www.producthunt.com/products/narrato): 1,061 (2023).
- [ContentRadar](https://www.producthunt.com/products/contentradar), writing and podcasts to posts: 977 (2024).
- [ProdShort](https://www.producthunt.com/products/prodshort): 687 (April 2026).
- [StoryChief Connect](https://www.producthunt.com/products/storychief-io), publish from Claude: 142 (July 2026).

This shows a real and crowded market. Most single-purpose repurposing launches seen scored 100 to 150 (e.g. [Repurposa](https://www.producthunt.com/products/repurposa) 143, [Disperse](https://www.producthunt.com/products/disperse) 137).

### Reddit and X: not verified

- **Reddit r/ClaudeAI:** could not open. The search endpoint returned an HTML page instead of data, and web search refuses reddit.com. No upvote figures.
- **X:** web search found promotional posts, e.g. [a viral-format skill](https://x.com/aribk24/status/2120136206784557366) and [a video clipping pipeline](https://x.com/VaibhavSisinty/status/2062066841854566477). Opening a post returned HTTP 402, so I have no like counts, and their view claims are self-reported.

## 3. Hero autopilot: a tightened repurpose-one-into-ten

**Job:** "Paste one thing you already wrote. Get ten ready-to-post pieces in your voice."

**Inputs**
- Required: the source piece (500 words or more works best, per the example run notes); the platforms.
- Optional, never blocking: two writing samples, start day, link. The current version also requires `send_rhythm` and `website`; make both optional.

**Steps**
1. `social` (93.8): pick the moments in the source and draft the pieces per platform.
2. `copywriting` (93.8): newsletter section and subject lines.
3. `humanizer` (88.0): remove machine phrasing. New step.
4. `copy-editing` (93.8): check every fact against the source, then assemble.

`image` briefs move to an optional follow-up. Replace the mid-run checkpoint with one review at the end.

**Connectors:** none. Google Drive (read) and a scheduler such as Buffer or Typefully (drafts only) stay optional offers after the result.

**Done means**
- `ten-pieces.md` has pieces numbered 1 to K; K is 10 unless the source is too thin and the file says so.
- Each piece fits its platform's length limit (to add: not among the current checks).
- Every number, name and outcome appears in the source.
- No run of four or more words copied, apart from deliberate quotes.
- Gaps are marked `[to confirm: ...]`.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Large stars for marketing and humanizing repos and high-point launches; repurposing itself is thin, and Reddit/X are unverified. |
| Skill depth | 20% | 4 | Every hero step has a skill scoring 88 or more; none is shown tested on output quality, and `image` can only write briefs without tools. |
| Judgeable "done" | 15% | 4 | Counts, lengths and source-tracing are objective; whether a post is good or sounds like you is not. |
| Time to wow | 15% | 3 | Paste-in with no setup, but the current version states 40 min; under 5 min for the trimmed one is my untested expectation. |
| Shareability | 15% | 2 | The output is the user's own drafts, which they post as their own; little reason to show which tool made them. |
| Low setup | 10% | 5 | Zero connectors required. |

Total: 1.00 + 0.80 + 0.60 + 0.45 + 0.30 + 0.50 = **3.65**

## Main weaknesses

- Plain Claude already repurposes a pasted article in one prompt. The case for the autopilot rests on the fact checks and voice matching, which need a side-by-side test.
- Crowded on both sides: free skill packs and funded SaaS with scheduling.
- Before committing: time three real runs, compare them blind with a one-line prompt, and have a person check the Reddit and X demand.
