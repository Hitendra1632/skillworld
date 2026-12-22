# Build 3: Autopilots ask what to connect, plus 16 new autopilots

This build runs in this repo (`Hitendra1632/skillworld`) with Claude Code on the owner's Mac (its terminal is signed in to GitHub). Before you change anything, read `CLAUDE.md`, `build.md`, `BUILD-PLAN-2.md`, `METHODOLOGY.md`, `autopilots/schema.json`, `autopilots/run-schema.json`, `autopilots/_judge/SKILL.md`, three `autopilots/*/autopilot.json` with their `SKILL.md` (start with `launch-a-product`), `scripts/autopilots.py`, `scripts/autopilot_health.py`, `scripts/build_site.py`, `tests/test_autopilots.py` and `site_src/`. Keep the repo's conventions and its plain, non-expert voice.

**The idea:** an autopilot does a better job when it can see the person's real data and tools: their Stripe numbers instead of a guess, their repo instead of a pasted snippet, their Drive folder instead of a summary. So every autopilot now starts by asking, once and briefly, what the person can connect, says what each connection unlocks, and works without it if they say no.

Work in the order below and commit after each part, so a failure doesn't lose everything.

---

## Part 0: Catch up on today's daily routine (22 Dec)

Today's scheduled cloud review couldn't run (no GitHub access from the cloud). Run the full CLAUDE.md daily routine first: `git pull --rebase`, discover up to 5 new repos, run the pipeline, review, then commit `Daily review 2026-12-22: +N repos, M curation changes` and push. While you discover, lean towards verticals the new autopilots in Part 6 need: finance-legal (only 4 winners), education (1), career (3), writing (12) and robotics (10).

## Part 1: `connections` in the autopilot schema

Add `connections` to `autopilots/schema.json` as a **required** array. It can be empty, but an autopilot that reads or writes the person's own data should list at least one. Each item:

