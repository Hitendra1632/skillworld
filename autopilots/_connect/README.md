# Autopilot connect

The first thing every autopilot does: it checks which of your tools are already connected, asks once what else you'd like to connect, and works without them if you say skip.

- Read-only unless an action is listed, and each of those needs your yes.
- It never asks for a password or key in the chat.
- `SKILLWORLD_CONNECT=ask` (default), `minimal` (only what the job can't do without) or `never`.
- Your "don't ask again" choices are kept in `~/.skillworld/connections.json`, with no secrets.
