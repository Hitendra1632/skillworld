# Segment: founders and solo builders launching a product

Assessed 2026-12-25. Weighted score: **3.75 / 5**.

## 1. What we already have

**How membership was decided.** By hand, not by category field. A final-set skill (`status: winner` in `data/skills.json`) counts if it directly helps produce or decide something for a launch: research, positioning, offer or price, landing page or copy, brand or visual, launch plan, posts, SEO, pitch deck, launch video, first outreach. Another reader could draw the line a few skills either way.

**Skills: 41 of 346.** Mean score 89.5, median 89.8.

| Group | Skills (score) |
|---|---|
| Plan and position | launch 93.8, product-marketing 93.8, marketing-plan 93.7, content-strategy 93.8, offers 89.8, pricing 89.8, before-you-build 83.3 |
| Research | customer-research 93.8, competitive-landscape 90.1, competitor-profiling 89.8, competitive-intel 82.6 |
| Copy and posts | copywriting 93.8, copy-editing 93.8, social 93.8, ad-creative 89.8, unslop 89.4, humanizer 88.0 |
| Page and visuals | design-taste-frontend 88.0, impeccable 87.6, frontend-design 83.7, image 92.8, banner-design 89.8, brand 89.4, pptx 98.3 |
| Capture and reach | lead-magnets 91.8, popups 90.8, free-tools 90.8, prospecting 89.8, cold-email-writer 67.5 |
| SEO | ai-seo 96.9, seo-geo 92.9, seo-technical 88.1, seo-audit 88.8, seo-content-brief 89.1, schema 92.8, seo-schema 88.9, site-architecture 93.8, programmatic-seo 93.8 |
| Video | brag 83.1, repo-launch-video 80.0, video-shotcraft 78.4 |

**Autopilots: 6 core, 6 adjacent (of 90).** Autopilots carry no score of their own, so the number is the mean score of the skills in their steps.

| Core | Mean | Time stated | Adjacent | Mean | Time stated |
|---|---|---|---|---|---|
| launch-a-product | 94.0 | 45 min | lead-magnet-and-signup-page | 92.6 | 40 min |
| pricing-page | 91.8 | 40 min | seo-article-from-keyword | 91.4 | 40 min |
| validate-an-idea | 89.5 | 30 min | seo-site-audit | 89.3 | 40-60 min |
| brand-kit | 89.2 | 40 min | app-store-launch-kit | 86.0 | 30 min |
| competitor-teardown | 88.1 | 40 min | launch-video | 80.3 | 60 min |
| landing-page-from-brief | 87.3 | 45 min | product-demo-video | 77.8 | 40 min |

**What the scores do not show.**
- Skill scores are computed from adoption, freshness, spec, quality, safety and curation (`METHODOLOGY.md`, `scripts/evaluate.py`). They are not results of running the skill.
- `tests/platforms/launch-a-product.md` has every real-run row empty. `data/autopilots_health.json` shows 0 reported runs.
- No final-set skill is dedicated to Product Hunt or X threads. `launch` has a Product Hunt section and `social` covers threads. A tweet skill, `hermes-tweet`, is marked excluded.

## 2. Demand evidence

**GitHub** (read with `gh api` on 2026-12-25; stars show interest, not use).

