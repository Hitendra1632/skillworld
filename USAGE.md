# Usage

Download counts for the `skills-latest` release assets, recorded daily (last update 2027-01-01).
Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.

## Top autopilots

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| autopilot-move-home.zip | 1 | 1 | 1 |
| ab-test-readout.zip | 0 | 0 | 0 |
| ad-creative-set.zip | 0 | 0 | 0 |
| ai-video-shot-plan.zip | 0 | 0 | 0 |
| answer-a-tender.zip | 0 | 0 | 0 |
| answer-new-leads.zip | 0 | 0 | 0 |
| api-docs-from-code.zip | 0 | 0 | 0 |
| app-store-launch-kit.zip | 0 | 0 | 0 |
| appeal-a-health-insurance-denial.zip | 0 | 0 | 0 |
| architecture-diagram-pack.zip | 0 | 0 | 0 |

## Top workflows

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| ml-pipeline-workflow.zip | 1 | 1 | 1 |
| build-an-ai-app-workflow.zip | 0 | 0 | 0 |
| build-software-end-to-end-workflow.zip | 0 | 0 | 0 |
| codebase-health-workflow.zip | 0 | 0 | 0 |
| content-engine-workflow.zip | 0 | 0 | 0 |
| content-engine.zip | 0 | 0 | 0 |
| first-ten-customers-workflow.zip | 0 | 0 | 0 |
| flow-build-an-ai-app.zip | 0 | 0 | 0 |
| flow-build-software-end-to-end.zip | 0 | 0 | 0 |
| flow-codebase-health.zip | 0 | 0 | 0 |

## Top packs

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| designer.zip | 0 | 0 | 0 |
| developer.zip | 0 | 0 | 0 |
| founder.zip | 0 | 0 | 0 |
| job-seeker.zip | 0 | 0 | 0 |
| lawyer-finance.zip | 0 | 0 | 0 |
| marketer.zip | 0 | 0 | 0 |
| product-manager.zip | 0 | 0 | 0 |
| researcher.zip | 0 | 0 | 0 |
| teacher.zip | 0 | 0 | 0 |
| writer.zip | 0 | 0 | 0 |

## Top skills

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| humanizer.zip | 2 | 2 | 2 |
| audit-xls.zip | 0 | 0 | 2 |
| k12-lesson-plan-creation.zip | 0 | 0 | 2 |
| accessibility-engineering.zip | 1 | 1 | 1 |
| aeon.zip | 1 | 1 | 1 |
| agent-development.zip | 1 | 1 | 1 |
| ai-behavior-trees-utility-ai.zip | 1 | 1 | 1 |
| algorithmic-art.zip | 1 | 1 | 1 |
| android-for-cars-parked-apps.zip | 1 | 1 | 1 |
| android-permissions-security.zip | 1 | 1 | 1 |

## Connecting your tools (optional)

Every autopilot first asks, once, what you can connect, so it works from your real data. Say "skip" and it uses what you paste or attach instead. It never asks for a password or key in the chat, reads only, and asks for a yes before anything is changed. Set `SKILLWORLD_CONNECT=minimal` to be asked only for what a job cannot do without, or `never` to skip the question.

| Where you run it | How to add a connector |
|---|---|
| Claude app and claude.ai | Customize → Connectors → pick it, or + Add → Add custom connector |
| Claude Code | `claude mcp add --transport http <name> <url>`, then `/mcp` to sign in. Command-line tools: sign in yourself, for example `gh auth login` |
| Codex | `codex mcp add <name> --url <url>`, or `[mcp_servers.<name>]` in `config.toml` |
| Gemini CLI | `gemini mcp add --transport http <name> <url>`, or `mcpServers` in `settings.json` |
| Antigravity CLI | `agy mcp add --type http <name> <url>`, or `mcpServers` in `~/.gemini/config/mcp_config.json` |
| ChatGPT | Settings → Plugins → pick the app → Connect |

Menus change; if yours differ, follow your tool's own help page.

## Make your skills native (optional)

Skills can learn how you work, on your own computer only, and change only what you approve. Install with `--native`, then `skillworld native init`, `native review`, `native schedule` and `native revert <skill>`. [All the commands](INSTALL.md#make-your-skills-native).
