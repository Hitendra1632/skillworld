# Skill Scout

A small, free skill that notices when you start a substantial job (a pitch deck, an SEO audit, a proposal) that a skillworld
autopilot or skill already covers, and offers it once. It never pushes, and it installs only after an explicit yes.
Setup per platform is below. What each platform really supports is recorded in [`docs/PLATFORMS.md`](../docs/PLATFORMS.md) (checked 2026-12-19).

## Claude Code (and other tools that read `~/.claude/skills`)

1. Install it: `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- skill-scout`
2. Start a new session.
3. That is it. Scout can also install the thing it suggests, after your yes.

*Automatic:* yes (suggesting and installing).

## Claude app

1. Download `skill-scout.zip` from https://hitendra1632.github.io/skillworld/downloads/skill-scout.zip
2. In Claude: Plugins, Add, Upload plugin, choose the ZIP. (Turn on Code execution and file creation first.)
3. Scout suggests an autopilot or skill and gives you the download link and the three upload steps.

*Automatic:* suggesting only. The app cannot install a skill from inside a chat, so you upload the ZIP yourself.

## ChatGPT

ChatGPT does not load SKILL.md files the way Claude does, so this is a guide, not a true install.

1. Create a Custom GPT (or a Project) and paste the text from [`adapters/chatgpt/instructions.md`](adapters/chatgpt/instructions.md).
2. Optionally add https://hitendra1632.github.io/skillworld/scout-index.json to its knowledge, or paste the compact top-100 list from the same folder.
3. When it suggests an autopilot, it can run the steps from its own instructions or link you to the download.

*Automatic:* suggesting only.

## Gemini

Same idea: a guide, not a true install.

1. Create a Gem and paste the text from [`adapters/gemini/instructions.md`](adapters/gemini/instructions.md).
2. Ask it for a job; it suggests an autopilot or skill and links to the page.
3. Gemini CLI users can install skills directly: `gemini skills install <git-url> --path <dir> --scope user` (it asks for your consent). Google replaced Gemini CLI with Antigravity CLI for free, Google AI Pro and Ultra users on 18 June 2026; Gemini Code Assist Standard or Enterprise licences and paid API keys still have Gemini CLI. Antigravity CLI users can put skill folders in `~/.agents/skills/`.

*Automatic:* suggesting only in the Gemini app; the CLI can install.

## Other tools (Codex CLI, Cursor, and others that read SKILL.md)

Put the unzipped `skill-scout` folder in that tool's skills folder, for example `~/.agents/skills/` (Codex CLI, Gemini CLI) or `.cursor/skills/` (Cursor).
`install.py` takes `--dest <folder>` to install suggestions into the right place.

## How it works

- `scripts/find.py "<what the person is doing>"` matches against a local index and prints at most one result. It never reads the whole index into the chat.
- `scripts/install.py <name> --yes` downloads, checks the SHA-256, refuses unsafe ZIPs, refuses to overwrite, and writes only into the skills folder.
- The index (`index/scout-index.json`) is rebuilt every day and also published at https://hitendra1632.github.io/skillworld/scout-index.json
- Turn it off any time by saying "stop suggesting" (saved in `~/.skillworld/scout.json`).

Everything here is free and open. Nothing is tracked.
