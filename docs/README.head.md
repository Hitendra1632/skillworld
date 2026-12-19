# 🌍 skillworld

**Ready-made recipes for the whole job, built from the world's best skills. Updated every day.**

### 👉 [**Pick a job and get it done: the recipes**](https://hitendra1632.github.io/skillworld/#recipes)

[![The skillworld website](docs/site-preview.png)](https://hitendra1632.github.io/skillworld/)

**Don't collect skills. Get the job done.** A recipe is one free pack that runs a whole job in Claude, from rough idea to finished files, using the right skills in the right order. Every recipe has a worked example you can read first.

## Recipes

| Recipe | For | What you get | Claude Code |
|---|---|---|---|
| [Brand kit](https://hitendra1632.github.io/skillworld/recipes/brand-kit/) | founder | A voice guide, visual rules, a colour and font theme, a banner and a poster. | `brand-kit` |
| [Content week](https://hitendra1632.github.io/skillworld/recipes/content-week/) | marketer | A week of content from one topic: plan, article, social posts, newsletter and image ideas. | `content-week` |
| [Data to board deck](https://hitendra1632.github.io/skillworld/recipes/data-to-board-deck/) | analyst | Clean a spreadsheet, find what it says and turn it into a themed slide deck. | `data-to-board-deck` |
| [Inherit a codebase](https://hitendra1632.github.io/skillworld/recipes/inherit-a-codebase/) | developer | Map an unfamiliar codebase, list its risks and write an onboarding guide. | `inherit-a-codebase` |
| [Investor update](https://hitendra1632.github.io/skillworld/recipes/investor-update/) | founder | Turn your monthly numbers into a clear update with a metrics sheet and a PDF. | `investor-update` |
| [Launch a product](https://hitendra1632.github.io/skillworld/recipes/launch-a-product/) | founder | From a rough idea to positioning, landing-page copy, launch posts and a pitch deck. | `launch-a-product` |
| [Make writing sound human](https://hitendra1632.github.io/skillworld/recipes/make-writing-human/) | writer | Scan a draft for machine-sounding patterns, rewrite it, and give it a final edit. | `make-writing-human` |
| [Research paper](https://hitendra1632.github.io/skillworld/recipes/research-paper/) | student | Find sources, review the literature, polish your draft, critique it and make talk slides. | `research-paper` |
| [SEO site audit](https://hitendra1632.github.io/skillworld/recipes/seo-site-audit/) | marketer | Find why a site is not ranking and get a prioritised fix list. | `seo-site-audit` |
| [Ship a feature](https://hitendra1632.github.io/skillworld/recipes/ship-a-feature/) | developer | From a feature request to a spec, plan, tested code, review, PR text and launch checklist. | `ship-a-feature` |
| [Validate an idea](https://hitendra1632.github.io/skillworld/recipes/validate-an-idea/) | founder | Find out whether an idea is worth building: demand, competitors, pricing and risks. | `validate-an-idea` |
| [Win a client](https://hitendra1632.github.io/skillworld/recipes/win-a-client/) | freelancer | Understand the client, set a price, shape the offer and write a proposal and NDA draft. | `win-a-client` |

Install one in Claude Code with `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --recipe <name>` (e.g. `--recipe launch-a-product`). In the Claude app, download it from its page on the website. The live list is on the [website](https://hitendra1632.github.io/skillworld/#recipes).

## Workflows

Skill (one ability) → Recipe (one job) → **Workflow (the whole system).** A workflow runs several recipes and skills in stages, stops at every decision, saves its progress in a `STATE.md` file so you can come back any day, and never publishes or sends anything for you.

| Workflow | For | What it does | Claude Code |
|---|---|---|---|
| [Codebase health programme](https://hitendra1632.github.io/skillworld/workflows/codebase-health/) | developer | Map and audit a codebase, rank the risks, fix them in test-first batches, tighten CI and docs, and report health every month. | `codebase-health` |
| [Content engine](https://hitendra1632.github.io/skillworld/workflows/content-engine/) | marketer | Set up a content machine: strategy and pillars, a search foundation, weekly production with an article, social posts and a newsletter, and a monthly review. | `content-engine` |
| [First ten customers](https://hitendra1632.github.io/skillworld/workflows/first-ten-customers/) | founder | Find your first ten paying customers: who to target, what to offer, outreach messages, call questions, proposals and a weekly pipeline review. | `first-ten-customers` |
| [Freelance launch](https://hitendra1632.github.io/skillworld/workflows/freelance-launch/) | freelancer | Set up a freelance business: a clear profile and portfolio, a brand, your prices and contract basics, and a weekly routine to win clients. | `freelance-launch` |
| [Idea to shipped app](https://hitendra1632.github.io/skillworld/workflows/idea-to-shipped-app/) | developer | Take an app idea through spec, architecture, building in tested slices, docs and a release, with a post-release fix pass. | `idea-to-shipped-app` |
| [Raise a seed round](https://hitendra1632.github.io/skillworld/workflows/raise-a-seed-round/) | founder | Prepare to raise: model and metrics, a story, an investor deck, a data room, and monthly investor updates. | `raise-a-seed-round` |
| [Thesis or long paper](https://hitendra1632.github.io/skillworld/workflows/thesis-or-long-paper/) | student | Take a long paper from question to defence: scope, sources, outline, chapter by chapter writing, polish and a presentation. | `thesis-or-long-paper` |
| [Zero to launch](https://hitendra1632.github.io/skillworld/workflows/zero-to-launch/) | founder | Take an idea to a launched product with a sharp position, a brand, launch content and a weekly growth loop. | `zero-to-launch` |

Install one with `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --flow <name>` (see all with `--list-flows`), or download it from its page on the [website](https://hitendra1632.github.io/skillworld/#workflows).

## Skill Scout

A tiny free skill that notices when you start a big job a recipe already covers and offers it once. It never pushes and installs only after your yes. Get it on the [website](https://hitendra1632.github.io/skillworld/#scout) or run `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- skill-scout`. See [`scout/README.md`](scout/README.md) for ChatGPT and Gemini setups.

## Under the hood: the skills

Every Agent Skill on GitHub, scored and cut down to one winner per job.

Hundreds of repos now ship `SKILL.md` files for Claude Code, Codex, Cursor and other agents. Most are duplicates, half-finished or tied to one framework. skillworld pulls them all, scores every skill on the same rubric, keeps **one winner per job**, and publishes that final set here.

- 📥 **Pulls** every repo in [`sources.json`](sources.json): the repos from the viral "top skills" lists, plus the best repo found per vertical
- 🧮 **Scores** every skill out of 100: adoption, freshness, spec compliance, instruction quality, safety and curation ([METHODOLOGY.md](METHODOLOGY.md))
- 🧹 **Dedupes**: similar skills are clustered and only the top scorer per cluster is kept
- 🏆 **Publishes** the final set under [`skills/`](skills), grouped by vertical, each with a `SOURCE.md` scorecard and the upstream license
- 🔁 **Refreshes daily**: a GitHub Action re-pulls every source, re-scores and commits; see [CHANGELOG.md](CHANGELOG.md)

## Not an engineer? Start here

No code needed. It takes about a minute.

1. **Pick** a starter pack for your job below, or search all skills on the **[skillworld website](https://hitendra1632.github.io/skillworld/)**.
2. **Download** the ZIP. Don't unzip a single skill's ZIP.
3. **Upload** it to Claude: **Plugins → Add → Upload plugin**. Full steps with troubleshooting: **[INSTALL.md](INSTALL.md)**.

Every skill also has a plain-English card (`CARD.md`) with a "Try this" prompt you can paste straight into Claude.

## Starter packs by role

A pack is a folder of skill ZIPs plus a `START-HERE.md`. Unzip the pack, then upload each skill ZIP to Claude.

| Role | What it's for | Download |
|---|---|---|
| **Founder** | Founders testing an idea, pricing it and getting the first customers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/founder.zip) |
| **Marketer** | Marketers who write copy, plan content and grow search traffic. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/marketer.zip) |
| **Writer** | Writers and editors who want clean drafts that sound human. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/writer.zip) |
| **Designer** | Designers making posters, banners, brand kits and clean interfaces. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/designer.zip) |
| **Developer** | Developers who want better planning, specs, reviews and write-ups before and after the code. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/developer.zip) |
| **Product Manager** | Product managers doing customer and competitor research and turning it into decisions. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/product-manager.zip) |
| **Teacher** | Teachers and trainers preparing courses, slides and handouts. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/teacher.zip) |
| **Researcher** | Researchers and students finding, reading and reviewing papers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/researcher.zip) |
| **Lawyer & Finance** | People drafting simple legal documents and working with financial files. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/lawyer-finance.zip) |
| **Job Seeker** | People polishing their résumé material, portfolio and offers. | [⬇ Download](https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/job-seeker.zip) |

## For engineers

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

## Engineer starter pack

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
