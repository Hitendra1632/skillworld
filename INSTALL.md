# How to install a skill in Claude (no code needed)

A skill is a small set of instructions that teaches Claude how to do one job well. Installing one takes about a minute.

You need a Claude account (Free, Pro, Max, Team or Enterprise). Skills work in the Claude app on the web and desktop, and skills you turn on there also load in Claude Code when you sign in with the same account.

## 1. Turn on skills (once)

In Claude, go to **Settings → Capabilities** and switch on **Code execution and file creation**
(in the newer layout it's called **Create and edit files**). Skills need this.

On Team and Enterprise plans an owner has to enable it first, in **Organization settings → Plugins → Policy**.

## 2. Download the skill

Find a skill on the [skillworld website](https://hitendra1632.github.io/skillworld/) or in the
[starter packs](README.md#starter-packs-by-role), and click **Download for Claude**.
**Don't unzip the file.** Claude wants the ZIP as it is.

Direct link format, if you know the skill's name:
`https://github.com/Hitendra1632/skillworld/releases/download/skills-latest/<skill-name>.zip`

## 3. Upload it to Claude

1. Click **Plugins** in the sidebar (or go to [claude.ai/plugins](https://claude.ai/plugins)).
2. Click **Add**, then **Upload plugin**.
3. Choose the ZIP you downloaded. The skill appears under **Your plugins**.

If your sidebar still says **Customize**, go to **Customize → Skills**, click **+**, then **+ Create skill**, then **Upload a skill**.

## 4. Try it

Open a new chat and paste the skill's **Try this** prompt from its card. Claude uses a skill when it fits your request.
You can also say "use the *skill-name* skill".

## If something goes wrong

- **Upload error:** the ZIP is usually too large or the folder inside doesn't match the skill's name. Our ZIPs are built to avoid both, so re-download the file from skillworld and try again.
- **I don't see Skills or Plugins:** make sure code execution is on (step 1), then reload the page.
- **Claude doesn't use the skill:** say its name in your request, for example "use the humanizer skill to rewrite this".
- **A skill says it needs a terminal:** it is built for developers (Claude Code). Use the Claude Code tab on the skill's page, or the engineer instructions in the [README](README.md#install).

## Staying safe

Skills can include scripts. Only install skills from sources you trust, and read one before you turn it on if you're unsure.
skillworld skips any skill whose scan shows risks, such as turning off permission prompts or having no clear license, and keeps the author's credit and license inside every ZIP.

Official help page: [Use skills in Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude).


## Autopilots and Skill Scout

An **autopilot** is one free pack that runs a whole job (a pitch deck, an SEO audit, a proposal) using several skills in order.

- **Claude app:** open the autopilot page on the website, download the ZIP, unzip it, then upload each ZIP inside (Plugins, Add, Upload plugin), starting with the one named `autopilot-...`. Then start it with `/autopilot <name>` (the start line shown on the page, for example `/autopilot launch-a-product`). Also upload `autopilot-connect.zip` (it asks what you can connect) and `autopilot-judge.zip`, the independent checker every autopilot runs at the end.
- **Claude Code:** `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --autopilot launch-a-product` (see all with `--list-autopilots`), then start it in Claude Code with `/autopilot launch-a-product`. The installer also adds `autopilot-judge`, the checker that confirms the job is really done. Windows: `.\install.ps1 -Autopilot launch-a-product`.

**Skill Scout** suggests an autopilot or skill when you start a big job, and installs only after your yes: `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- skill-scout`. Setup for the Claude app, ChatGPT and Gemini is in [`scout/README.md`](scout/README.md).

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

## Workflows

A **workflow** runs a whole system in stages (for example idea to launch) and saves its progress in a `STATE.md` file so you can stop and come back.

- **Claude app:** open the workflow page on the website, download the ZIP, unzip it, then upload each ZIP inside (Plugins, Add, Upload plugin), starting with the one named `flow-...`.
- **Claude Code:** `curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --flow zero-to-launch` (see all with `--list-flows`). Windows: `.\install.ps1 -Flow zero-to-launch`.

It stops at every decision and never publishes, sends or spends anything for you.

## Install a whole path

A path is a short list of autopilots in order, toward a bigger goal (for example "Idea to first customer").

```bash
curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --list-paths
curl -fsSL https://hitendra1632.github.io/skillworld/install.sh | bash -s -- --path idea-to-first-customer
```

On Windows PowerShell use `-ListPaths` and `-Path <name>` with install.ps1 (not yet tested on Windows).