| Field | Type | Meaning |
|---|---|---|
| `id` | slug | e.g. `stripe`, `google-drive`, `github`, `gmail`, `app-store-connect` |
| `name` | string | Display name, e.g. "Stripe" |
| `kind` | enum | `connector` (claude.ai / desktop connector or MCP server), `cli` (a signed-in command-line tool, e.g. `gh`, `aws`, `eas`), `account` (sign-in through the tool's own flow), `file-export` (a file the person exports and attaches, e.g. a CSV), `local-app` |
| `unlocks` | string | One plain sentence on what gets better, e.g. "Uses your real revenue and churn instead of estimates." |
| `required` | bool | `true` only if the job cannot be done at all without it. Almost always `false`. |
| `without_it` | string | What the autopilot does instead, e.g. "Asks you to paste last month's totals." This must be a real fallback, not "the step is skipped". |
| `access` | enum | `read` (the default) or `read-write`. With `read-write`, list each write action in `writes`. |
| `writes` | array | Only for `read-write`: every action that changes something in their tool (e.g. "creates draft emails, never sends"). Each one needs its own yes at run time. |
| `detect` | object | How to tell it's already available, without asking: `tool_patterns` (tool-name substrings, e.g. `stripe`, `drive`), `commands` (e.g. `gh auth status`, `aws sts get-caller-identity`), `env` (variable names only, never values) |
| `how_to_connect` | object | One short line per runtime: `claude_ai`, `claude_code`, `codex`, `gemini_cli`, `chatgpt`. Check each platform's current docs before you write these (claude.ai Settings → Connectors; `claude mcp add`; Codex `config.toml` `[mcp_servers]`; Gemini CLI `settings.json` `mcpServers`; ChatGPT connectors/apps). Use `null` where a runtime can't do it, and the card then shows the `without_it` path. |
| `privacy` | string | One line on what it reads, e.g. "Reads invoices and subscriptions for the period you choose. Nothing leaves your computer." |

Rules that `scripts/autopilots.py` enforces (the build fails otherwise):
- Every step's `takes` can name a connection as `conn:<id>`, and every `conn:<id>` must exist in `connections`.
- `required: true` is allowed only if `without_it` explains how the person can still finish (usually a file export).
- A `read-write` connection must list `writes`, and no write may send, post, publish, pay, delete or invite without a per-action yes. Drafts are fine.
- No connection may ask for a password, API key or token typed into the chat. Keys go through the platform's connector flow, a signed-in CLI, or an environment variable the person sets themselves.
- At most 4 connections per autopilot, so the question stays short. Pick the ones that change the result most.

## Part 2: The shared `autopilot-connect` skill

Add `autopilots/_connect/SKILL.md` (name `autopilot-connect`) and a `README.md`, next to `_judge`. Every autopilot's SKILL.md calls it as **step 0**, after "Before you start" and before collecting inputs. Its behaviour:

1. **Detect silently first.** Use each connection's `detect` rules to find what's already there: tool names in this session, signed-in CLIs, env var names. Don't ask about anything that's already connected.
2. **Ask once, in one short message.** The message has three parts:
   - "Already connected: Stripe ✓, GitHub ✓. I'll use them (read-only)."
   - "These would make the result better:" then one line per missing connection with what it `unlocks` and its one-line `how_to_connect` for *this* runtime.
   - "Connect any you like and say 'done', or say 'skip' and I'll use: <the `without_it` lines>."
   Use the runtime's multiple-choice question tool if it has one (Claude: AskUserQuestion), otherwise plain text. One message, never a back-and-forth per tool.
3. **Respect the answer.** "skip" means carry on with every `without_it`, and don't ask again in this run. "done" means detect again and confirm what's now available. If something still isn't there, say so in one line and use its fallback.
4. **Required connection missing:** explain in one sentence why the job needs it, offer the `without_it` route (e.g. "export the CSV from Settings → Reports and attach it"), and stop only if they refuse both.
5. **Writes need a yes every time.** Before any action listed in `writes`, show exactly what will change and wait for a yes. Default to drafts.
6. **Remember preferences, never secrets.** Save `~/.skillworld/connections.json` with only `{ "<id>": "use" | "never-ask" }` and a date. Next time, connections marked `never-ask` aren't offered. The setting `SKILLWORLD_CONNECT=ask|minimal|never` (default `ask`): `minimal` offers only `required` ones, `never` skips this step and uses the fallbacks.
7. **Record it.** Add `connections` to `autopilots/run-schema.json` (`used`, `offered_and_skipped`, `not_available`, ids only) and write it into `autopilot-run.json`.
8. **Data stays where it is.** Connected data is read only for this job. Nothing is copied into issues, logs or the run file except ids. The judge sees output files, not raw connected data.

**The judge:** update `autopilots/_judge/SKILL.md` so that when a connection was used, it checks that numbers in the outputs that came from it carry a source tag (e.g. `(from Stripe, 1–30 Nov)`), and that nothing in the outputs claims connected data when the run file says it was skipped.

**Failure issues:** `scripts/autopilot_issue.py` and the failure template get a `connections` field (ids only), so triage can see whether failures cluster in runs without a connection. Same privacy rules as before.

## Part 3: Back-fill `connections` for all 52 existing autopilots

Read each autopilot's steps and inputs and add 0–4 connections that would really change the result. Some examples to set the bar:
- `financial-model-starter`, `investor-update`: Stripe (or another billing tool), bank/accounting export (Xero, QuickBooks) as `file-export`, Google Sheets.
- `ab-test-readout`, `fix-signup-to-first-use`, `seo-site-audit`: their analytics (Google Analytics, PostHog, Microsoft Clarity), Google Search Console.
- `pr-review-and-cleanup`, `ship-a-feature`, `bug-to-fix-with-tests`, `inherit-a-codebase`, `incident-postmortem-kit`: GitHub (`gh`), the error tracker (Sentry), logs.
- `plan-my-week`: Google Calendar or Outlook, the task tool (Notion, Linear, Todoist).
- `cold-outreach-kit`, `win-a-client`: CRM (HubSpot), Gmail as **drafts only**.
- `content-week`, `repurpose-one-into-ten`: Google Drive or Notion for source material; social schedulers as drafts only.
- `user-research-synthesis`, `customer-interview-kit`: Google Drive, Notion, call recordings (Zoom, Google Meet transcripts).

Update each SKILL.md (via `scripts/autopilots.py` generation, not by hand) so step 0 calls `autopilot-connect`, and steps that use a connection say "If <name> is connected, read X from it; otherwise <without_it>." Bump each autopilot's `version` minor number.

## Part 4: Site, README and Scout

- **Cards:** under "What you get", show "Works best with:" plus small chips for each connection (logo-free text chips, no trademarks as images). Required ones say "needs".
- **Autopilot page:** add a "Connect for better results" section with a table (connection, what it unlocks, how to connect in Claude / Claude Code / Codex / Gemini CLI / ChatGPT, what happens without it, what it reads).
- **Health line:** in `scripts/autopilot_health.py`, when there are at least 5 reported runs both with and without a connection, show "Works X of Y reported runs · better with Stripe" (only from reported runs, nothing collected silently).
- **README:** in "How autopilots work", add the step "It asks what you can connect (optional), so it uses your real data", making it: pick one → connect what you like → it runs → a judge checks it → failures make it better.
- **Skill Scout:** when it suggests an autopilot, it also mentions the single most useful missing connection in one line.
- Keep the calm palette and dark mode from the last build.

## Part 5: Tests

- `tests/test_autopilots.py`: every autopilot has a valid `connections` array; every `conn:<id>` resolves; no `read-write` connection without `writes`; no "paste your API key" wording anywhere in a SKILL.md (grep for `api key`, `token`, `password` near `paste`/`type`/`send me`).
- New `tests/test_connect.py`: given a fake session with some tools present, the connect step offers only the missing ones; `never-ask` preferences are honoured; `SKILLWORLD_CONNECT=never` skips the step; the run file holds ids only.

## Part 6: 16 new autopilots for thin areas

Each one gets steps, `done_when` (3–8 objective checks), `connections`, `examples/`, a category, `next` links and `paths.json` entries, the same as the existing 52. **Use only skills that are winners after Part 0's evaluation** (`status == "winner"` in `data/skills.json`). The skill names below were winners on 22 Dec. If one has dropped out, use the best runner-up in the same cluster and note it. If an autopilot can't get 3 real skills, drop it and say so in the summary. Use a new category only where none fits (`ship-mobile-apps`, `data-and-ml`, `run-in-production`, `law-and-money`, `science-and-research`, `build-games-and-robots`).

| # | Slug | Skills (winners on 22 Dec) | Connections (pick the best 2–4) | Done when (start from these) |
|---|---|---|---|---|
| 1 | `ship-a-mobile-release` | `eas-workflows`, `eas-app-stores`, `app-store-screenshots`, `app-store-optimization` | Expo/EAS (`cli`), App Store Connect, Google Play Console, GitHub | Build passes; screenshots at every required size; store listing within character limits; release notes match the merged changes |
| 2 | `mobile-app-health-check` | `react-native-expert` / `flutter-expert` / `swift-expert` (by stack), `ui-review`, `code-review`, `ios-fix` | GitHub, crash reporter (Sentry/Crashlytics) | Stack detected from the repo; every finding cites a file:line; top 5 fixes ranked; tests still pass after any fix applied |
| 3 | `clean-a-messy-dataset` | `data-quality-frameworks`, `pandas-pro`, `dataset-curation` | Google Sheets/Drive, Postgres/BigQuery (read-only), Airtable | Cleaned file exists; row counts in/out reconciled; every dropped/changed row logged with a reason; a data-quality report with pass/fail per rule |
| 4 | `make-slow-queries-fast` | `sql-optimization-patterns`, `sql-pro` | The database (read-only, `EXPLAIN` only, never writes) | Each query has before/after `EXPLAIN` plans; no change to results (checksums match on a sample); index suggestions as a migration file, not applied |
| 5 | `chatbot-over-my-docs` | `rag-architect`, `prompt-engineering-patterns`, `eval-harness-first`, `evaluation-methodology` | Notion, Google Drive, Confluence, GitHub wiki | Runs locally; an eval set of 20+ questions from the docs; answer accuracy and citation rate reported; every answer cites a source doc |
| 6 | `fine-tune-a-small-model` | `finetuning-method-selection`, `dataset-curation`, `lora-qlora-recipes`, `evaluation-methodology` | Hugging Face (`cli`), a GPU provider | Method choice explained; train/eval split with no leakage (hash check); a baseline and a tuned score on the same eval; the model card exists |
| 7 | `deploy-my-app` | `setup-deploy`, `ci-cd-and-automation`, `observability-and-instrumentation`, `canary` | GitHub, Vercel/Netlify/Cloudflare/AWS (`cli`), Sentry | The CI file is valid (lint passes); a health check endpoint responds; a rollback command is written down and tested in preview; secrets only as env var names |
| 8 | `cut-my-cloud-bill` | `cost-optimization`, `terraform-engineer`, `kubernetes-patterns` | AWS (`aws` CLI or AWS MCP, read-only), billing CSV export, Terraform repo | Savings list with $/month per item, computed from their real usage; every change as a reviewable diff, none applied; total matches the sum |
| 9 | `nda-and-contract-starter` | `draft-nda`, `doc-coauthoring`, `esign-field-placement`, `docx` | Google Drive, DocuSign/Dropbox Sign (drafts only) | The .docx exists; every party/date/term field is filled or marked [ADD]; signature fields placed; a "Not legal advice, have a lawyer review" note at the top |
| 10 | `stock-research-brief` | `stock-analysis`, `xlsx`, `docx` | A market-data connector or a CSV export from their broker | Every number carries a source and date; bull and bear cases both present; no buy/sell instruction; a "Not financial advice" note |
| 11 | `literature-review` | `paper-lookup`, `literature-review`, `scholar-evaluation`, `research-paper-writing` | Zotero, Google Scholar alerts export, their PDFs folder | 15+ papers, each with a real DOI/URL that resolves; a synthesis table; every claim cites a paper in the list; a BibTeX file |
| 12 | `translate-and-localize` | `baoyu-translate`, `copy-editing`, `avoid-ai-writing` | Google Drive, their CMS/Notion, a glossary file | Every source string has a translation; placeholders and links unchanged (diff check); glossary terms used consistently; length limits respected |
| 13 | `turn-meetings-into-actions` | `transcribe`, `planning-and-task-breakdown`, `doc-coauthoring` | Zoom/Google Meet recordings, Google Calendar, Linear/Notion/Asana (create as **drafts** only) | Every action has an owner (or [ADD]) and a date (or [ADD]); every action quotes the transcript line it came from; nothing created in their task tool without a yes |
| 14 | `security-compliance-starter` | `information-security-manager-iso27001`, `security-audit`, `security-and-hardening` | GitHub, AWS (read-only) | A gap list mapped to ISO 27001 / SOC 2 controls; each gap has evidence (file, setting); a 30-day plan; defensive only, no exploit code |
| 15 | `browser-game-prototype` | `phaser-core`, `phaser-arcade-physics`, `performance-optimization` | GitHub (to publish to Pages, with a yes) | Game runs in a browser with no console errors (Playwright check); a win and a lose state exist; holds 60 fps in a 30s scripted run |
| 16 | `robot-policy-from-demos` | `lerobot`, `robot-data-quality`, `imitation-learning`, `mujoco`, `trial-evaluation`, `physical-safety-protocol` | Hugging Face (`cli`), their demo dataset | Data-quality report on the demos; trains and evaluates in simulation first; success rate over 20+ sim trials reported; the physical-safety checklist is filled before any real-robot step, and a real-robot run needs an explicit yes |
| 17 | `win-back-churned-customers` | `churn-prevention`, `analytics`, `offers`, `copywriting` | Stripe, analytics (PostHog/GA/Clarity), Gmail (drafts only) | Churned list built from real data with the date range stated; 3 segments with a reason each; one win-back email per segment as a draft; nothing sent |
| 18 | `prospect-list-to-first-meetings` | `prospecting`, `sales-enablement`, `copywriting` | HubSpot/CRM, Gmail (drafts only), Google Calendar | Every prospect has a public source link; each email is personal to one fact about them; drafts only, nothing sent; no scraping behind logins, and no bulk-send tooling |

Rows 17 and 18 lean on billing and CRM connections, where connecting helps most. That's 18 rows: ship the best 16 (drop the two weakest after you've checked the skills) and add the other two to `request-an-autopilot` ideas in the CHANGELOG. Put `ship-a-mobile-release`, `chatbot-over-my-docs`, `deploy-my-app` and `win-back-churned-customers` on the site's featured row.

