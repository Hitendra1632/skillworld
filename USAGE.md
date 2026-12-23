# Usage

Download counts for the `skills-latest` release assets, recorded daily (last update 2026-12-23).
Counts are totals reported by GitHub for each file. No individual is tracked, and there are no cookies or analytics on the site.

## Top autopilots

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| ab-test-readout.zip | 0 | 0 | 0 |
| ad-creative-set.zip | 0 | 0 | 0 |
| api-docs-from-code.zip | 0 | 0 | 0 |
| app-store-launch-kit.zip | 0 | 0 | 0 |
| architecture-diagram-pack.zip | 0 | 0 | 0 |
| autopilot-ab-test-readout.zip | 0 | 0 | 0 |
| autopilot-ad-creative-set.zip | 0 | 0 | 0 |
| autopilot-api-docs-from-code.zip | 0 | 0 | 0 |
| autopilot-app-store-launch-kit.zip | 0 | 0 | 0 |
| autopilot-architecture-diagram-pack.zip | 0 | 0 | 0 |

## Top workflows

| Asset | Last 7 days | Last 30 days | All time |
|---|---:|---:|---:|
| codebase-health-workflow.zip | 0 | 0 | 0 |
| content-engine-workflow.zip | 0 | 0 | 0 |
| first-ten-customers-workflow.zip | 0 | 0 | 0 |
| flow-codebase-health.zip | 0 | 0 | 0 |
| flow-content-engine.zip | 0 | 0 | 0 |
| flow-first-ten-customers.zip | 0 | 0 | 0 |
| flow-freelance-launch.zip | 0 | 0 | 0 |
| flow-from-prototype-to-production.zip | 0 | 0 | 0 |
| flow-idea-to-shipped-app.zip | 0 | 0 | 0 |
| flow-raise-a-seed-round.zip | 0 | 0 | 0 |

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
| aeon.zip | 0 | 0 | 0 |
| agent-development.zip | 0 | 0 | 0 |
| agent-self-evaluation.zip | 0 | 0 | 0 |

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


## Make your skills native

Native skills learn how you work and rewrite your installed skills and autopilots to fit. It runs only on your computer, nothing is uploaded, every change is shown to you first, and one command undoes it. The only download is the public skillworld catalogue.

```bash
curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --native
```

The installer puts a `skillworld` command in `~/.skillworld/bin` and tells you how to add it to your PATH. It does not edit your shell settings. Then:

| Command | What it does |
|---|---|
| `skillworld native init` | Keeps a copy of each installed skillworld skill and learns your first habits |
| `skillworld native review` | Shows each proposed change; you accept, reject, edit or skip |
| `skillworld native schedule` | Sets up a daily run, only after you say yes (`unschedule` removes it) |
| `skillworld native revert <skill>` | Puts the catalogue version back |

In Claude Code you can also just say "make this skill mine" or "remember this for next time". Switch it all off with `SKILLWORLD_NATIVE=off`; delete what it learned with `skillworld native forget --all`.

On Windows use `.\install.ps1 -Native`, and `.\install.ps1 -Native -Schedule` for the daily run (not yet tested on Windows).
