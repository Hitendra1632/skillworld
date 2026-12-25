# Segment: documents and office work

Reports, decks, spreadsheets, contract summaries. Assessed 2026-12-25.

**Weighted score: 3.80 / 5.** Demand and core file skills are strong. Contract summary is a gap, the niche is crowded, and no run here has yet proved a finished .pptx.

## 1. What we have

**Membership was decided by hand**: the main deliverable is a report, deck, spreadsheet, PDF/Word file or contract. Source: `data/skills.json` (status `winner`, 346 skills) and `data/autopilots.json`. Skills that only mention "report" or "document" (code, security, research) are left out.

### Skills: 12 in the final set

| Skill | Score | Skill | Score |
|---|--:|---|--:|
| pptx | 98.3 | theme-factory | 89.5 |
| doc-coauthoring | 93.5 | pptx-html-fidelity-audit | 87.8 |
| docx | 91.5 | baoyu-slide-deck | 84.7 |
| pdf | 90.5 | pdf-processing-pro | 84.0 |
| xlsx | 87.5 | presenting-conference-talks | 83.7 |
| make-pdf | 83.3 | draft-nda | 81.8 |

- Left out as peripheral: esign-field-placement, baoyu-url-to-markdown, markdown-html-orchestrator, canvas-design, daily-production-report, postmortem-writing.
- **No contract-review or summary skill made the set.** The two `contract-review` entries are below the bar at 66.6 and 61.4.
- Scores measure structure, stars, freshness and safety. They do not measure results from running the skill (`METHODOLOGY.md`, "Known limits").

### Autopilots: 6 core, 4 adjacent

Autopilots carry no score in the data. The table gives the scores of their step skills where I looked them up.

| Core autopilot | Steps | Time | Checks |
|---|---|---|--:|
| data-to-board-deck | xlsx 87.5, pandas-pro 85.5, theme-factory 89.5, pptx 98.3 | 45 min | 8 |
| messy-spreadsheet-to-report | pandas-pro, xlsx, doc-coauthoring | 30 min | 8 |
| weekly-business-report | pandas-pro, analytics, doc-coauthoring | 20 min | 6 |
| investor-update | startup-metrics-framework, xlsx, doc-coauthoring, pdf | 30 min | 8 |
| nda-and-contract-starter | doc-coauthoring, draft-nda 81.8, docx | 25 min | 6 |
| turn-meetings-into-actions | transcribe, planning, doc-coauthoring | 20 min | 6 |

Adjacent: financial-model-starter, course-syllabus-and-slides, incident-postmortem-kit, receipts-to-expense-sheet. None summarizes or reviews a contract (the NDA one drafts).

`data/autopilots_reviewed.json` marks the core six reviewed on 2026-12-23. `data/autopilots_health.json` has zero user-reported runs in total.

## 2. Demand evidence

### GitHub (`gh api`, read 2026-12-25)

