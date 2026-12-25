# Segment: Sales and outreach (research leads, personalise, follow up)

Assessed 2026-12-25. **Weighted total: 3.45 / 5.**

## 1. What the catalogue has

Membership was decided by hand, after a keyword search of the final set (`data/skills.json`, status `winner`, 346 skills) for sales, outreach, outbound, prospect, lead, CRM, follow-up, ICP, buyer and similar. A skill is **core** if its own job is finding, researching or selling to prospects, and **supporting** if an outreach flow needs it. Other keyword hits (CI "pipelines", "leads with the next action") were dropped.

| Skill | Score | Instruction quality /30 | Role |
|---|--:|--:|---|
| prospecting | 89.8 | 26 | core |
| sales-enablement | 89.8 | 26 | core |
| copywriting | 93.8 | 30 | supporting |
| customer-research | 93.8 | 30 | supporting |
| product-marketing | 93.8 | 30 | supporting |
| offers | 89.8 | 26 | supporting |
| competitor-profiling | 89.8 | 26 | supporting |
| cold-email-writer | 67.5 | 23.4 | job seekers writing to hiring managers, not sales |

So: **2 core sales skills, 5 supporting**. None is dedicated to cold email or follow-up sequences for sales. Three that would fill the gap are in the data but were cut by the vertical cap: `revops` 89.8, `emails` 87.8, `cold-email` 86.0 (all coreyhaines31/marketingskills). Lead-research skills that are tracked score low (`lead-research-assistant` 71.0, `lead-scoring` 60.4, `cold-outreach` 59.4).

Scores measure adoption, freshness, format and safety ([METHODOLOGY.md](../../METHODOLOGY.md)), **not tested output quality**. `prospecting` ships an upstream `evals/evals.json`; I did not run it.

**Autopilots: 3 core** (of 90), plus 1 adjacent. Autopilots have no numeric score.

| Autopilot | Stated time | Required inputs | Skills | Reviewed | Reported runs |
|---|---|--:|---|---|--:|
| prospect-list-to-first-meetings | 60 min | 2 | prospecting, sales-enablement, copywriting | 2026-12-23 | 0 |
| cold-outreach-kit | 40 min | 2 | customer-research, offers, copywriting, sales-enablement | 2026-12-23 | 0 |
| answer-new-leads | 30 min | 2 | product-marketing, xlsx, prospecting, copywriting, sales-enablement, doc-coauthoring | 2026-12-24 | 0 |
| win-a-client (adjacent: proposal) | 45 min | 3 | customer-research, offers, pricing, doc-coauthoring, docx, draft-nda | 2026-12-23 | 0 |

## 2. Demand evidence

