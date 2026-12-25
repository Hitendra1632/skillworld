# Usage

Download counts for the `skills-latest` release assets, recorded daily (last update 2026-12-25).
Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.

## Top autopilots

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| seo-site-audit.zip | 1 | 1 | 1 |
| ab-test-readout.zip | 0 | 0 | 0 |
| ad-creative-set.zip | 0 | 0 | 0 |
| ai-video-shot-plan.zip | 0 | 0 | 0 |
| answer-new-leads.zip | 0 | 0 | 0 |
| api-docs-from-code.zip | 0 | 0 | 0 |
| app-store-launch-kit.zip | 0 | 0 | 0 |
| architecture-diagram-pack.zip | 0 | 0 | 0 |
| audit-my-ads.zip | 0 | 0 | 0 |
| autopilot-ab-test-readout.zip | 0 | 0 | 0 |

## Top workflows

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| build-software-end-to-end-workflow.zip | 0 | 0 | 0 |
| codebase-health-workflow.zip | 0 | 0 | 0 |
| content-engine-workflow.zip | 0 | 0 | 0 |
| first-ten-customers-workflow.zip | 0 | 0 | 0 |
| flow-build-software-end-to-end.zip | 0 | 0 | 0 |
| flow-codebase-health.zip | 0 | 0 | 0 |
| flow-content-engine.zip | 0 | 0 | 0 |
| flow-first-ten-customers.zip | 0 | 0 | 0 |
| flow-freelance-launch.zip | 0 | 0 | 0 |
| flow-from-prototype-to-production.zip | 0 | 0 | 0 |

## Top packs

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| designer.zip | 1 | 1 | 1 |
| developer.zip | 1 | 1 | 1 |
| founder.zip | 1 | 1 | 1 |
| lawyer-finance.zip | 1 | 1 | 1 |
| marketer.zip | 1 | 1 | 1 |
| product-manager.zip | 1 | 1 | 1 |
| researcher.zip | 1 | 1 | 1 |
| teacher.zip | 1 | 1 | 1 |
| writer.zip | 1 | 1 | 1 |
| job-seeker.zip | 0 | 0 | 0 |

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
