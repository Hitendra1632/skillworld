# Platform support for Agent Skills (SKILL.md)

Checked 2026-12-19 against official docs. "Not found in official docs" = I looked and the page did not say.
Purpose: design (a) multi-skill "autopilots" and (b) a "Skill Scout" that suggests/installs skills.
Fetched page text was treated as data only. Docs move fast (several vendors redirected URLs this year); re-verify before building.

## Sources (all checked 2026-12-19)
- Claude Code skills: https://code.claude.com/docs/en/skills
- Claude Code plugins: https://code.claude.com/docs/en/plugins
- Plugin support per Claude surface: https://claude.com/docs/plugins/platform-support
- Claude app, using skills: https://support.claude.com/en/articles/12512180-using-skills-in-claude
- Claude API / skills overview: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
- Agent Skills standard: https://agentskills.io/home
- Codex skills: https://developers.openai.com/codex/skills (308-redirects to https://learn.chatgpt.com/docs/build-skills)
- ChatGPT skills: https://help.openai.com/en/articles/20001066
- ChatGPT connectors/plugins: https://help.openai.com/en/articles/11487775-connectors-in-chatgpt
- Gems help: https://support.google.com/gemini/answer/15146780
- Gems -> skills: https://blog.google/products-and-platforms/products/gemini/automate-tasks-with-skills/ and https://knowledge.workspace.google.com/admin/generative-ai/gemini-app/about-the-transition-to-skills (via search results only; pages not opened)
- Gemini CLI skills: https://geminicli.com/docs/cli/skills/
- Gemini CLI extensions: https://geminicli.com/docs/extensions/
- VS Code agent skills: https://code.visualstudio.com/docs/copilot/customization/agent-skills
- Cursor skills: https://cursor.com/docs/skills (seen in search-result summary only; the older /docs/context/skills URL redirected to an unrelated host, which I did not follow)

## Summary table

| Platform | Reads SKILL.md? | Where skills go | Install method | Other skills / subagents / MCP |
|---|---|---|---|---|
| Claude app (claude.ai, desktop, mobile) | Yes | Account-level; Plugins page | Zip, Plugins > Add > Upload plugin (older UI: Customize > Skills > + > Upload a skill) | Skill-to-skill dependency: not covered. Plugins can bundle skills + remote MCP connectors; plugin agents/hooks ignored in plain chat |
| Claude Code | Yes (Agent Skills standard + extensions) | `~/.claude/skills/<n>/SKILL.md`, `.claude/skills/<n>/SKILL.md`, nested `<sub>/.claude/skills`, plugin `skills/` | Copy folder, or `/plugin` marketplaces | Subagents (`context: fork`, `agent:`; subagent `skills:` preloads), MCP servers, MCP-served skills (v2.1.331+) |
| Claude API | Yes (custom + prebuilt pptx/xlsx/docx/pdf) | Workspace-wide via `/v1/skills` | Upload via Skills API; reference in `container.skills` with code-execution tool | Container has no network, no runtime pip install |
| ChatGPT | Yes (Agent Skills standard per OpenAI Academy results) | Plugins > Skills tab | Upload from computer; zip vs folder not stated | Plugins bundle skills and/or apps; skill-calls-skill not stated |
| Codex CLI | Yes | `$CWD/.agents/skills`, parents up to `$REPO_ROOT/.agents/skills`, `~/.agents/skills`, `/etc/codex/skills` | `$skill-installer <name>` or copy folder | Optional `agents/openai.yaml`; plugins for distribution |
| Gemini app | Yes (checked 2026-12-25) | In-app: Customize > Skills | Create > Upload a SKILL.md, folder or ZIP (personal accounts, 18+) | Scripts needing internet are blocked; 100 MB and 100 files at most |
| Gemini CLI | Yes | `~/.gemini/skills` or `~/.agents/skills` (user); `.gemini/skills` or `.agents/skills` (workspace) | `gemini skills install <git-url> [--path] [--scope user\|workspace] --consent` | Extensions bundle MCP, skills, commands, hooks, sub-agents |
| Cursor | Yes | `.cursor/skills/` (+ also reads `.claude/skills`, `.codex/skills`, `~/.claude/skills`, `~/.codex/skills`), `.agents/skills` | Copy folder | Not checked |
| VS Code / GitHub Copilot | Yes | Workspace or User location per harness; exact paths not found in pages I could open | Create via Agent Customizations editor or copy folder | Not checked |

