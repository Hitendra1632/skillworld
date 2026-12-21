# Autopilot judge

The independent checker behind every skillworld autopilot. An autopilot runs a chain of skills; the judge then opens the saved files and checks each "done when" condition with real tools (it never guesses), reports pass, fail or cannot-check with evidence, asks you one question ("Is this what you wanted?"), and writes `autopilot-run.json` next to your files.

- Installed automatically with every autopilot (as the skill `autopilot-judge`).
- Runs as a separate subagent where the tool supports it, so the worker does not mark its own homework.
- `cant_check` counts as a fail. A "no" from you counts as a fail.
- Nothing is uploaded. The run file stays on your computer.

How it works is in `SKILL.md`; the run file shape is in `run-schema.json`.
- If an autopilot still fails after the retries, it can offer to write a failure report as a public issue on github.com/Hitendra1632/skillworld. It is opt-in: you read the whole draft first and nothing is filed without your yes. The draft never has your files, links, paths, names, numbers or secrets, only paraphrases. Set `SKILLWORLD_ISSUES=never` to switch the offer off.
