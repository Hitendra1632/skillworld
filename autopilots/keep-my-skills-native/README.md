# Keep my skills native

Keep your tailored skills up to date and fitted to how you work, on your own computer.

**For:** everyday · **Time:** 20 min · **Needs:** Claude Code or another tool that can run Python, skillworld native installed (if it is missing, you get the one command to run)

## Steps

1. **documentation-and-adrs** (addyosmani): Update tailored skills from the catalogue and keep your changes on top.
2. **documentation-and-adrs** (addyosmani): Read new signals and rebuild your list of working habits.
3. **writing-skills** (obra): Propose small changes, only where something is new.
4. **skill-creator** (anthropics): Check that each proposed version is really better than the catalogue one.
5. **documentation-and-adrs** (addyosmani): Undo changes that made you correct a skill more often.
6. **doc-coauthoring** (anthropics): Write today's short report.

## Done when

Every check must hold before the job counts as done:

- `skills-match-overlays`: Every tailored skill's SKILL.md is exactly the catalogue copy plus your changes. Check it by: Run python3 ~/.claude/skills/skillworld-native/scripts/native.py check; expect exit code 0.
- `no-red-rule-broken`: No applied change breaks a safety rule. Check it by: Run python3 ~/.claude/skills/skillworld-native/scripts/native.py validate --all; expect exit code 0.
- `conflicts-all-queued`: The number of conflicts listed in updates.md equals the number of conflicts waiting in the review queue and the number in native-report.md. Check it by: Count the conflicts in updates.md and native-report.md, then count the conflict entries in the review queue under ~/.skillworld/native/ (change nothing).
- `report-for-today`: Today's report exists in the native reports folder and lists every change applied or rolled back, or says there were none. Check it by: ls the reports folder for today's local date (date +%F); compare its applied and rolled back entries with rollbacks.md and proposals.md.
- `signals-redacted`: signals.jsonl holds no unredacted secret. Check it by: Run python3 ~/.claude/skills/skillworld-native/scripts/redact.py --scan ~/.skillworld/native/signals.jsonl; expect 0 findings. A missing file also passes.
- `nothing-applied-without-yes`: No change that adds, removes or reorders something, and no red suggestion, was applied without your yes. Check it by: Read the .native/history.jsonl of every tailored skill, not only those in proposals.md: every applied structural or red change needs a recorded accept by you.

## Try it

> Run the keep-my-skills-native autopilot and print the summary.