## 1. Claude

### Claude app (claude.ai, desktop, mobile)
- Custom skills: zip the skill folder, Plugins > Add > Upload plugin. Requirements: folder name must match the skill name, SKILL.md required, valid name/description. A "single top-level folder" is consistent with the folder-name rule but the help article does not use those words.
- Plans: Free, Pro, Max, Ultra, Team, Enterprise; code execution/file creation must be on. Team/Enterprise owners can disable user skills; Enterprise can scan uploads.
- Upload field allow-list: `name, description, license, compatibility, metadata, allowed-tools`. Other frontmatter (Claude Code extras such as `context`, `disable-model-invocation`) causes a hard error on upload.
- Can a skill rely on other installed skills? Not documented (help article: "not covered"). Treat as no guarantee; do not hard-depend. Skills do not sync across surfaces (claude.ai vs API vs Claude Code are separate).
- Plugins: same plugin folder installs on chat, Cowork, Claude Code, but chat loads only skills, commands (as skills) and remote http/sse MCP connectors. Agents and hooks are ignored in chat except in the "unified Claude experience". Local MCP servers ignored in chat. Upload limit 200 MB / 5,000 files per plugin.
- Subagents: only via plugin `agents/` in Cowork/Claude Code (see table above).
- Network from skills in claude.ai: depends on user/admin settings (full, partial, none).

Best route for an autopilot (Claude app):
1. Put the autopilot in ONE skill (SKILL.md orchestrating steps, other steps as `references/*.md`), or ship it as a plugin zip with all member skills inside. Do not rely on separately installed skills.
2. Zip (single top-level folder = skill name), upload at claude.ai/plugins, test in a fresh chat.