Safety for all new autopilots: no autopilot sends, posts, pays, deletes, files issues in the person's tools or touches a real robot without a per-action yes. Legal and finance autopilots carry the "not advice" note and never give instructions to buy, sell or sign.

## Part 7: Workflows

In `orchestrations/*/orchestration.json`, the workflow runs the connect step **once at the start** for the union of its autopilots' connections, then passes the answers down so no autopilot asks again in the same workflow. Add one new workflow, `from-prototype-to-production`: `ship-a-feature` → `deploy-my-app` → `pre-launch-security-check` → `ship-a-mobile-release` (when there's a mobile app).

## Part 8: Changelog, docs, house rule

- CHANGELOG: "Autopilots now ask what you can connect (optional), so they use your real data. 16 new autopilots for mobile, data and ML, production, law and money, research, games and robots."
- INSTALL.md and USAGE.md: a short "Connecting your tools" section with the same how-to lines per runtime.
- Add to `CLAUDE.md` under the daily routine: "Review `connections` on any autopilot whose skills changed, and keep `how_to_connect` lines current when a platform changes its connector setup."
- Add this file to `.gitignore` the way `BUILD-PLAN.md` and `BUILD-PLAN-2.md` are.

## Done when

- The full CLAUDE.md pipeline and every test pass, including the new `test_connect.py`.
- Every autopilot (52 + 16) has valid `connections`; `scripts/autopilots.py` fails on a broken one (show me a forced failure).
- A test run of `/autopilot financial-model-starter` in Claude Code with **no** connections shows one short connect message, takes "skip", finishes with the fallbacks and writes `connections.offered_and_skipped` in `autopilot-run.json`.
- A test run of `/autopilot pr-review-and-cleanup` in this repo detects `gh` as already connected and doesn't ask about it.
- 16 new autopilots are on the site with "Works best with" chips, `examples/` and passing `done_when` checks on their example runs.
- Push to `main` and print a short summary: repos added today, skills in and out, the 16 autopilots added (and the 2 dropped, with why), connections added across the library, and anything that needs my decision.
