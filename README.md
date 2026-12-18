# 🌍 skillworld

**World's best skills. Updated every day.**

Every Agent Skill on GitHub, scored and cut down to one winner per job.

Hundreds of repos now ship `SKILL.md` files for Claude Code, Codex, Cursor and other agents. Most are duplicates, half-finished or tied to one framework. skillworld pulls them all, scores every skill on the same rubric, keeps **one winner per job**, and publishes that final set here.

- 📥 **Pulls** every repo in [`sources.json`](sources.json): the repos from the viral "top skills" lists, plus the best repo found per vertical
- 🧮 **Scores** every skill out of 100: adoption, freshness, spec compliance, instruction quality, safety and curation ([METHODOLOGY.md](METHODOLOGY.md))
- 🧹 **Dedupes**: similar skills are clustered and only the top scorer per cluster is kept
- 🏆 **Publishes** the final set under [`skills/`](skills), grouped by vertical, each with a `SOURCE.md` scorecard and the upstream license
- 🔁 **Refreshes daily**: a GitHub Action re-pulls every source, re-scores and commits; see [CHANGELOG.md](CHANGELOG.md)

## Install

A skill is just a folder with a `SKILL.md` in it. Installing means copying that folder to where your agent looks for skills.

**1. Get skillworld** (once):

```bash
git clone --depth 1 https://github.com/Hitendra1632/skillworld
```

**2. Copy a skill into your agent's folder.** Run these from the folder where you cloned. Swap `engineering/systematic-debugging` for any skill under [`skills/`](skills).

| Agent | All your projects | One project only |
|---|---|---|
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenAI Codex | `~/.agents/skills/` | `.agents/skills/` |
| Cursor | `~/.cursor/skills/` | `.cursor/skills/` |
| GitHub Copilot | `~/.copilot/skills/` | `.github/skills/` |
| Gemini CLI | `~/.gemini/skills/` | `.gemini/skills/` |

**Claude Code**

```bash
mkdir -p ~/.claude/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.claude/skills/
```

**OpenAI Codex**

```bash
mkdir -p ~/.agents/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.agents/skills/
```

**Cursor**

```bash
mkdir -p ~/.cursor/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.cursor/skills/
```

**GitHub Copilot**

```bash
mkdir -p ~/.copilot/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.copilot/skills/
```

**Gemini CLI**

```bash
mkdir -p ~/.gemini/skills && cp -r skillworld/skills/engineering/systematic-debugging ~/.gemini/skills/
```

**Claude app (claude.ai and desktop)**

1. Zip the skill folder (the folder itself, not just the files inside it):
   ```bash
   (cd skillworld/skills/engineering && zip -r ~/systematic-debugging.zip systematic-debugging)
   ```
2. In Claude, open **Customize → Skills**, click **+**, choose **Create skill → Upload a skill**, and pick the ZIP.
3. Turn the skill on. Code execution must be enabled in your settings.