| Repo | Stars | Last push | Note |
|---|---|---|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) | 68,415 | 2026-12-22 | marketing skills, includes launch and copy |
| [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo) | 36,851 | 2026-12-24 | SEO only |
| [slavingia/skills](https://github.com/slavingia/skills) | 11,375 | 2026-04-14 | founder playbook, quiet since April |
| [Jakeschincariol/founder-skill](https://github.com/Jakeschincariol/founder-skill) | 7,104 | 2026-10-07 | created and last pushed the same day |
| [emotixco/claude-skills-founder](https://github.com/emotixco/claude-skills-founder) | 1,094 | 2026-12-22 | |
| [ognjengt/founder-skills](https://github.com/ognjengt/founder-skills) | 739 | 2026-05-18 | |
| [sergebulaev/x-skills](https://github.com/sergebulaev/x-skills) | 229 | 2026-12-23 | X posts |

Repo searches for "pitch deck skill" returned only repos with 0-4 stars. Broad repos such as [garrytan/gstack](https://github.com/garrytan/gstack) (145,765) are mostly engineering and are not counted as segment demand.

**Product Hunt** (points and daily rank from the Product Hunt connector).

| Launch | Points | Day rank | Date |
|---|---|---|---|
| [GStack](https://www.producthunt.com/posts/gstack) (mostly engineering) | 440 | 3 | 2026-03-13 |
| [The GTM Co-Founder](https://www.producthunt.com/posts/the-gtm-co-founder) | 391 | 1 | 2026-08-08 |
| [Submit.DIY](https://www.producthunt.com/posts/submit-diy) | 221 | 5 | 2026-04-17 |
| [LaunchForge](https://www.producthunt.com/posts/launchforge) (page, posts, PH draft) | 94 | 13 | 2025-10-29 |
| [Minimalist Entrepreneur Skills](https://www.producthunt.com/posts/the-minimalist-entrepreneur-skills) | 94 | 16 | 2026-09-15 |
| [LikeTony.ai](https://www.producthunt.com/posts/liketony-ai) | 76 | 32 | 2026-05-07 |

**Reddit r/ClaudeAI: no evidence gathered.** Reddit is closed to the search tool and a direct request returned a block page. No upvote figures are claimed.

**X:** search found launch and founder-pack posts, for example [Pika's Founder Starter Kit](https://x.com/pika_labs/status/2060053796001399035) and [a "48 Founder Skills" giveaway](https://x.com/jack_9947/status/2086855963575734533). The posts were not opened, and no like or repost counts were seen.

**Hacker News** (Algolia API), weak response: [AI Marketing Skills for Claude Code](https://news.ycombinator.com/item?id=47154377), 4 points; [email marketing skill](https://news.ycombinator.com/item?id=47096335), 10 points.

**Reading.** Interest is real and the space is crowded. A free 68k-star marketing pack already covers most of the steps, and the "launch kit generator" idea has shipped on Product Hunt several times with modest points. Nothing here shows people finishing a launch with these tools or paying for it.

## 3. Hero autopilot: "Launch kit"

This should be a fast mode or successor of `launch-a-product`, not a thirteenth launch-adjacent autopilot.

**Job.** Turn a product link or a short description into everything needed to post today: a page, a Product Hunt listing, an X thread and a short pitch.

**Inputs.** One required: the product URL, repo folder, or 3-5 sentences. Optional: price, launch date. No other questions before the first draft.

**Steps.**
1. `product-marketing`: one-page positioning, with each claim tagged by the source it came from.
2. `copywriting`: landing copy, plus a title and meta description.
3. `design-taste-frontend` (or `frontend-design`): one self-contained `launch.html` that opens locally.
4. `launch`: Product Hunt name, tagline, description, maker's first comment, day-of checklist.
5. `social`: X thread.
6. `copy-editing`, then `unslop`: remove unsupported claims and machine-sounding phrasing.
7. Judge (`autopilots/_judge`).

Deck (`pptx`), competitor research and a full SEO audit are offered afterwards. Keeping them in the main run would break the 5-minute target.

**Connectors.** None required. Optional: GitHub, read only, to check claims against what is built. URL input needs web fetch; without it, paste the text.

**Done means.**
- `launch.html`, `positioning.md`, `product-hunt.md`, `x-thread.md`, `pitch.md` exist and are non-empty.
- Every product claim traces to the input or the fetched page, or is tagged `[to confirm]`.
- No invented price, user count, testimonial or date.
- Tagline and each thread post fit the platform limits. Set the limits from the platforms' current docs; they were not checked for this report.
- The page opens with no console errors, has one primary call to action, and fits a phone-width screen.

The judge can check these. It cannot check whether the copy will persuade anyone or whether the page looks distinctive.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|---|---|---|
| Demand | 25% | 4 | Large star counts and a #1-of-day launch for a founder skill pack. No Reddit or X engagement data, and much of the demand is already served free. |
| Skill depth | 20% | 3 | A skill exists for every step (83.7-93.8 in the draft). None is behaviourally tested, and Product Hunt and X threads are sections of general skills. |
| Judgeable "done" | 15% | 4 | Files, claim tracing, lengths and page checks are objective; copy quality is not. |
| Time to wow | 15% | 3 | One input and no setup make under 5 minutes plausible, but it is unmeasured. The current autopilot states 45 min, and page generation plus judging may overrun. |
| Shareability | 15% | 4 | The output is made to be published. People may not say a tool wrote their launch copy, and generic AI copy gets no shares. |
| Low setup | 10% | 5 | Zero required connectors. |

**Total:** 0.25x4 + 0.20x3 + 0.15x4 + 0.15x3 + 0.15x4 + 0.10x5 = **3.75 / 5**

**Biggest risks.**
1. Weak differentiation against free marketing packs and existing launch-kit products.
2. A launch happens rarely, so repeat use is low.
3. Both "under 5 minutes" and "great result" are untested.

**Cheapest next check.** Run the slim flow on three real products, time it, have the owners say whether they would post the output unedited, and fill the empty rows in `tests/platforms/`.