| Repo | Stars | Last push | Note |
|---|--:|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 212,160 | 12-22 | holds docx/pptx/xlsx/pdf, but the stars cover the whole repo |
| [hugohe3/ppt-master](https://github.com/hugohe3/ppt-master) | 86,872 | 12-24 | native PowerPoint from documents |
| [anthropics/financial-services](https://github.com/anthropics/financial-services) | 42,248 | 11-30 | adjacent |
| [anthropics/knowledge-work-plugins](https://github.com/anthropics/knowledge-work-plugins) | 38,613 | 12-18 | adjacent |
| [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) | 35,111 | 06-23 | web slides, quiet for six months |
| [iOfficeAI/OfficeCLI](https://github.com/iOfficeAI/OfficeCLI) | 34,330 | 12-22 | Word/Excel/PowerPoint for agents |
| [op7418/guizang-ppt-skill](https://github.com/op7418/guizang-ppt-skill) | 31,741 | 10-30 | HTML decks |
| [JimLiu/baoyu-skills](https://github.com/JimLiu/baoyu-skills) | 28,723 | 11-20 | mixed pack |
| [anthropics/claude-for-legal](https://github.com/anthropics/claude-for-legal) | 10,329 | 12-23 | legal workflows |
| [evolsb/claude-legal-skill](https://github.com/evolsb/claude-legal-skill) | 544 | 07-23 | contract review |

Slides draw far more interest than spreadsheets or contracts. A few repo searches for contract-review and spreadsheet skills returned only zero-star results. That sample is small (and search was rate-limited once).

### Product Hunt (launches in the past 12 months)

| Launch | Points | Day rank |
|---|--:|--:|
| [Chronicle 2.0](https://www.producthunt.com/posts/chronicle-2-0) | 712 | 2 |
| [Pitch Agent](https://www.producthunt.com/posts/pitch-agent) | 329 | 3 |
| [Folio AI, "Claude for PowerPoint, on steroids"](https://www.producthunt.com/posts/folio-ai) | 290 | 1 |
| [Alai 2.0](https://www.producthunt.com/posts/alai-2-0) | 285 | 4 |
| [Pitch MCP](https://www.producthunt.com/posts/pitch-mcp) | 142 | 5 |
| [Genspark for Excel](https://www.producthunt.com/posts/genspark-for-excel) | 111 | 8 |
| [GitLaw Integrations](https://www.producthunt.com/posts/gitlaw-integrations) | 104 | 17 |
| [Superlegal](https://www.producthunt.com/posts/superlegal) | 72 | 21 |

The pattern matches GitHub: decks lead, contracts trail. It also shows heavy competition, some of it well funded.

### Reddit and X

- **Reddit r/ClaudeAI: not obtained.** A direct request returned a block page, and web search is barred from reddit.com. No upvote counts are claimed.
- **X: not opened.** A fetch of one post returned HTTP 402. The following come from web search summaries only and are unverified: [a @claudeai post on Excel and PowerPoint sharing context](https://x.com/claudeai/status/2031790754637717772); a [second @claudeai post](https://x.com/claudeai/status/2133249367868092649) reported at 12.5M views about Skills in the Excel and PowerPoint add-ins (its ID and date look inconsistent, so treat it as doubtful).
- Anthropic ships file creation natively ([announcement](https://anthropic.com/news/create-files), seen in search results only). This confirms the need and also competes with us.

## 3. Hero autopilot: "Numbers in, board pack out"

A tightened `data-to-board-deck`, not a new build.

- **Job:** turn one spreadsheet and one question into a deck and a one-page summary whose numbers can be trusted.
- **Inputs:** one .xlsx or .csv; the decision or question; an optional target. Offer a sample file so a first run needs nothing.
- **Steps:**
  1. `xlsx`: clean a copy and log every change.
  2. `pandas-pro`: totals, findings, a plain first-line answer. Flag partial periods and small samples.
  3. `theme-factory`: apply a default theme without stopping to ask.
  4. `pptx`: 5 slides with native charts and speaker notes.
  5. `doc-coauthoring`: a one-page summary. `pdf` exports it if available.
- **Connectors:** none required. Google Drive/Sheets optional, read-only. Drop Stripe from the first-run path. Needs code execution.
- **Done:**
  - deck.pptx and summary.md exist and open;
  - cleaned row count equals input rows minus logged removals;
  - every number on every slide and in the summary recomputes from the cleaned file;
  - each slide title states a finding;
  - line one answers the question or says "cannot answer yet" and why;
  - unconfirmed assumptions are marked.
- **For under 5 minutes:** one checkpoint at most (now several possible questions while cleaning), defaults instead of questions, and an assumptions list at the end. This is a target, not measured.
- **Later:** contract summary, only after a tested review skill passes the bar. It would need a "not legal advice" notice and clause quotes a judge can check.

## 4. Scores

| Criterion | Weight | Score | Reason and evidence |
|---|--:|--:|---|
| Demand | 25% | 4 | ppt-master 86.9k stars, Chronicle 712 points. Not 5: Reddit and X unverified, contract interest much weaker, native Claude covers the basics. |
| Skill depth | 20% | 4 | pptx 98.3, xlsx 87.5, docx 91.5, pdf 90.5. Not 5: scores are not run tests, and no contract-review skill passes. |
| Judgeable "done" | 15% | 4 | Counts, totals and slide numbers are recomputable; `data-to-board-deck` already has 8 checks. Deck quality and insight stay subjective. |
| Time to wow | 15% | 3 | A sample file makes a fast demo plausible, but the current estimate is 45 minutes and the example run built no binary deck. |
| Shareability | 15% | 3 | A before/after deck shows well. Real board data and contracts are private, and AI decks are common. |
| Low setup | 10% | 5 | No connector needed. Code execution is still required. |

**Total:** 0.25×4 + 0.20×4 + 0.15×4 + 0.15×3 + 0.15×3 + 0.10×5 = **3.80 / 5**

## Weaknesses to settle before choosing this segment

1. `autopilots/data-to-board-deck/examples/RUN-NOTES.md` says the run used made-up data and built no .xlsx or .pptx, because the libraries were missing. I did not run it again.
2. The difference from plain Claude must be the checked numbers. "Makes a deck" is not enough.
3. Contract summary should not be promised yet.
4. "Documents and office work" is broad. Narrow it to "spreadsheet to trusted deck".