**Windows (PowerShell)**: change the last folder to match your agent.

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills"
Copy-Item -Recurse skillworld\skills\engineering\systematic-debugging "$HOME\.claude\skills\"
```

**3. Start a new session** and ask for the task as usual; the agent picks up the skill when it fits. You can also name it ("use the systematic-debugging skill").

**Whole vertical:** add `/*` to copy every skill in it, e.g. `cp -r skillworld/skills/design-frontend/* ~/.claude/skills/`.

**Update:** run `git -C skillworld pull`, then copy again. **Remove:** delete the skill's folder.

Don't install everything. Agents choose worse when they have hundreds of skills loaded. Pick 10–20 from the verticals you actually work in. Some skills also need tools from their original repo (check the skill's `SOURCE.md`), and skills can include scripts, so read one before you install it.

## Starter pack

If you only install a handful, start with these:

| Job | Skill |
|---|---|
| Think before building | `brainstorming`, `grill-me`, `to-spec` |
| Plan and execute | `writing-plans`, `executing-plans`, `planning-with-files` |
| Debug and test | `systematic-debugging`, `test-driven-development`, `verification-before-completion` |
| Keep code lean | `ponytail`, `ponytail-review` |
| Up-to-date library docs | `find-docs` (Context7) |
| UI that doesn't look AI-made | `impeccable`, `design-taste-frontend`, `unslop`, `hallmark`, `frontend-design` |
| Security | `security-audit` (Cloudflare) |
| SEO and AI search | `ai-seo`, `seo-geo` |
| Writing | `humanizer` |
| Build your own skills | `skill-creator`, `mcp-builder` |

## How the repo is organised

```
skills/<vertical>/<skill>/    final set (SKILL.md + upstream files + SOURCE.md scorecard)
LEADERBOARD.md                every skill, ranked within its vertical
data/skills.csv|json          raw scores for all skills
data/repos.json               per-repo stats
sources.json                  which repos are tracked (add yours with a PR)
curation.json                 reviewed overrides: category fixes, exclusions, pins
scripts/                      fetch.py (pull) and evaluate.py (score, rank, build)
```

## Credits and licenses

Every skill here belongs to its upstream author and keeps its upstream license. Each vendored folder has a `SOURCE.md` linking back and a copy of the upstream license (`LICENSE.txt` or `UPSTREAM-LICENSE`). Only repos with permissive licenses (MIT, Apache-2.0, CC-BY) are vendored. If you're an author and want a skill removed or re-pointed, open an issue. The skillworld scripts and docs are MIT.


## The final set (289 skills)

_Last updated 2026-12-18 · 2909 skills scored from 50 repos. Full ranking: [LEADERBOARD.md](LEADERBOARD.md)._


<details><summary><b>Security (defensive)</b> — 15 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`security-and-hardening`](skills/security/security-and-hardening) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/security-and-hardening) | Hardens code against vulnerabilities. Use when auditing an input handler for vulnerabilities, when handling user input,  |
| [`security-audit`](skills/security/security-audit) | 88.3 | [cloudflare/security-audit-skill](https://github.com/cloudflare/security-audit-skill/tree/main/skills/security-audit) | Security guidance and vulnerability review for codebases, APIs, services, CLI tools, libraries, and daemons. Use for sec |
| [`pci-compliance`](skills/security/pci-compliance) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/pci-compliance) | Implement PCI DSS compliance requirements for secure handling of payment card data and payment systems. Use when securin |
| [`rails-security`](skills/security/rails-security) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/pi/core/skills/rails-security) | Ruby on Rails security practices for Rails 7.1+ and 8.x apps. Covers production configuration, authentication, authoriza |
| [`claude-security`](skills/security/claude-security) | 84.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security/skills/claude-security) | Claude Security: scan the codebase (the whole repository or a scoped part of it), scan changes (this branch's or a pull  |
| [`k8s-security-policies`](skills/security/k8s-security-policies) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/kubernetes-operations/skills/k8s-security-policies) | Implement Kubernetes security policies including NetworkPolicy, PodSecurityPolicy, and RBAC for production-grade securit |
| [`sast-configuration`](skills/security/sast-configuration) | 83.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/security-scanning/skills/sast-configuration) | Configure Static Application Security Testing (SAST) tools for automated vulnerability detection in application code. Us |
| [`attack-surface-analysis`](skills/security/attack-surface-analysis) | 82.1 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-security/skills/attack-surface-analysis) | Attack surface analysis: a long audit in three stages (default attack surface reduction, early reachability audit, confi |
| [`secure-code-guardian`](skills/security/secure-code-guardian) | 81.8 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/secure-code-guardian) | Use when implementing authentication/authorization, securing user input, or preventing OWASP Top 10 vulnerabilities — in |
| [`post-quantum-cryptography-check`](skills/security/post-quantum-cryptography-check) | 81.8 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/security/post-quantum-cryptography-check) | Read-only check of whether a project's public site, API or MCP endpoint is ready for post-quantum cryptography and prote |
| [`ai-security`](skills/security/ai-security) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/ai-security) | Use when assessing an AI/ML system or LLM agent for prompt injection, jailbreaks, model inversion, data poisoning or too |
| [`information-security-manager-iso27001`](skills/security/information-security-manager-iso27001) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/skills/information-security-manager-iso27001) | Use when designing or running an ISO 27001 ISMS in HealthTech or MedTech: risk assessment, control implementation, certi |
| [`web-perimeter-owasp-2025-audit`](skills/security/web-perimeter-owasp-2025-audit) | 81.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/web-perimeter-owasp-2025-audit) | Passive, non-destructive web perimeter security auditing mapped to OWASP Top 10:2025 surface leads, CDN Unkeyed Header W |
| [`auth-implementation-patterns`](skills/security/auth-implementation-patterns) | 80.5 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/auth-implementation-patterns) | Master authentication and authorization patterns including JWT, OAuth2, session management, and RBAC to build secure, sc |
| [`isms-audit-expert`](skills/security/isms-audit-expert) | 79.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/enterprise-communication/isms-audit-expert) | Senior ISMS Audit Expert for internal and external information security management system auditing. Provides ISO 27001 a |

</details>

<details><summary><b>SEO & AI Search</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`ai-seo`](skills/seo-ai-search/ai-seo) | 95.0 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ai-seo) | When the user wants to get cited and recommended in AI answers (ChatGPT, Perplexity, AI Overviews), or asks why AI cites |
| [`programmatic-seo`](skills/seo-ai-search/programmatic-seo) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/programmatic-seo) | When the user wants SEO pages at scale from templates and data, or asks whether a page set will rank or look thin: locat |
| [`schema`](skills/seo-ai-search/schema) | 90.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/schema) | When the user wants to add, fix, or validate schema markup (JSON-LD), or asks which type fits a page or whether some mar |
| [`seo-hreflang`](skills/seo-ai-search/seo-hreflang) | 90.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-hreflang) | Hreflang and international SEO audit, validation, and generation. Detects common mistakes, validates language/region cod |
| [`seo-geo`](skills/seo-ai-search/seo-geo) | 90.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-geo) | Audit and improve content for AI Overviews and answer engines, including citability, entity clarity, crawler access, bra |
| [`seo-dataforseo`](skills/seo-ai-search/seo-dataforseo) | 88.6 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/dataforseo/skills/seo-dataforseo) | Live SEO data via DataForSEO MCP server: SERP analysis, keyword research (volume, difficulty, intent, trends), backlink  |
| [`seo-audit`](skills/seo-ai-search/seo-audit) | 86.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/seo-audit) | When the user wants to audit or diagnose SEO, or asks why traffic dropped, a page won't rank, or whether a setup like ca |
| [`seo-content-brief`](skills/seo-ai-search/seo-content-brief) | 86.4 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-content-brief) | Generate competitive SEO content briefs with per-section word counts, competitor scoring, keyword placement guidance, an |
| [`seo-cluster`](skills/seo-ai-search/seo-cluster) | 86.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-cluster) | Cluster keywords by SERP overlap and design hub-and-spoke content architecture with internal links. Use for planning; `/ |
| [`seo-drift`](skills/seo-ai-search/seo-drift) | 86.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-drift) | SEO drift monitoring: capture baselines of SEO-critical elements, detect changes, and track regressions over time. Git f |
| [`seo-sxo`](skills/seo-ai-search/seo-sxo) | 86.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-sxo) | Diagnose search-experience and intent mismatches using SERP page types, user stories, and persona scoring. Use when rank |
| [`seo-schema`](skills/seo-ai-search/seo-schema) | 86.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-schema) | Detect, validate, or generate Schema.org JSON-LD for a supplied page or entity. Use only when structured data or rich-re |
| [`seo-technical`](skills/seo-ai-search/seo-technical) | 85.4 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-technical) | Audit technical SEO across crawlability, indexability, security, URLs, mobile, Core Web Vitals, rendering, structured da |
| [`seo-firecrawl`](skills/seo-ai-search/seo-firecrawl) | 85.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/extensions/firecrawl/skills/seo-firecrawl) | Full-site crawling, scraping, and site mapping via Firecrawl MCP. Use when user says "crawl site", "map site", "full cra |
| [`seo-sitemap`](skills/seo-ai-search/seo-sitemap) | 85.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-sitemap) | Analyze existing XML sitemaps or generate new ones with industry templates. Validates format, URLs, and structure. Use w |
| [`seo-publish`](skills/seo-ai-search/seo-publish) | 84.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-publish) | Last step for a blog article that already exists as a Markdown or MDX file: run this plugin's pre-publish SEO and MDX ch |
| [`seo-google`](skills/seo-ai-search/seo-google) | 83.8 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-google) | Google SEO APIs: Search Console (Search Analytics, URL Inspection, Sitemaps), PageSpeed Insights v5, CrUX field data wit |
| [`seo-agentic`](skills/seo-ai-search/seo-agentic) | 83.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-agentic) | Audit and fix agent readiness: the Lighthouse Agentic Browsing fraction, accessibility tree for agents, robots.txt and C |
| [`seo-ecommerce`](skills/seo-ai-search/seo-ecommerce) | 82.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo-ecommerce) | Analyze ecommerce SEO across product pages, product schema, Shopping visibility, marketplace signals, and keyword gaps.  |
| [`seo`](skills/seo-ai-search/seo) | 81.2 | [AgriciDaniel/claude-seo](https://github.com/AgriciDaniel/claude-seo/tree/main/skills/seo) | Comprehensive SEO analysis for any website or business type. Full site audits, single-page analysis, technical SEO (craw |

</details>

<details><summary><b>Marketing & Growth</b> — 25 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`site-architecture`](skills/marketing-growth/site-architecture) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/site-architecture) | When the user wants to plan or restructure a website, or asks which pages they need or where something belongs: hierarch |
| [`marketing-council`](skills/marketing-growth/marketing-council) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-council) | When the user wants several expert takes on a marketing decision, or asks what a famous marketer would say about it: a s |
| [`copywriting`](skills/marketing-growth/copywriting) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copywriting) | When the user wants to write or rewrite page copy (homepage, landing, pricing, feature), or asks which headline, promise |
| [`ab-testing`](skills/marketing-growth/ab-testing) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ab-testing) | When the user wants to plan, run, or read A/B tests, or asks a judgement call on one: is the result real, can we stop, w |
| [`launch`](skills/marketing-growth/launch) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/launch) | When the user wants to plan a product or feature launch, or asks whether it's ready, when to announce, or how to get not |
| [`content-strategy`](skills/marketing-growth/content-strategy) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/content-strategy) | When the user wants to plan content, or asks which topic or piece to prioritize, what to write about, or why posts bring |
| [`social`](skills/marketing-growth/social) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/social) | When the user wants organic social content for LinkedIn, X, Instagram, TikTok, or Facebook, or asks what to post, which  |
| [`marketing-plan`](skills/marketing-growth/marketing-plan) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/marketing-plan) | When the user wants a full marketing or go-to-market plan for a client, an advised company, or their own product, or ask |
| [`reverse-engineer-marketing`](skills/marketing-growth/reverse-engineer-marketing) | 91.4 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/reverse-engineer-marketing) | When the user wants to know how another company grew and what to copy, or asks what a competitor did and when: a dated l |
| [`image`](skills/marketing-growth/image) | 90.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/image) | When the user wants to create, generate, edit, or optimize marketing images, or asks which approach to take (generate, d |
| [`influencer-marketing`](skills/marketing-growth/influencer-marketing) | 90.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/influencer-marketing) | When the user wants creator, influencer, or ambassador partnerships, or asks which creators fit, what to pay, which righ |
| [`lead-magnets`](skills/marketing-growth/lead-magnets) | 89.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/lead-magnets) | When the user wants to plan or improve a lead magnet, or asks what to give away for emails or how much to ask in return  |
| [`onboarding`](skills/marketing-growth/onboarding) | 89.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/onboarding) | When the user wants better onboarding and activation, or asks why new users don't stick or what the first session should |
| [`churn-prevention`](skills/marketing-growth/churn-prevention) | 89.4 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/churn-prevention) | When the user wants to reduce churn, or asks why customers cancel, whether to offer a discount or pause: cancellation fl |
| [`paywalls`](skills/marketing-growth/paywalls) | 88.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/paywalls) | When the user wants to create or improve in-app paywalls and upgrade moments, or asks when or how hard to ask free users |
| [`co-marketing`](skills/marketing-growth/co-marketing) | 88.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/co-marketing) | When the user wants co-marketing partners or joint campaigns, or asks whether a partner fits, a size mismatch matters, o |
| [`popups`](skills/marketing-growth/popups) | 88.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/popups) | When the user wants to create or improve popups, modals, slide-ins, sticky bars, and banners, or asks whether one will h |
| [`free-tools`](skills/marketing-growth/free-tools) | 88.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/free-tools) | When the user wants to plan or build a free tool as marketing, or asks whether a tool idea is worth building or which on |
| [`offers`](skills/marketing-growth/offers) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/offers) | When the user wants to design or improve the offer itself, or asks why it isn't selling or how to add urgency honestly:  |
| [`ad-creative`](skills/marketing-growth/ad-creative) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/ad-creative) | When the user wants to write or judge ad creative, or asks which ad, hook, or angle to run or kill: headlines, primary t |
| [`attribution`](skills/marketing-growth/attribution) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/attribution) | When the user wants to work out which marketing drives revenue, or asks whether a channel is really working, which numbe |
| [`sales-enablement`](skills/marketing-growth/sales-enablement) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/sales-enablement) | When the user wants sales collateral, or asks what to give a champion or rep, or how to answer an objection or make the  |
| [`aso`](skills/marketing-growth/aso) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/aso) | When the user wants to audit or optimize an App Store or Google Play listing, or asks which title, keywords, or screensh |
| [`revops`](skills/marketing-growth/revops) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/revops) | When the user wants to design revenue operations, or asks when a lead is ready for sales or why sales and marketing disa |
| [`pricing`](skills/marketing-growth/pricing) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/pricing) | When the user wants to set pricing and packaging, or asks what to charge, whether to raise prices, or how to move existi |

</details>

<details><summary><b>Writing & Content</b> — 9 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`copy-editing`](skills/writing/copy-editing) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/copy-editing) | When the user wants to edit, tighten, proofread, or refresh existing copy, or asks whether to keep, cut, or change a lin |
| [`writing-for-agents`](skills/writing/writing-for-agents) | 88.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/writing-for-agents) | Writing documents for agents. Use when creating or editing skills, or modifying AGENTS.md or CLAUDE.md. |
| [`humanizer`](skills/writing/humanizer) | 86.2 | [blader/humanizer](https://github.com/blader/humanizer/tree/main/.) | Rewrite AI-sounding text so it reads like the writer without changing what it says. Use when editing or reviewing prose  |
| [`article-writing`](skills/writing/article-writing) | 80.7 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/article-writing) | Write articles, guides, blog posts, tutorials, newsletter issues, and other long-form content in a distinctive voice der |
| [`avoid-ai-writing`](skills/writing/avoid-ai-writing) | 78.3 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/avoid-ai-writing/skills/avoid-ai-writing) | Audit and rewrite prose so it stops reading as machine-generated. Use this skill when asked to remove AI-isms, clean up  |
| [`content-humanizer`](skills/writing/content-humanizer) | 77.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/marketing-skill/skills/content-humanizer) | Make a draft sound less like AI: fix generic, robotic text with rhythm, specifics, personality and brand voice. Use when |
| [`nis2-readiness`](skills/writing/nis2-readiness) | 75.0 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/ra-qm-team/nis2-readiness/skills/nis2-readiness) | Use when a cyberattack, ransomware or outage hits a hospital, utility, transport, digital-infrastructure or other EU com |
| [`building-blog`](skills/writing/building-blog) | 73.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/web-development/building-blog) | Use when adding a blog to a Next.js + Sanity site, building a blog section from scratch, integrating Sanity CMS for edit |
| [`i18n-sync`](skills/writing/i18n-sync) | 72.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/i18n-sync) | Translate and synchronize application JSON locale files using source-key usage, project terminology, and focused validat |

</details>

<details><summary><b>Design & Frontend</b> — 35 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`design-system`](skills/design-frontend/design-system) | 96.8 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/design-system) | Token architecture, component specifications, and slide generation. Three-layer tokens (primitive→semantic→component), C |
| [`frontend-ui-engineering`](skills/design-frontend/frontend-ui-engineering) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/frontend-ui-engineering) | Builds production-quality, accessible, responsive user-facing UIs. Use when building or modifying interfaces and pages,  |
| [`algorithmic-art`](skills/design-frontend/algorithmic-art) | 93.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/algorithmic-art) | Creating algorithmic art using p5.js with seeded randomness and interactive parameter exploration. Use this when users r |
| [`web-artifacts-builder`](skills/design-frontend/web-artifacts-builder) | 93.0 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/web-artifacts-builder) | Suite of tools for creating elaborate, multi-component claude.ai HTML artifacts using modern frontend web technologies ( |
| [`ui-ux-pro-max`](skills/design-frontend/ui-ux-pro-max) | 92.8 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-ux-pro-max) | UI/UX design intelligence for web, mobile, and desktop. This skill should be used when designing, building, reviewing, o |
| [`design`](skills/design-frontend/design) | 92.8 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/design) | Comprehensive design skill: brand identity, design tokens, UI styling, logo generation (55 styles, Gemini, Atlas Cloud,  |
| [`ui-styling`](skills/design-frontend/ui-styling) | 92.8 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/ui-styling) | Create beautiful, accessible user interfaces with shadcn/ui components (built on Radix UI + Tailwind), Tailwind CSS util |
| [`accessibility-engineering`](skills/design-frontend/accessibility-engineering) | 90.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/accessibility-engineering) | Audits existing interfaces for WCAG 2.2 AA conformance and remediates the violations found. Use when auditing a page or  |
| [`theme-factory`](skills/design-frontend/theme-factory) | 88.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/theme-factory) | Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. Th |
| [`banner-design`](skills/design-frontend/banner-design) | 88.8 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/banner-design) | Design banners for social media, ads, website heroes, creative assets, and print. Multiple art direction options with op |
| [`brand`](skills/design-frontend/brand) | 88.4 | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill/tree/main/.claude/skills/brand) | Brand voice, visual identity, messaging frameworks, asset management, brand consistency. Activate for branded content, t |
| [`visual-design-foundations`](skills/design-frontend/visual-design-foundations) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/visual-design-foundations) | Apply typography, color theory, spacing systems, and iconography principles to create cohesive visual designs. Use when  |
| [`brand-landingpage`](skills/design-frontend/brand-landingpage) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/brand-landingpage/skills/brand-landingpage) | Brand-first landing page designer — runs a brand-identity interview (colors, typography, shape language), then generates |
| [`design-taste-frontend`](skills/design-frontend/design-taste-frontend) | 86.8 | [Leonxlnx/taste-skill](https://github.com/Leonxlnx/taste-skill/tree/main/skills/taste-skill) | Design, build or critique distinctive websites, landing pages, product pages, portfolios and working web dashboards. Use |
| [`canvas-design`](skills/design-frontend/canvas-design) | 86.6 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Create beautiful visual art in .png and .pdf documents using design philosophy. You should use this skill when the user  |
| [`diagram-design`](skills/design-frontend/diagram-design) | 86.5 | [cathrynlavery/diagram-design](https://github.com/cathrynlavery/diagram-design/tree/main/skills/diagram-design) | Create branded architecture, architecture delta, IT current-state, flowchart, sequence, state machine, ER/data model, st |
| [`unslop`](skills/design-frontend/unslop) | 86.4 | [heydamir/unslop](https://github.com/heydamir/unslop/tree/main/skills/unslop) | Turns vibecoded, AI-looking UI into a designed interface with its own character. Finds a direction from the product itse |
| [`impeccable`](skills/design-frontend/impeccable) | 86.3 | [pbakaus/impeccable](https://github.com/pbakaus/impeccable/tree/main/plugin/skills/impeccable) | Use to design, redesign, critique, audit, polish or animate a frontend: websites, landing pages, dashboards, app UI, com |
| [`design-html`](skills/design-frontend/design-html) | 86.0 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-html) | Design finalization: generates production-quality Pretext-native HTML/CSS. Use for: build the design, code the mockup, m |
| [`design-shotgun`](skills/design-frontend/design-shotgun) | 85.6 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-shotgun) | Design shotgun: generate AI design variants, open a comparison board, get feedback, iterate. Use for: explore design var |
| [`design-consultation`](skills/design-frontend/design-consultation) | 85.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-consultation) | Design consultation: researches your space, proposes a complete design system, and previews fonts and colors. Use for: d |
| [`animate`](skills/design-frontend/animate) | 84.9 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/animate) | Build an animation from scratch, making the decisions in the order that determines whether it feels right — should it an |
| [`animation-performance`](skills/design-frontend/animation-performance) | 84.9 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/animation-performance) | Keep web animations inside the frame budget — animate composite-only properties, keep motion off the main thread when th |
| [`mobile-native`](skills/design-frontend/mobile-native) | 84.9 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/mobile-native) | Make a web app feel native on a phone — the small CSS and meta-tag fixes that separate "a website in a browser" from som |
| [`apple-design`](skills/design-frontend/apple-design) | 84.9 | [emilkowalski/skills](https://github.com/emilkowalski/skills/tree/main/skills/apple-design) | Apple's approach to interface design and fluid, physical motion, translated for the web. Use when building or reviewing  |
| [`hallmark`](skills/design-frontend/hallmark) | 84.6 | [Nutlope/hallmark](https://github.com/Nutlope/hallmark/tree/main/skills/hallmark) | Design skill for websites and new pages that look designed, not generated. Use when the user asks to build or design som |
| [`brand-discovery`](skills/design-frontend/brand-discovery) | 84.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/brand-discovery) | Use when a brand needs to discover or articulate its identity through structured multi-session interviews. Covers purpos |
| [`design-motion`](skills/design-frontend/design-motion) | 84.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/design-motion) | Design motion: animate UI in code, or loop an approved design as MP4/GIF. Use for: animate this component, animate this  |
| [`mobile-ios-design`](skills/design-frontend/mobile-ios-design) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/mobile-ios-design) | Master iOS Human Interface Guidelines and SwiftUI patterns for building native iOS apps. Use when designing iOS interfac |
| [`web-component-design`](skills/design-frontend/web-component-design) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/web-component-design) | Master React, Vue, and Svelte component patterns including CSS-in-JS, composition strategies, and reusable component arc |
| [`interaction-design`](skills/design-frontend/interaction-design) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/ui-design/skills/interaction-design) | Design and implement microinteractions, motion design, transitions, and user feedback patterns. Use when adding polish t |
| [`playground`](skills/design-frontend/playground) | 83.9 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/playground/skills/playground) | Creates interactive HTML playgrounds — self-contained single-file explorers that let users configure something visually  |
| [`archify-tuning`](skills/design-frontend/archify-tuning) | 83.1 | [tt-a1i/archify](https://github.com/tt-a1i/archify/tree/main/.agents/skills/archify-tuning) | Improve Archify diagram accuracy, visual quality and complete authoring speed with fewer repairs. Use for generation exp |
| [`frontend-design`](skills/design-frontend/frontend-design) | 83.0 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Guidance for distinctive, intentional visual design when building new UI or reshaping an existing one. Helps with aesthe |
| [`mobile-design`](skills/design-frontend/mobile-design) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/mobile-design) | Mobile-first design thinking and decision-making for iOS and Android apps. Touch interaction, performance patterns, plat |

</details>

<details><summary><b>Documents & Office</b> — 12 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`pptx`](skills/docs-office/pptx) | 97.6 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pptx) | Use this skill any time a .pptx or .potx file is involved in any way — as input, output, or both. This includes: creatin |
| [`doc-coauthoring`](skills/docs-office/doc-coauthoring) | 92.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/doc-coauthoring) | Guide users through a structured workflow for co-authoring documentation. Use when user wants to write documentation, pr |
| [`docx`](skills/docs-office/docx) | 90.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/docx) | Use this skill whenever the user wants to create, read, edit, or manipulate Word documents (.docx files) or Word templat |
| [`pdf`](skills/docs-office/pdf) | 89.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/pdf) | Use this skill whenever the user wants to do anything with PDF files. This includes reading or extracting text/tables fr |
| [`xlsx`](skills/docs-office/xlsx) | 86.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/xlsx) | Use this skill any time a spreadsheet file is the primary input or output. This means any task where the user wants to:  |
| [`esign-field-placement`](skills/docs-office/esign-field-placement) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/esign-field-placement) | Deterministic method for placing signature, date, and text fields in a web e-signature composer through a browser automa |
| [`obsidian-markdown`](skills/docs-office/obsidian-markdown) | 85.4 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-markdown) | Create and edit Obsidian Flavored Markdown with wikilinks, embeds, callouts, properties, and other Obsidian-specific syn |
| [`obsidian-bases`](skills/docs-office/obsidian-bases) | 85.4 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/obsidian-bases) | Create and edit Obsidian Bases (.base files) with views, filters, formulas, and summaries. Use when working with .base f |
| [`markdown-mermaid-writing`](skills/docs-office/markdown-mermaid-writing) | 84.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/markdown-mermaid-writing) | Writes scientific Markdown documentation and Mermaid diagrams for workflows, relationships, timelines, and schemas. Prov |
| [`pdf-processing-pro`](skills/docs-office/pdf-processing-pro) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/document-processing/pdf-processing-pro) | Production-ready PDF processing with forms, tables, OCR, validation, and batch operations. Use when working with complex |
| [`make-pdf`](skills/docs-office/make-pdf) | 82.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/make-pdf) | Read first before any PDF (skip ReportLab, WeasyPrint or fpdf): one command turns markdown into a PDF. Use for: create p |
| [`markdown-html-orchestrator`](skills/docs-office/markdown-html-orchestrator) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/markdown-html/skills/markdown-html-orchestrator) | Use when the user wants a markdown file turned into a single-file interactive HTML page (document, code review or slide  |

</details>

<details><summary><b>Product & Business</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`product-marketing`](skills/product-strategy/product-marketing) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/product-marketing) | When the user wants to create or update the product marketing context doc (.agents/product-marketing.md), or asks what b |
| [`customer-research`](skills/product-strategy/customer-research) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/customer-research) | When the user wants to run or synthesize customer research, or asks what customer quotes, reviews, or feedback really me |
| [`to-questionnaire`](skills/product-strategy/to-questionnaire) | 89.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/to-questionnaire) | Turn a decision you can't fully answer into a questionnaire for someone else to fill in. |
| [`interview-me`](skills/product-strategy/interview-me) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/interview-me) | Extracts what the user actually wants instead of what they think they should want. Achieves this through one-question-at |
| [`team-composition-analysis`](skills/product-strategy/team-composition-analysis) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/team-composition-analysis) | Design optimal team structures, hiring plans, compensation strategies, and equity allocation for early-stage startups fr |
| [`competitive-landscape`](skills/product-strategy/competitive-landscape) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/competitive-landscape) | Analyze competition, identify differentiation opportunities, and develop winning market positioning strategies using Por |
| [`startup-metrics-framework`](skills/product-strategy/startup-metrics-framework) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/startup-metrics-framework) | Track, calculate, and optimize key performance metrics for SaaS, marketplace, consumer, and B2B startups from seed throu |
| [`startup-financial-modeling`](skills/product-strategy/startup-financial-modeling) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/startup-business-analyst/skills/startup-financial-modeling) | Build comprehensive 3-5 year financial models with revenue projections, cost structures, cash flow analysis, and scenari |
| [`competitor-profiling`](skills/product-strategy/competitor-profiling) | 87.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/competitor-profiling) | When the user wants to research competitors into dated profiles, or asks what a rival charges, claims, or is doing, or w |
| [`breakdown-diagnosis`](skills/product-strategy/breakdown-diagnosis) | 86.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-for-manufacturing/skills/breakdown-diagnosis) | When a machine goes down, reads the sensor window before the failure, the asset's maintenance history including the free |
| [`competitive-platform-analysis`](skills/product-strategy/competitive-platform-analysis) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/competitive-platform-analysis) | Use when scoping a competitive landscape — identifying, categorising, and score-filtering a competitor set before any be |
| [`benchmark-methodology`](skills/product-strategy/benchmark-methodology) | 84.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/benchmark-methodology) | Use after competitive-platform-analysis has produced a tiered competitor set. Scores each competitor across nine weighte |
| [`cto-advisor`](skills/product-strategy/cto-advisor) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/cto-advisor) | Technical leadership guidance for engineering teams, architecture decisions, and technology strategy. Includes tech debt |
| [`product-manager-toolkit`](skills/product-strategy/product-manager-toolkit) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/product-manager-toolkit) | Comprehensive toolkit for product managers including RICE prioritization, customer interview analysis, PRD templates, di |
| [`ceo-advisor`](skills/product-strategy/ceo-advisor) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/business-marketing/ceo-advisor) | Executive leadership guidance for strategic decision-making, organizational development, and stakeholder management. Inc |
| [`paypal-integration`](skills/product-strategy/paypal-integration) | 81.9 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/paypal-integration) | Integrate PayPal payment processing with support for express checkout, subscriptions, and refund management. Use when im |
| [`interview`](skills/product-strategy/interview) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/agent-launcher/skills/interview) | Use when someone has an agent idea to scope before launch ('help me scope an agent'). Interviews them about the one job  |
| [`chief-ai-officer-advisor`](skills/product-strategy/chief-ai-officer-advisor) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/chief-ai-officer-advisor/skills/chief-ai-officer-advisor) | Use for AI strategy decisions: API vs fine-tune vs build, EU AI Act or US state risk classification, when self-hosting p |
| [`vpe-advisor`](skills/product-strategy/vpe-advisor) | 81.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/c-level-advisor/vpe-advisor/skills/vpe-advisor) | Use when delivery is slowing, eng hiring is broken, team structure is unclear or you need to decide when to add an eng m |
| [`stripe-integration`](skills/product-strategy/stripe-integration) | 78.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/payment-processing/skills/stripe-integration) | Implement Stripe payment processing for robust, PCI-compliant payment flows including checkout, subscriptions, and webho |

</details>

<details><summary><b>Science & Research</b> — 20 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`polars-bio`](skills/science-research/polars-bio) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/polars-bio) | Performs genomic interval overlap, nearest, merge, coverage, complement and subtraction on Polars DataFrames, and reads  |
| [`benchling-integration`](skills/science-research/benchling-integration) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/benchling-integration) | Benchling Python SDK and REST API integration for registry entities, inventory, ELN entries, workflows, Benchling Apps,  |
| [`qiskit`](skills/science-research/qiskit) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/qiskit) | Builds, simulates, transpiles, and executes quantum circuits with Qiskit and IBM Quantum Runtime. Use for Qiskit 2.x cir |
| [`pycalphad`](skills/science-research/pycalphad) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pycalphad) | Computes finite-temperature CALPHAD equilibria, phase fractions, and phase compositions from thermodynamic TDB databases |
| [`shap`](skills/science-research/shap) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/shap) | Explain and audit machine-learning predictions with SHAP. Use for selecting SHAP explainers and maskers, computing and v |
| [`sympy`](skills/science-research/sympy) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/sympy) | Performs exact symbolic mathematics with SymPy for algebra, calculus, equation solving, symbolic linear algebra, physics |
| [`pybamm`](skills/science-research/pybamm) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pybamm) | Simulates lithium-ion battery charge, discharge and rest experiments with PyBaMM, records parameter-set provenance, chec |
| [`analytical-method-validation`](skills/science-research/analytical-method-validation) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/analytical-method-validation) | Plans, executes, and documents validation, verification, and transfer of analytical procedures under the governing frame |
| [`openpiv`](skills/science-research/openpiv) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/openpiv) | Performs Particle Image Velocimetry (PIV) analysis with OpenPIV. Use when extracting velocity fields from PIV image pair |
| [`pytdc`](skills/science-research/pytdc) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pytdc) | Provides Therapeutics Data Commons workflows through PyTDC for registry discovery, dataset access, task-aware splits, ev |
| [`flowkit`](skills/science-research/flowkit) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/flowkit) | Analyzes flow cytometry data with FlowKit, including spillover compensation, logicle and biexponential transforms, hiera |
| [`ncats-arax`](skills/science-research/ncats-arax) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/ncats-arax) | Queries the NCATS Translator ARAX production API for bounded, typed, provenance-rich one-hop and endpoint-pinned two-hop |
| [`treatment-plans`](skills/science-research/treatment-plans) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/treatment-plans) | Formats and structurally validates local treatment-plan documentation after clinical decisions have already been supplie |
| [`neurokit2`](skills/science-research/neurokit2) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/neurokit2) | Builds and audits reproducible NeuroKit2 research workflows for physiological time-series preprocessing, event/interval  |
| [`paper-lookup`](skills/science-research/paper-lookup) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/paper-lookup) | Searches 18 scholarly APIs for papers, preprints, citations, open-access full text, repository records, and journal OA s |
| [`literature-review`](skills/science-research/literature-review) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/literature-review) | Conducts systematic, scoping, and narrative literature reviews using PubMed, arXiv, bioRxiv, Semantic Scholar, and other |
| [`pyhealth`](skills/science-research/pyhealth) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pyhealth) | Builds and validates PyHealth clinical machine-learning pipelines for EHR, signals, imaging, and medical codes. Use for  |
| [`qutip`](skills/science-research/qutip) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/qutip) | Simulate and audit closed and open quantum-system models with QuTiP 5, including deterministic, trajectory, steady-state |
| [`scholar-evaluation`](skills/science-research/scholar-evaluation) | 88.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/scholar-evaluation) | Provides qualitative-first, evidence-traceable developmental review of scholarly works and audit low-stakes research-ass |
| [`last30days`](skills/science-research/last30days) | 80.6 | [mvanhorn/last30days-skill](https://github.com/mvanhorn/last30days-skill/tree/main/skills/last30days) | Research the last 30 days; doctor diagnoses broken sources. |

</details>

<details><summary><b>Data, AI & ML</b> — 25 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`sql-optimization-patterns`](skills/data-ai/sql-optimization-patterns) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/sql-optimization-patterns) | Master SQL query optimization, indexing strategies, and EXPLAIN analysis to dramatically improve database performance an |
| [`prompt-engineering-patterns`](skills/data-ai/prompt-engineering-patterns) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-application-dev/skills/prompt-engineering-patterns) | This skill should be used when the user asks to "optimize a prompt", "improve prompt performance", "design a prompt temp |
| [`eval-harness-first`](skills/data-ai/eval-harness-first) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/eval-harness-first) | Build the evaluation harness that gates every fine-tuning run — golden sets, per-failure-mode graders, judge calibration |
| [`dataset-curation`](skills/data-ai/dataset-curation) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/dataset-curation) | Prepare, format, and validate datasets for supervised fine-tuning and preference training. Use when converting raw data  |
| [`eval-harness`](skills/data-ai/eval-harness) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/eval-harness) | Define and run capability and regression evaluations for Codex tasks. Use when specifying success criteria, measuring re |
| [`mle-workflow`](skills/data-ai/mle-workflow) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/mle-workflow) | Production machine-learning engineering workflow for data contracts, reproducible training, model evaluation, deployment |
| [`checkpoint-promotion`](skills/data-ai/checkpoint-promotion) | 85.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/checkpoint-promotion) | Gate fine-tuned checkpoints with drift budgets, paired comparison, and forgetting checks before promotion. Use after a t |
| [`preference-optimization`](skills/data-ai/preference-optimization) | 84.5 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/preference-optimization) | Align a fine-tuned model with preference data using DPO, ORPO, KTO, or SimPO. Use when preference pairs or thumbs-up/dow |
| [`langchain-architecture`](skills/data-ai/langchain-architecture) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-application-dev/skills/langchain-architecture) | Design LLM applications using LangChain 1.x and LangGraph for agents, memory, and tool integration. Use when building La |
| [`data-quality-frameworks`](skills/data-ai/data-quality-frameworks) | 83.8 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/data-engineering/skills/data-quality-frameworks) | Implement data quality validation with Great Expectations, dbt tests, and data contracts. Use when building data quality |
| [`hads`](skills/data-ai/hads) | 83.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/documentation-standards/skills/hads) | Use when writing technical documentation that needs to be readable by both humans and AI models, converting existing doc |
| [`evaluation-methodology`](skills/data-ai/evaluation-methodology) | 83.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/plugin-eval/skills/evaluation-methodology) | PluginEval quality methodology, covering dimensions, rubrics, and scoring formulas. Use this skill when understanding ho |
| [`cocoindex`](skills/data-ai/cocoindex) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/development/cocoindex) | Comprehensive toolkit for developing with the CocoIndex library. Use when users need to create data transformation pipel |
| [`scikit-survival`](skills/data-ai/scikit-survival) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/scikit-survival) | Comprehensive toolkit for survival analysis and time-to-event modeling in Python using scikit-survival. Use this skill w |
| [`shap`](skills/data-ai/shap) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/shap) | Model interpretability and explainability using SHAP (SHapley Additive exPlanations). Use this skill when explaining mac |
| [`get-available-resources`](skills/data-ai/get-available-resources) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/get-available-resources) | This skill should be used at the start of any computationally intensive scientific task to detect and report available s |
| [`geniml`](skills/data-ai/geniml) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/geniml) | This skill should be used when working with genomic interval data (BED files) for machine learning tasks. Use for traini |
| [`geopandas`](skills/data-ai/geopandas) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/geopandas) | Python library for working with geospatial vector data including shapefiles, GeoJSON, and GeoPackage files. Use when wor |
| [`pydicom`](skills/data-ai/pydicom) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/pydicom) | Python library for working with DICOM (Digital Imaging and Communications in Medicine) files. Use this skill when readin |
| [`stable-baselines3`](skills/data-ai/stable-baselines3) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/stable-baselines3) | Use this skill for reinforcement learning tasks including training RL agents (PPO, SAC, DQN, TD3, DDPG, A2C, etc.), crea |
| [`pufferlib`](skills/data-ai/pufferlib) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/scientific/pufferlib) | This skill should be used when working with reinforcement learning tasks including high-performance RL training, custom  |
| [`documentation-lookup`](skills/data-ai/documentation-lookup) | 82.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/documentation-lookup) | Use up-to-date library and framework docs via Context7 MCP instead of training data. Activates for setup questions, API  |
| [`counterparty-channel-discipline`](skills/data-ai/counterparty-channel-discipline) | 82.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/counterparty-channel-discipline) | Per-channel strict prompts, mention gating, silent observation, and a communication autonomy policy for agents that sit  |
| [`ml-pipeline-workflow`](skills/data-ai/ml-pipeline-workflow) | 82.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/machine-learning-ops/skills/ml-pipeline-workflow) | Build end-to-end MLOps pipelines from data preparation through model training, validation, and production deployment. Us |
| [`lora-qlora-recipes`](skills/data-ai/lora-qlora-recipes) | 82.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/llm-finetuning/skills/lora-qlora-recipes) | Configure LoRA and QLoRA supervised fine-tuning with current best-practice hyperparameters. Use when writing or reviewin |

</details>

<details><summary><b>DevOps & Cloud</b> — 15 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`observability-and-instrumentation`](skills/devops-cloud/observability-and-instrumentation) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/observability-and-instrumentation) | Instruments code so production behavior is visible and diagnosable. Use when adding logging, metrics, tracing, or alerti |
| [`ci-cd-and-automation`](skills/devops-cloud/ci-cd-and-automation) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/ci-cd-and-automation) | Automates CI/CD pipeline setup. Use when setting up or modifying build and deployment pipelines. Use when you need to au |
| [`incident-runbook-templates`](skills/devops-cloud/incident-runbook-templates) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/incident-response/skills/incident-runbook-templates) | Create structured incident response runbooks with step-by-step procedures, escalation paths, and recovery actions. Use t |
| [`python-observability`](skills/devops-cloud/python-observability) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/python-development/skills/python-observability) | Python observability patterns including structured logging, metrics, and distributed tracing. Use when adding logging, i |
| [`cost-optimization`](skills/devops-cloud/cost-optimization) | 88.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/cost-optimization) | Optimize cloud costs across AWS, Azure, GCP, and OCI through resource rightsizing, tagging strategies, reserved instance |
| [`kubernetes-patterns`](skills/devops-cloud/kubernetes-patterns) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/pi/core/skills/kubernetes-patterns) | Kubernetes workload patterns, resource management, RBAC, probes, autoscaling, ConfigMap/Secret handling, and kubectl deb |
| [`canary`](skills/devops-cloud/canary) | 86.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/canary) | Post-deploy canary monitoring. Use for: monitor after deploy, canary check. (gstack) |
| [`land-and-deploy`](skills/devops-cloud/land-and-deploy) | 86.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/land-and-deploy) | Land and deploy workflow. Use for: merge and deploy, land the pr, ship to production. (gstack) |
| [`setup-deploy`](skills/devops-cloud/setup-deploy) | 86.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/setup-deploy) | Configure deployment settings for /land-and-deploy. Use for: configure deploy, setup deployment. (gstack) |
| [`postmortem-writing`](skills/devops-cloud/postmortem-writing) | 85.7 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/incident-response/skills/postmortem-writing) | Write effective blameless postmortems with root cause analysis, timelines, and action items. Use when conducting inciden |
| [`hybrid-cloud-networking`](skills/devops-cloud/hybrid-cloud-networking) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/hybrid-cloud-networking) | Configure secure, high-performance connectivity between on-premises infrastructure and cloud platforms using VPN and ded |
| [`terraform-module-library`](skills/devops-cloud/terraform-module-library) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/terraform-module-library) | Build reusable Terraform modules for AWS, Azure, GCP, and OCI infrastructure following infrastructure-as-code best pract |
| [`deployment-pipeline-design`](skills/devops-cloud/deployment-pipeline-design) | 84.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cicd-automation/skills/deployment-pipeline-design) | Design multi-stage CI/CD pipelines with approval gates, security checks, and deployment orchestration. Use this skill wh |
| [`multi-cloud-architecture`](skills/devops-cloud/multi-cloud-architecture) | 83.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cloud-infrastructure/skills/multi-cloud-architecture) | Design multi-cloud architectures using a decision framework to select and integrate services across AWS, Azure, GCP, and |
| [`secrets-management`](skills/devops-cloud/secrets-management) | 83.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/cicd-automation/skills/secrets-management) | Implement secure secrets management for CI/CD pipelines using Vault, AWS Secrets Manager, or native platform solutions.  |

</details>

<details><summary><b>Agents, MCP & Skill Building</b> — 15 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`skill-creator`](skills/agents-skills/skill-creator) | 100 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/skill-creator) | Create new skills, modify and improve existing skills, and measure skill performance. Use when users want to create a sk |
| [`writing-skills`](skills/agents-skills/writing-skills) | 99.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/writing-skills) | Use when creating new skills, editing existing skills, or verifying skills work before deployment |
| [`mcp-builder`](skills/agents-skills/mcp-builder) | 96.2 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/mcp-builder) | Guide for creating high-quality MCP (Model Context Protocol) servers that enable LLMs to interact with external services |
| [`subagent-driven-development`](skills/agents-skills/subagent-driven-development) | 95.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/subagent-driven-development) | Use when executing implementation plans with independent tasks in the current session |
| [`claude-api`](skills/agents-skills/claude-api) | 90.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/claude-api) | Reference for the Claude API / Anthropic SDK — model ids, pricing, params, streaming, tool use, MCP, agents, caching, to |
| [`command-development`](skills/agents-skills/command-development) | 89.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/command-development) | This skill should be used when the user asks to "create a slash command", "add a command", "write a custom command", "de |
| [`skill-development`](skills/agents-skills/skill-development) | 89.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/skill-development) | This skill should be used when the user wants to "create a skill", "add a skill to plugin", "write a new skill", "improv |
| [`plugin-settings`](skills/agents-skills/plugin-settings) | 89.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/plugin-settings) | This skill should be used when the user asks about "plugin settings", "store plugin configuration", "user-configurable p |
| [`plugin-structure`](skills/agents-skills/plugin-structure) | 89.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/plugin-structure) | This skill should be used when the user asks to "create a plugin", "scaffold a plugin", "understand plugin structure", " |
| [`mcp-integration`](skills/agents-skills/mcp-integration) | 89.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/plugin-dev/skills/mcp-integration) | This skill should be used when the user asks to "add MCP server", "integrate MCP", "configure MCP in plugin", "use .mcp. |
| [`claude-md-improver`](skills/agents-skills/claude-md-improver) | 88.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/claude-md-management/skills/claude-md-improver) | Audit and improve CLAUDE.md files in repositories. Use when user asks to check, audit, update, improve, or fix CLAUDE.md |
| [`build-mcp-server`](skills/agents-skills/build-mcp-server) | 87.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcp-server) | This skill should be used when the user asks to "build an MCP server", "create an MCP", "make an MCP integration", "wrap |
| [`build-mcp-app`](skills/agents-skills/build-mcp-app) | 86.3 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcp-app) | This skill should be used when the user wants to build an "MCP app", add "interactive UI" or "widgets" to an MCP server, |
| [`agent-self-evaluation`](skills/agents-skills/agent-self-evaluation) | 86.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/pi/core/skills/agent-self-evaluation) | Use after completing any non-trivial task. The agent self-rates its output on 5 axes — accuracy, completeness, clarity,  |
| [`build-mcpb`](skills/agents-skills/build-mcpb) | 85.5 | [anthropics/claude-plugins-official](https://github.com/anthropics/claude-plugins-official/tree/main/plugins/mcp-server-dev/skills/build-mcpb) | This skill should be used when the user wants to "package an MCP server", "bundle an MCP", "make an MCPB", "ship a local |

</details>

<details><summary><b>Engineering Workflow</b> — 40 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`systematic-debugging`](skills/engineering/systematic-debugging) | 99.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/systematic-debugging) | Use when encountering any bug, test failure, or unexpected behavior, before proposing fixes |
| [`test-driven-development`](skills/engineering/test-driven-development) | 97.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/test-driven-development) | Use when implementing any feature or bugfix, before writing implementation code |
| [`brainstorming`](skills/engineering/brainstorming) | 96.3 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/brainstorming) | You MUST use this before any creative work - creating features, building components, adding functionality, modifying beh |
| [`codebase-design`](skills/engineering/codebase-design) | 95.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/codebase-design) | Shared vocabulary for designing deep modules. Use when the user wants to design or improve a module's interface, find de |
| [`diagnosing-bugs`](skills/engineering/diagnosing-bugs) | 95.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/diagnosing-bugs) | Diagnosis loop for hard bugs and performance regressions. Use when the user says "diagnose"/"debug this", or reports som |
| [`receiving-code-review`](skills/engineering/receiving-code-review) | 94.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/receiving-code-review) | Use when receiving code review feedback, before implementing suggestions, especially if feedback seems unclear or techni |
| [`debugging-and-error-recovery`](skills/engineering/debugging-and-error-recovery) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/debugging-and-error-recovery) | Guides systematic root-cause debugging. Use when tests fail, builds break, something that worked yesterday broke, behavi |
| [`incremental-implementation`](skills/engineering/incremental-implementation) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/incremental-implementation) | Delivers changes incrementally in thin, verifiable slices. Use when implementing any feature or change that touches more |
| [`shipping-and-launch`](skills/engineering/shipping-and-launch) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/shipping-and-launch) | Prepares production launches. Use when preparing to deploy to production, or when asking what needs to be in place befor |
| [`code-review-and-quality`](skills/engineering/code-review-and-quality) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/code-review-and-quality) | Conducts multi-axis code review. Use before merging any change. Use when reviewing code written by yourself, another age |
| [`doubt-driven-development`](skills/engineering/doubt-driven-development) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/doubt-driven-development) | Subjects every non-trivial decision to a fresh-context adversarial review before it stands. Use when you want every assu |
| [`performance-optimization`](skills/engineering/performance-optimization) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/performance-optimization) | Optimizes application performance across frontend, backend, queries, and databases. Use when performance requirements ex |
| [`git-workflow-and-versioning`](skills/engineering/git-workflow-and-versioning) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/git-workflow-and-versioning) | Structures git workflow practices. Use when making any code change. Use when committing, branching, resolving conflicts, |
| [`verification-before-completion`](skills/engineering/verification-before-completion) | 94.1 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/verification-before-completion) | Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verifi |
| [`webapp-testing`](skills/engineering/webapp-testing) | 93.8 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/webapp-testing) | Toolkit for interacting with and testing local web applications using Playwright. Supports verifying frontend functional |
| [`idea-refine`](skills/engineering/idea-refine) | 93.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/idea-refine) | Refines raw ideas into sharp, actionable concepts through structured divergent and convergent thinking. Use when an idea |
| [`constraint-driven-development`](skills/engineering/constraint-driven-development) | 93.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/constraint-driven-development) | Establishes a project's quality bar as a written contract and stops agents quietly lowering it. Interviews the user on w |
| [`wizard`](skills/engineering/wizard) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/wizard) | Generate an interactive bash wizard that walks a human through steps only they can perform. Use when provisioning infras |
| [`triage`](skills/engineering/triage) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/triage) | Move issues and external PRs through a state machine of triage roles, categorise, verify, grill if needed, and write age |
| [`prototype`](skills/engineering/prototype) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/prototype) | Build a throwaway prototype to answer a design question. Use when the user wants to sanity-check whether a state model o |
| [`pr`](skills/engineering/pr) | 93.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/pr) | Use when writing a PR body. |
| [`using-git-worktrees`](skills/engineering/using-git-worktrees) | 92.5 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/using-git-worktrees) | Use when starting feature work that needs isolation from current workspace or before executing implementation plans - en |
| [`wayfinder`](skills/engineering/wayfinder) | 92.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/wayfinder) | Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue track |
| [`tdd`](skills/engineering/tdd) | 92.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/tdd) | Test-driven development. Use when the user wants to build features or fix bugs test-first, mentions "red-green-refactor" |
| [`writing-plans`](skills/engineering/writing-plans) | 91.1 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/writing-plans) | Use when you have a spec or requirements for a multi-step task, before touching code |
| [`executing-plans`](skills/engineering/executing-plans) | 90.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/executing-plans) | Use when executing an implementation plan in the current session as the implementer yourself — your human partner chose  |
| [`finishing-a-development-branch`](skills/engineering/finishing-a-development-branch) | 90.1 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/finishing-a-development-branch) | Use when implementation is complete, all tests pass, and you need to decide how to integrate the work |
| [`domain-modeling`](skills/engineering/domain-modeling) | 89.6 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/domain-modeling) | Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md,  |
| [`api-and-interface-design`](skills/engineering/api-and-interface-design) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/api-and-interface-design) | Guides stable API and interface design. Use when designing APIs, module boundaries, or any public interface. Use when cr |
| [`spec-driven-development`](skills/engineering/spec-driven-development) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/spec-driven-development) | Creates specs before coding. Use when starting a new project, feature, or significant change and no specification exists |
| [`deprecation-and-migration`](skills/engineering/deprecation-and-migration) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/deprecation-and-migration) | Manages deprecation and migration. Use when removing old systems, APIs, or features. Use when migrating users from one i |
| [`code-simplification`](skills/engineering/code-simplification) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/code-simplification) | Simplifies code for clarity. Use when refactoring code for clarity without changing behavior. Use when code works but is |
| [`source-driven-development`](skills/engineering/source-driven-development) | 89.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/source-driven-development) | Grounds every implementation decision in official documentation. Use when you want to verify an approach against the off |
| [`find-docs`](skills/engineering/find-docs) | 87.9 | [upstash/context7](https://github.com/upstash/context7/tree/master/skills/find-docs) | Retrieves up-to-date documentation, API references, and code examples for any developer technology. Use this skill whene |
| [`to-spec`](skills/engineering/to-spec) | 87.2 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/engineering/to-spec) | Turn the current conversation into a spec and publish it to the project issue tracker: no interview, just synthesis of w |
| [`ponytail`](skills/engineering/ponytail) | 86.9 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/main/skills/ponytail) | Lazy senior dev mode: the smallest change that fully solves the task, and a reply a busy human understands in one read.  |
| [`planning-with-files`](skills/engineering/planning-with-files) | 85.7 | [OthmanAdi/planning-with-files](https://github.com/OthmanAdi/planning-with-files/tree/master/.mastracode/skills/planning-with-files) | Persistent file-based planning for multi-step AI-agent work. Keeps task_plan.md, findings.md, and progress.md on disk; l |
| [`ponytail-review`](skills/engineering/ponytail-review) | 82.9 | [DietrichGebert/ponytail](https://github.com/DietrichGebert/ponytail/tree/main/skills/ponytail-review) | Quality review of a change: is the logic right, is it safe, does it hold under real load, is risky code tested, is it fa |
| [`handoff`](skills/engineering/handoff) | 75.8 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/handoff) | Compact the current conversation into a handoff document for another agent to pick up. |
| [`grill-me`](skills/engineering/grill-me) | 75.0 | [mattpocock/skills](https://github.com/mattpocock/skills/tree/main/skills/productivity/grill-me) | A relentless interview to sharpen a plan or design. |

</details>

<details><summary><b>Media, Video & Audio</b> — 10 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`slack-gif-creator`](skills/media/slack-gif-creator) | 97.0 | [anthropics/skills](https://github.com/anthropics/skills/tree/main/skills/slack-gif-creator) | Knowledge and utilities for creating animated GIFs optimized for Slack. Provides constraints, validation tools, and anim |
| [`video`](skills/media/video) | 91.8 | [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills/tree/main/skills/video) | When the user wants to create video with AI tools or code, or asks which approach to use (screen recording, AI avatar, g |
| [`sora`](skills/media/sora) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/video/sora) | Use when the user asks to generate, remix, poll, list, download, or delete Sora videos via OpenAI\u2019s video API using |
| [`imagegen`](skills/media/imagegen) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/imagegen) | Use when the user asks to generate or edit images via the OpenAI Image API (for example: generate image, edit/inpaint/ma |
| [`luma-imagegen`](skills/media/luma-imagegen) | 82.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/creative-design/luma-imagegen) | Use when the user asks to generate images via the Luma AI API (Dream Machine / Photon); collects a prompt and options in |
| [`video-editing`](skills/media/video-editing) | 82.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/video-editing) | AI-assisted video editing workflows for cutting, structuring, and augmenting real footage. Covers the full pipeline from |
| [`tasteforge-video`](skills/media/tasteforge-video) | 81.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/skills/tasteforge-video) | Use for file-driven multimodal image, video, and 3D-asset discovery; taste interviews; distill or apply workflows; style |
| [`audio-design`](skills/media/audio-design) | 80.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/audio-design) | Engine-neutral game audio technique: bus layout, volume sliders in decibels, loudness, ducking music under dialogue, ada |
| [`transcribe`](skills/media/transcribe) | 80.6 | [davila7/claude-code-templates](https://github.com/davila7/claude-code-templates/tree/main/cli-tool/components/skills/media/transcribe) | Transcribe audio files to text with optional diarization and known-speaker hints. Use when a user asks to transcribe spe |
| [`fal-ai-media`](skills/media/fal-ai-media) | 78.3 | [affaan-m/ECC](https://github.com/affaan-m/ECC/tree/main/.agents/skills/fal-ai-media) | Unified media generation via fal.ai MCP — image, video, and audio. Covers text-to-image (Nano Banana), text/image-to-vid |

</details>

<details><summary><b>Game Development</b> — 10 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`ai-behavior-trees-utility-ai`](skills/gamedev/ai-behavior-trees-utility-ai) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/ai-behavior-trees-utility-ai) | Engine-neutral behavior tree and utility AI code for NPCs in any language: Blackboard, reactive composites, decorators a |
| [`camera-systems`](skills/gamedev/camera-systems) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/camera-systems) | Builds game camera rigs with engine-neutral math, Godot and Cinemachine 3 examples. Use for 2D follow, deadzones, look-a |
| [`performance-optimization`](skills/gamedev/performance-optimization) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/performance-optimization) | Finds and fixes game frame-rate problems by measurement in Godot, Unity, Unreal or Roblox: CPU- vs GPU-bound, then the b |
| [`roblox-luau`](skills/gamedev/roblox-luau) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/other-engines/roblox-luau) | Writes and debugs Roblox Luau scripts, services and modules. Use for LocalScript execution, task scheduling, nil after j |
| [`roblox-datastores`](skills/gamedev/roblox-datastores) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/other-engines/roblox-datastores) | Roblox DataStoreService persistence: load on join, save on leave and BindToClose, UpdateAsync vs SetAsync, session locki |
| [`love2d-core`](skills/gamedev/love2d-core) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/other-engines/love2d-core) | Builds and debugs LÖVE (Love2D) 11.x games in Lua: main.lua callbacks, conf.lua, fixed steps, crisp pixel-art scaling, l |
| [`defold-core`](skills/gamedev/defold-core) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/other-engines/defold-core) | Builds and debugs Defold 1.14 games in Lua: collections, game objects, input focus, msg.post messaging, factories, colle |
| [`godot-signals-groups`](skills/gamedev/godot-signals-groups) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-signals-groups) | Godot 4 signals and node groups: typed signals, connect() with Callables, one-shot and deferred connections, event-bus a |
| [`godot-multiplayer`](skills/gamedev/godot-multiplayer) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-multiplayer) | Godot 4 high-level multiplayer: ENet host and join, @rpc with rpc_id(), MultiplayerSpawner and MultiplayerSynchronizer,  |
| [`godot-nodes-scenes`](skills/gamedev/godot-nodes-scenes) | 82.6 | [gamedev-skills/awesome-gamedev-agent-skills](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/godot/godot-nodes-scenes) | Godot 4 scene-tree structure: reusable .tscn scenes, instantiate(), autoloads and a checker for broken res:// paths and  |

</details>

<details><summary><b>Robotics & Hardware</b> — 6 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`pylabrobot`](skills/robotics/pylabrobot) | 84.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/pylabrobot) | Develops and reviews PyLabRobot lab-automation resources, liquid-handling plans, offline simulations, and supported-devi |
| [`lab-hardware-cad`](skills/robotics/lab-hardware-cad) | 80.2 | [K-Dense-AI/scientific-agent-skills](https://github.com/K-Dense-AI/scientific-agent-skills/tree/main/skills/lab-hardware-cad) | Designs custom laboratory hardware as parametric build123d models and exports fabrication artifacts as STEP, STL, and DX |
| [`embedded-systems`](skills/robotics/embedded-systems) | 79.8 | [Jeffallan/claude-skills](https://github.com/Jeffallan/claude-skills/tree/main/plugin/skills/embedded-systems) | Use when developing firmware for microcontrollers, implementing RTOS applications, or optimizing power consumption. Invo |
| [`embedded-iot-mentor`](skills/robotics/embedded-iot-mentor) | 78.4 | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills/tree/main/engineering-team/skills/embedded-iot-mentor) | Use for any embedded or IoT hardware project (ESP32, STM32, Arduino, Pico, firmware, PCB, MQTT, Home Assistant, sensor d |
| [`robot-reinforcement-learning`](skills/robotics/robot-reinforcement-learning) | 72.0 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/robot-reinforcement-learning) | Reinforcement learning for robots: when RL beats imitation or classical control, MDP design (observations, action spaces |
| [`mujoco`](skills/robotics/mujoco) | 72.0 | [arpitg1304/robotics-agent-skills](https://github.com/arpitg1304/robotics-agent-skills/tree/main/skills/mujoco) | MuJoCo physics simulation for robotics: writing and debugging MJCF models, importing URDF, simulating, controlling and r |

</details>

<details><summary><b>Productivity & Knowledge</b> — 12 skills</summary>

| Skill | Score | From | What it does |
|---|--:|---|---|
| [`dispatching-parallel-agents`](skills/productivity/dispatching-parallel-agents) | 94.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/dispatching-parallel-agents) | Use when facing 2+ independent tasks that can be worked on without shared state or sequential dependencies |
| [`planning-and-task-breakdown`](skills/productivity/planning-and-task-breakdown) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/planning-and-task-breakdown) | Breaks work into ordered tasks. Use when you have a spec or clear requirements and need to break work into implementable |
| [`context-engineering`](skills/productivity/context-engineering) | 94.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/context-engineering) | Optimizes agent context setup. Use when starting a new session, when agent output quality degrades, when switching betwe |
| [`using-agent-skills`](skills/productivity/using-agent-skills) | 93.6 | [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills/tree/main/skills/using-agent-skills) | Discovers and invokes agent skills. Use when starting a session, or when you need to decide which skill or workflow appl |
| [`using-superpowers`](skills/productivity/using-superpowers) | 90.9 | [obra/superpowers](https://github.com/obra/superpowers/tree/main/skills/using-superpowers) | Use when starting any conversation - establishes how to find and use skills, requiring skill invocation before ANY respo |
| [`json-canvas`](skills/productivity/json-canvas) | 89.4 | [obsidianmd/obsidian-skills](https://github.com/obsidianmd/obsidian-skills/tree/main/plugins/obsidian/skills/json-canvas) | Create and edit JSON Canvas files (.canvas) with nodes, edges, groups, and connections. Use when working with .canvas fi |
| [`i-have-adhd`](skills/productivity/i-have-adhd) | 87.9 | [ayghri/i-have-adhd](https://github.com/ayghri/i-have-adhd/tree/main/skills/i-have-adhd) | Shape output for a reader with ADHD: lead with the next action, number multi-step work, restate state across turns, supp |
| [`task-coordination-strategies`](skills/productivity/task-coordination-strategies) | 87.1 | [wshobson/agents](https://github.com/wshobson/agents/tree/main/plugins/agent-teams/skills/task-coordination-strategies) | Decompose complex tasks, design dependency graphs, and coordinate multi-agent work with proper task descriptions and wor |
| [`caveman-compress`](skills/productivity/caveman-compress) | 87.1 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/plugins/caveman/skills/caveman-compress) | Compress a memory file such as CLAUDE.md or a todo list into caveman format to save input tokens, keeping a readable bac |
| [`document-generate`](skills/productivity/document-generate) | 86.2 | [garrytan/gstack](https://github.com/garrytan/gstack/tree/main/document-generate) | Generate missing documentation from scratch for a feature, module, or entire project. Use for: write docs for this, gene |
| [`caveman`](skills/productivity/caveman) | 85.7 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/plugins/caveman/skills/caveman) | Terse caveman voice: answer first, fluff gone, every technical fact kept. Use for /caveman, "caveman mode", "talk like c |
| [`caveman-setup`](skills/productivity/caveman-setup) | 84.9 | [JuliusBrussee/caveman](https://github.com/JuliusBrussee/caveman/tree/main/skills/caveman-setup) | Wire a repository through the Caveman Cloud gateway so every LLM request is measured, with no behavior change. Use for " |

</details>
