# Usage

Download counts for the `skills-latest` release assets, recorded daily (last update 2026-12-26).
Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.

## Top autopilots

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| ad-creative-set.zip | 1 | 1 | 1 |
| ai-video-shot-plan.zip | 1 | 1 | 1 |
| app-store-launch-kit.zip | 1 | 1 | 1 |
| audit-my-ads.zip | 1 | 1 | 1 |
| big-purchase-decision.zip | 1 | 1 | 1 |
| browser-game-prototype.zip | 1 | 1 | 1 |
| case-study-from-transcript.zip | 1 | 1 | 1 |
| choose-between-job-offers.zip | 1 | 1 | 1 |
| clean-a-messy-dataset.zip | 1 | 1 | 1 |
| find-a-job.zip | 1 | 1 | 1 |

## Top workflows

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| content-engine-workflow.zip | 1 | 1 | 1 |
| first-ten-customers-workflow.zip | 1 | 1 | 1 |
| launch-and-sell-end-to-end-workflow.zip | 1 | 1 | 1 |
| run-in-production-end-to-end-workflow.zip | 1 | 1 | 1 |
| ship-mobile-apps-end-to-end-workflow.zip | 1 | 1 | 1 |
| start-and-validate-end-to-end-workflow.zip | 1 | 1 | 1 |
| build-software-end-to-end-workflow.zip | 0 | 0 | 0 |
| codebase-health-workflow.zip | 0 | 0 | 0 |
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
| springboot-security.zip | 1 | 1 | 1 |
| vpe-advisor.zip | 1 | 1 | 1 |
| 13c-metabolic-flux.zip | 0 | 0 | 0 |
| 3d-web-experience.zip | 0 | 0 | 0 |
| ab-testing.zip | 0 | 0 | 0 |
| accessibility-engineering.zip | 0 | 0 | 0 |
| ad-creative.zip | 0 | 0 | 0 |
| ads.zip | 0 | 0 | 0 |
| aeon.zip | 0 | 0 | 0 |
| agent-development.zip | 0 | 0 | 0 |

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
