# RUN-NOTES: prd-from-rough-idea

All 4 steps run on an invented company. rice_prioritizer.py was really run (stdlib Python, worked).

## Issues found
- interview-me is strictly interactive (one question at a time, a 95% confidence test, STOP after confirmation) and its default is to offer saving to docs/intent. `how` caps questions at 4, saves idea-brief.md in the output folder and tells the conductor not to continue in the same turn.
- to-spec publishes to an issue tracker, explores the codebase and uses a triage label; it also says "do NOT interview". It needs 'a connected app: issue tracker'. `how` strips all of that and keeps only the stories and out-of-scope parts. Its card level is intermediate; the PM audience can still use it.
- product-manager-toolkit: the one-page PRD template needed filling with unknown current values; `how` forces '[unknown: measure first]' instead of invention.
- RICE script: needs a CSV with effort in t-shirt sizes and reach numbers; the person rarely has them. Scores are guesses, now labelled. The script ignores dependencies (a confirmation message ranked first) and its person-month totals did not match the team's capacity. The rank step now ends with a "build first / later / not now" list and the key assumption.
- Fallback spec-driven-development is developer-oriented; used only if to-spec is missing.

## Simulated
Nothing binary. Interview answers were assumed.

## autopilot.json changes already made
`how` on all steps; brief and prd are checkpoints; the needs field says code execution (RICE script optional).