**GitHub** (stars and last push read with `gh` on 2026-12-25). [Repository search "sales skills claude"](https://github.com/search?q=sales+skills+claude&type=repositories) returned 780 results, "claude code sales" 901.

| Repo | Stars | Last push |
|---|--:|---|
| [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (marketing and sales, broader than this segment) | 68,415 | 2026-12-22 |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) (has a `sales` plugin with outreach, account research, lead triage; stars cover the whole repo) | 38,613 | 2026-12-18 |
| [eracle/OpenOutreach](https://github.com/eracle/OpenOutreach) | 4,130 | 2026-12-24 |
| [zubair-trabzada/ai-sales-team-claude](https://github.com/zubair-trabzada/ai-sales-team-claude) | 1,668 | 2026-03-27 |
| [gooseworks-ai/goose-skills](https://github.com/gooseworks-ai/goose-skills) | 1,430 | 2026-11-28 |
| [growthenginenowoslawski/coldoutboundskills](https://github.com/growthenginenowoslawski/coldoutboundskills) | 904 | 2026-11-24 |
| [GortexAI/franco](https://github.com/GortexAI/franco) (created 2026-10-15) | 611 | 2026-12-25 |

Reading: many repos and recent activity, but dedicated sales skill packs sit in the hundreds to low thousands of stars. The catalogue does not track knowledge-work-plugins, which is the obvious first-party competitor.

**Product Hunt** (launch points, read through the Product Hunt connector):

- [Needle, agent-native outbound engine](https://www.producthunt.com/posts/needle-391a6980-1f80-4939-8a6d-535d2f72c156): 307 points, #3 of the day, 2026-10-21
- [Starnus](https://www.producthunt.com/posts/starnus): 546, #1, 2026-02-12
- [Lessie AI](https://www.producthunt.com/posts/lessie-ai-2): 393, #2, 2026-04-07
- [GojiberryAI](https://www.producthunt.com/posts/gojiberryai): 388, #1, 2026-03-02
- [Ava 2.0, AI BDR](https://www.producthunt.com/posts/ava-2-0): 317, #1, 2026-05-29
- [Jason Harness, GTM team inside your agent](https://www.producthunt.com/posts/jason-harness): 261, #5, 2026-12-14

Reading: strong and continuing launches, so people want this. It is also crowded with funded products that have contact data and sending, which skills do not.

**Reddit r/ClaudeAI: not verified.** Reddit is blocked to the search tool and a direct request returned no data. No upvote figures are claimed.

**X: posts found, engagement not verified** (fetch returned HTTP 402, so no like counts): [ColdIQ's Claude skills](https://x.com/itsalexvacca/status/2039388827098464754), [cold outreach with Claude Code](https://x.com/EXM7777/status/2119490887667634313), [Claude Code cold email campaigns](https://x.com/coldemailchris/status/2115151875163001199). Their existence shows practitioners write about it, not how popular it is.

**Hacker News** is weak: a [Show HN for Claude Code sales plugins](https://news.ycombinator.com/item?id=46313613) had 1 point.

## 3. Proposed hero autopilot: "Five leads, five emails worth sending"

**Job:** turn a short list of companies into researched, personalised first emails with two follow-ups each.

**Inputs** (2 required):
1. What you sell and the result it gives (2-3 sentences).
2. Up to 5 company names or URLs. If none, one sentence on who buys, and it proposes companies.

Optional: proof you can claim, people to exclude.

**Steps:**
1. `prospecting`: check fit, find one dated public fact per company, keep the source URL.
2. `sales-enablement`: one angle per company linking the fact to what you sell.
3. `cold-email` (must first be pinned into the final set): first email plus follow-ups at day 4 and day 9.
4. `humanizer`: remove AI tells without adding claims.

**Connectors:** none required (web search only). Offer Gmail **after** the result, to save drafts, never send.

**Done looks like:** one page with a card per company (fact, source link, why it fits, three emails).
- Each source URL opens without sign-in and contains the fact.
- Each first email is under 100 words and uses that company's fact.
- No email could be sent to another company on the list unchanged.
- No customer, number or result appears that the user did not supply.
- No guessed email addresses; an opt-out line is present; nothing is sent.

This is mostly a shorter `prospect-list-to-first-meetings`. Change that one rather than add a fourth autopilot.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | Repeated top-5 Product Hunt launches and active GitHub repos. Not 5: Reddit and X engagement unverified, sales-only skill packs are modest in stars. |
| Skill depth | 20% | 3 | Research and writing covered (89.8, 93.8), but the cold-email/follow-up skill is cut from the final set and nothing has been output-tested. |
| Judgeable "done" | 15% | 4 | Sources, word counts, fact reuse and invented claims are checkable. "Would get a reply" is not. |
| Time to wow | 15% | 3 | 5 companies could plausibly finish under 5 minutes, but this is unmeasured; current autopilots state 30-60 minutes and blocked sites can stall research. |
| Shareability | 15% | 2 | Output names real prospects and the user's pitch; few people will post it. |
| Low setup | 10% | 5 | Zero required connectors; Gmail and HubSpot optional. |

**Total:** 0.25x4 + 0.20x3 + 0.15x4 + 0.15x3 + 0.15x2 + 0.10x5 = **3.45**

## Main weaknesses

- No contact data or email verification without Apollo, Clay or similar, which is what funded competitors sell. The user still has to find the address.
- Sales people judge by replies and meetings, which the product cannot observe.
- Zero reported runs on every relevant autopilot, so there is no proof any of them works for users.
- Cold email carries legal and reputation risk (opt-out, postal address, data source rules); the drafts-only rule must stay.
- Before choosing this segment: run the hero flow on 3 real sellers, time it, and ask if they would send the emails unedited.
