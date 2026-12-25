# Usage

Download counts for the `skills-latest` release assets, recorded daily (last update 2026-12-25).
Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.

## Top autopilots

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| ab-test-readout.zip | 1 | 1 | 1 |
| ad-creative-set.zip | 1 | 1 | 1 |
| ai-video-shot-plan.zip | 1 | 1 | 1 |
| answer-new-leads.zip | 1 | 1 | 1 |
| api-docs-from-code.zip | 1 | 1 | 1 |
| app-store-launch-kit.zip | 1 | 1 | 1 |
| architecture-diagram-pack.zip | 1 | 1 | 1 |
| audit-my-ads.zip | 1 | 1 | 1 |
| autopilot-ab-test-readout.zip | 1 | 1 | 1 |
| autopilot-ad-creative-set.zip | 1 | 1 | 1 |

## Top workflows

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| build-software-end-to-end-workflow.zip | 1 | 1 | 1 |
| codebase-health-workflow.zip | 1 | 1 | 1 |
| content-engine-workflow.zip | 1 | 1 | 1 |
| first-ten-customers-workflow.zip | 1 | 1 | 1 |
| flow-build-software-end-to-end.zip | 1 | 1 | 1 |
| flow-codebase-health.zip | 1 | 1 | 1 |
| flow-content-engine.zip | 1 | 1 | 1 |
| flow-first-ten-customers.zip | 1 | 1 | 1 |
| flow-freelance-launch.zip | 1 | 1 | 1 |
| flow-from-prototype-to-production.zip | 1 | 1 | 1 |

## Top packs

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| designer.zip | 1 | 1 | 1 |
| developer.zip | 1 | 1 | 1 |
| founder.zip | 1 | 1 | 1 |
| job-seeker.zip | 1 | 1 | 1 |
| lawyer-finance.zip | 1 | 1 | 1 |
| marketer.zip | 1 | 1 | 1 |
| product-manager.zip | 1 | 1 | 1 |
| researcher.zip | 1 | 1 | 1 |
| teacher.zip | 1 | 1 | 1 |
| writer.zip | 1 | 1 | 1 |

## Top skills

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| ab-testing.zip | 1 | 1 | 1 |
| accessibility-engineering.zip | 1 | 1 | 1 |
| ad-creative.zip | 1 | 1 | 1 |
| ads.zip | 1 | 1 | 1 |
| aeon.zip | 1 | 1 | 1 |
| agent-development.zip | 1 | 1 | 1 |
| ai-behavior-trees-utility-ai.zip | 1 | 1 | 1 |
| ai-security.zip | 1 | 1 | 1 |
| ai-seo.zip | 1 | 1 | 1 |
| ai-writing-detector.zip | 1 | 1 | 1 |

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