Best route for Scout (Claude app):
1. Automation not possible (no documented API to install into a user's account from outside). Scout publishes a downloadable zip per skill / autopilot plugin.
2. User downloads, uses Plugins > Add > Upload plugin. Alternative: publish a plugin marketplace on GitHub (chat supports adding your own GitHub marketplaces, up to 25).

### Claude Code
- Paths: personal `~/.claude/skills/<name>/SKILL.md`, project `.claude/skills/`, nested, `--add-dir`, plugin `<plugin>/skills/` (invoked `/plugin:skill`), enterprise managed. Precedence enterprise > personal > project.
- Follows Agent Skills standard plus extensions: `disable-model-invocation`, `user-invocable`, `context: fork`, `agent`, `!cmd` injection.
- Skill-calls-skill: not documented as direct invocation. Documented: stacking at prompt (`/a /b`, up to six), `Skill(name)` permission rules, subagent `skills:` preload, `context: fork`.
- Plugins bundle skills, agents, hooks, MCP servers, installed with `/plugin` or `claude plugin install`, marketplaces via `.claude-plugin/marketplace.json`. Scopes: user, project, local.
- Network: full (same as the user's machine).

Best route for an autopilot (Claude Code):
1. Ship the autopilot as a plugin (skills + optional agents) with its own marketplace.json in the skillworld repo, so all member skills install together.
2. User runs `/plugin marketplace add Hitendra1632/skillworld` then installs the autopilot plugin. Fallback: copy folders into `~/.claude/skills/`.

Best route for Scout (Claude Code):
1. Fully automatable: Scout is itself a skill that runs `git clone --depth 1` / `gh` and copies a chosen folder into `~/.claude/skills/` (or `.claude/skills/`), after showing the SKILL.md and asking approval.
2. Or Scout emits `/plugin marketplace add ...` and `/plugin install ...` lines for the user to run.

### Claude API
- `container.skills` entries with `type` and `skill_id`; requires the code execution tool; custom skills uploaded via `/v1/skills`, workspace-wide. Also Managed Agents: `skills` array or GitHub repo mounted on the session.
- Sandbox: no network, no runtime package install. Skills that fetch URLs or pip install will fail.
- Not eligible for ZDR/HIPAA.

Best route for an autopilot (API):
1. Upload each member skill (or one merged skill) to `/v1/skills`.
2. List all ids in `container.skills` in one request; keep scripts offline-capable.

Best route for Scout (API):
1. Not applicable as an installer for end users; it is developer-side. Scout can output a small script that calls `/v1/skills` upload with the chosen folder.
2. Developer runs it with their own API key (never put keys in Scout).

## 2. OpenAI

### ChatGPT
- Skills in ChatGPT: Plugins > Skills tab > Add > Upload from your computer; also create via chat or Skills editor, or install ones shared in workspace. Offered to eligible Business, Enterprise, Healthcare, Edu users (help article). Uploads are scanned ("Needs Review"/"Blocked"). ZIP vs folder: not found in official docs.
- Agent Skills standard: stated in OpenAI Academy results (skills move between OpenAI products, e.g. Codex); personal skills must be added per surface, no sync.
- Plugins bundle skills and/or apps (connectors); skill-calls-skill: not stated. Skill metadata can declare MCP tool dependencies (developer docs, via search summary).
- Custom GPTs, Projects, custom MCP connectors/developer mode: not covered by the pages I opened; not found in official docs here. Free/Plus availability of skills: not found in official docs.

Best route for an autopilot (ChatGPT):
1. Package the autopilot as one skill (or plugin) with `references/` for sub-steps.
2. Upload under Plugins > Skills (Business/Enterprise/Edu only); on other plans fall back to pasting the autopilot into a Project's instructions (manual, unverified).

Best route for Scout (ChatGPT):
1. Not automatable (no documented install API).
2. Scout produces a zip + one-line "Plugins > Skills > Add > Upload" instruction; user uploads.

### Codex CLI
- Reads SKILL.md (`name` + `description` required; optional `scripts/`, `references/`, `assets/`, `agents/openai.yaml`).
- Locations: `$CWD/.agents/skills`, parent dirs up to `$REPO_ROOT/.agents/skills`, `$HOME/.agents/skills`, `/etc/codex/skills`, plus bundled system skills (`skill-creator`, `skill-installer`). Duplicate names are not merged.
- Install: `$skill-installer <name>` or ask it to pull from another repo; auto-detects changes (restart if missing). Distribute beyond a repo via plugins.

Best route for an autopilot (Codex):
1. Put all member skills in the repo's `.agents/skills/` (or `~/.agents/skills/`), autopilot skill listing the order.
2. Restart Codex and invoke the autopilot skill by name.

Best route for Scout (Codex):
1. Scout as a skill that clones the source and copies the folder to `~/.agents/skills/` (same mechanism as Claude Code).
2. Or tell the user to run `$skill-installer` with the repo URL.

## 3. Google

### Gemini app
- Gems (custom instructions + Knowledge files from device, Drive, NotebookLM). Help page does not say whether Gems can fetch URLs: not found in official docs.
- Per Google announcements (via search results, Sept 2026): skills roll out in the Gemini app from 2026-10-13; Gems move to Settings 2026-11-17 and auto-migrate to draft skills; business/enterprise Gems cut-off no sooner than 2027-03-01, education 2027-06-01. Gems page itself says Gems go away on personal accounts from Nov 2026.
- Checked 2026-12-25: Gemini app skills use SKILL.md and accept an uploaded SKILL.md, folder or ZIP. Name: 64 characters, description: 1,024. https://support.google.com/gemini/answer/17094296 and https://support.google.com/gemini/answer/18977944. Skills do not sync between the Gemini app and Workspace apps.

Best route for an autopilot (Gemini app):
1. Upload the single ZIP from scripts/build_portable.py (one SKILL.md with the step guides under references/).
2. Or paste the job's paste.txt into a new chat; this needs no setup.

Best route for Scout (Gemini app):
1. Not automatable.
2. Scout shows the skill text with a "copy this into a new skill" instruction; user pastes it.

### Gemini CLI
- Skills supported. Locations (low to high precedence): built-in, extension, user (`~/.gemini/skills` or `~/.agents/skills`), workspace (`.gemini/skills` or `.agents/skills`); `.agents` beats `.gemini` in the same tier.
- Commands: `gemini skills list|install <git-url>|uninstall`, `--scope user|workspace`, `--path <subdir>`, `--consent`; in-session `/skills list|link|enable|disable|reload`.
- Extensions: `gemini extensions install <github-url>`; bundle MCP servers, commands, hooks, sub-agents, skills.
- Notice on the docs: Gemini CLI replaced by Antigravity CLI for unpaid-tier/Google One users on 2026-06-18 (checked 2026-12-23: Gemini Code Assist Standard/Enterprise licences and paid API keys keep Gemini CLI, https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/ ; Antigravity CLI reads `.agents/skills`, `~/.agents/skills` and `~/.gemini/skills`, https://antigravity.google/docs/skills ; MCP via `agy mcp add`, https://antigravity.google/docs/mcp ).

Best route for an autopilot (Gemini CLI):
1. Package as a Gemini extension (skills + commands) in a git repo, or put all skills in `.agents/skills/`.
2. `gemini extensions install <repo-url>`, or `gemini skills install <repo> --path <autopilot-dir>`.

Best route for Scout (Gemini CLI):
1. Scout runs `gemini skills install <git-url> --path <dir> --scope user` for the user (needs their consent flag/approval).
2. Verify with `gemini skills list --all`.

## 4. Other adopters
- agentskills.io states a "large number" of tools adopt the format and links a Client Showcase (https://agentskills.io/clients.md); the showcase list did not render in my fetch, so I do not name clients from it.
- Cursor: `.cursor/skills/` project folder (nested category folders ok; monorepo subfolders scope to that subtree); also loads `.agents/skills`, `.claude/skills`, `.codex/skills`, `~/.claude/skills`, `~/.codex/skills`; invoke with `/` in Agent chat. Source: search-result summary of cursor.com/docs/skills; confirm on the page. User-level Cursor path: not found in official docs.
- VS Code / GitHub Copilot: SKILL.md folder with `name`/`description`; optional `user-invocable`, `disable-model-invocation`; Workspace vs User locations "depend on harness". Exact paths: not found in the pages opened (reference page: https://code.visualstudio.com/docs/agents/reference/agent-skills-reference).
- Google Antigravity: Gemini CLI replacement for unpaid and Google One users; supports SKILL.md skills (see Gemini CLI above).

Cursor, route for an autopilot: put all member skills in the repo `.cursor/skills/` or `.agents/skills/`; commit it. Route for Scout: Scout copies the folder into `.agents/skills/` (read by Cursor, Codex, Gemini CLI) after user approval.
VS Code/Copilot, route for an autopilot: create via Agent Customizations editor (Workspace), then paste member skills; verify the path it offers. Route for Scout: have the user create a skill in the editor and paste/copy the folder into the path the editor shows.

## Design takeaways
- Most portable location: `.agents/skills/` is read by Codex, Gemini CLI, Cursor; `.claude/skills/` by Claude Code and Cursor. Scout can install to both.
- Only use the portable frontmatter (`name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`) so zips upload on claude.ai.
- Never depend on another skill being installed: bundle autopilot steps inside one skill or one plugin.
- Skills do not sync between surfaces; Scout must give per-surface instructions.
- Scout automation is realistic only for filesystem agents (Claude Code, Codex, Gemini CLI, Cursor); chat apps are manual upload.

## 5. Workflows (orchestrations): subagents, commands, scheduling
Checked 2026-12-19 against official docs; fetched text treated as data. "Not found in official docs" = not on the pages I opened.
A workflow here = several stages run over several sessions, with progress saved in a `STATE.md` (stage done, outputs, next step) that every session reads first and updates last.

Sources (all checked 2026-12-19):
- Claude Code subagents: https://code.claude.com/docs/en/sub-agents
- Claude Code scheduling (/loop, cron): https://code.claude.com/docs/en/scheduled-tasks
- Claude Code cloud scheduled tasks: https://code.claude.com/docs/en/routines
- Claude Code hooks: https://code.claude.com/docs/en/hooks
- Claude Code skills / plugins: https://code.claude.com/docs/en/skills , https://code.claude.com/docs/en/plugins
- Claude app scheduled tasks: https://support.claude.com/en/articles/13854387-schedule-recurring-tasks-in-claude-cowork
- Claude Projects: https://support.claude.com/en/articles/9519177-how-can-i-create-and-manage-projects
- Codex subagents: https://learn.chatgpt.com/docs/agent-configuration/subagents
- Codex scheduled tasks: https://learn.chatgpt.com/docs/automations
- Codex non-interactive / resume (via search results; page not opened): https://learn.chatgpt.com/docs/non-interactive-mode
- Gemini CLI subagents: https://geminicli.com/docs/core/subagents/
- Gemini CLI custom commands: https://geminicli.com/docs/cli/custom-commands/
- ChatGPT tasks: https://help.openai.com/en/articles/10291617-scheduled-tasks-in-chatgpt
- ChatGPT Projects: https://help.openai.com/en/articles/10169521-projects-in-chatgpt
- Gemini scheduled actions (via search results; page not opened): https://support.google.com/gemini/answer/16316416

### Claude Code
- Subagents: Markdown + YAML in `.claude/agents/` (project), `~/.claude/agents/`, plugin `agents/`, or `--agents` flag. Required: `name`, `description`. Optional: `tools`, `model`, `skills`, `hooks`, `memory`, `isolation: worktree`, `maxTurns`. Nesting allowed, 3 layers by default.
- Commands: skills are invoked as `/name`; plugin skills as `/plugin:skill`. Plugins bundle skills, agents, hooks, MCP; marketplaces via `.claude-plugin/marketplace.json`.
- Hooks: `SessionStart`, `Stop`, `SubagentStop`, `TaskCompleted`, `PreCompact` and more; `Stop` can block stopping. Hooks keep no state themselves (they can write files).
- Scheduling: `/loop` (session-scoped, needs open session, expires after 30 days, up to 50 tasks); Desktop scheduled tasks (local machine, survive restarts); cloud scheduled tasks (research preview, fresh clone, minimum interval 1 hour, no local files).
- Best route for a workflow: one orchestrator skill plus stage subagents in a plugin; each stage reads then updates `STATE.md` in the repo. For unattended runs use a cloud scheduled task that commits `STATE.md`, or `/loop` for in-session polling.
- Fallback: run one stage per session via `/name stage-2`, then tell the person what to run next.

### Claude app (claude.ai, desktop, mobile)
- Projects: knowledge files and instructions apply to every chat in the project; each project has its own memory. Context does not carry across chats unless it is in project knowledge.
- Scheduled tasks: all paid plans; describe task + schedule in a chat, or Cowork > Scheduled > New task. Usually runs remotely; choosing a local folder makes it require the computer awake with Desktop open. Each run is its own session. Numeric cap: not found in official docs.
- Connectors: remote MCP via plugins (see section 1). Subagents in plain chat: not found in official docs (plugin agents are ignored in chat per section 1).
- Best route for a workflow: a Project holding the autopilot skill and a `STATE.md` as a knowledge file; the person re-uploads the updated STATE.md (or pastes it) at each session. Whether Claude can edit project knowledge itself: not found in official docs.
- Fallback: one stage per chat; Claude ends with an updated STATE.md block to save, plus "come back and paste this".

### Codex CLI
- Subagents: TOML files in `.codex/agents/` or `~/.codex/agents/` (`name`, `description`, `developer_instructions`); built-in `default`, `worker`, `explorer`; invoked by asking, or when `AGENTS.md`/skills say so; `/subagents` switches threads. They inherit sandbox/approval and cannot change them; approvals needed in non-interactive runs fail.
- Commands: skills called as `$skill-name` (also inside scheduled-task prompts). Custom slash commands/prompts: not found in official docs; documented slash commands (`/resume`, `/goal`) are interactive only.
- Scheduling: scheduled tasks (automations) are documented for the ChatGPT desktop app, with RRULE cadences, worktree option, unattended. A scheduler inside the CLI: not found in official docs. `codex exec` runs non-interactively and `codex exec resume --last` continues a session, so an OS cron can drive it (the cron itself is your tooling, not a Codex feature).
- Best route for a workflow: orchestrator skill in `.agents/skills/` + `STATE.md` in the repo; run `codex exec "$workflow continue from STATE.md"` per stage.
- Fallback: run one stage per session; the skill ends by printing the next command.

### Gemini CLI
- Subagents: Markdown in `.gemini/agents/` or `~/.gemini/agents/`, extensions can bundle them; `@name` or auto-delegation; subagents cannot call subagents; defaults 30 turns / 10 min.
- Commands: TOML in `.gemini/commands/` (`prompt`, `description`; `{{args}}`, `!{shell}`, `@{file}`); folders become `/git:commit`. Extensions bundle commands, skills, MCP, hooks, sub-agents (section 3).
- Scheduling: not found in official docs. Note: the docs say Gemini CLI was replaced by Antigravity CLI for unpaid/Google One users on 2026-06-18 (not checked).
- Best route for a workflow: extension with a `/workflow:next` command whose prompt does `@{STATE.md}` and runs the next stage (shell injection could also append results to it).
- Fallback: no scheduling and flat subagents: run one stage per session, and tell the person to run `/workflow:next` again.

### ChatGPT
- Projects: instructions (override global ones), files (5 Free, 25 Go/Plus, 40 higher plans), project-only memory option, sharing.
- Tasks: Scheduled > New task or ask in chat; caps 3 Free/Go, 5 Plus, 10 Business/Edu, 15 Pro/Enterprise; hourly at best; event-triggered tasks (Gmail, Slack, GitHub) on eligible plans; notifications by push/email.
- Subagents / custom commands in chat: not found in official docs.
- Best route for a workflow: a Project with the autopilot in instructions and STATE.md as a project file or saved response; a Task re-runs the next stage on a schedule (whether a task can update project files: not found in official docs).
- Fallback: one stage per chat inside the Project; ChatGPT ends with the new STATE.md text to paste back.

### Gemini app
- Gems (and the move to skills, section 3): custom instructions plus knowledge files. Subagents, commands: not found in official docs.
- Scheduled actions: per search-result summary of Google's help page, up to 10 active, may need Google AI Pro/Ultra or Keep Activity on; results prepared ahead; auto-pause on inactivity. Page not opened; verify.
- Best route for a workflow: one Gem/skill with the stages in its instructions and STATE.md attached as knowledge; a scheduled action only for simple recurring prompts.
- Fallback: one stage per chat; person pastes the updated STATE.md back each time.

### Design takeaways for workflows
- Make `STATE.md` the single source of truth (stage, outputs, next step, date); every stage reads it first and rewrites it last.
- Write each stage as plain steps in one orchestrator skill, so it works without subagents; add subagents only as a Claude Code/Codex/Gemini CLI speed-up.
- Use only features each platform documents: cron/cloud tasks for Claude Code, scheduled tasks for Claude app and ChatGPT; everything else is manual.
- Always end a stage with a "next step" line telling the person exactly what to say or run, and when to come back.
- Ship per-platform install notes (plugin, `.agents/skills/`, extension, Project) rather than one universal package.

## Native skills: what works where

Native skills change your installed skills to fit how you work. Everything it learns stays on your computer.

| Where you run it | What works |
|---|---|
| Claude Code | Everything: learns from your sessions, run files and project files; proposes, judges and applies changes; daily run |
| Codex and Gemini CLI | Autopilots look for your personal layer in `~/.skillworld/native/`. The `skillworld native` tool only tailors skills in `.claude/skills` (your home folder or the current project), not in `~/.agents/skills` or `~/.gemini/skills`. It learns from run files and project files, not from your chats |
| Claude app and ChatGPT | Say "remember this for next time", and carry your profile over with `skillworld native export`. It does not read your chats |

We did not check the current documentation of Codex or Gemini CLI for where they keep session transcripts, so reading transcripts is off for them. The installer and tests are built around Claude Code; Native skills has not been tried inside the other tools.
