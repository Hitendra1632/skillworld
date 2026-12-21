# RUN-NOTES: make-writing-human

Result: ran end to end, all four outputs produced. Handoffs worked (scan.md -> rewrite -> humanized -> final).

## Issues
1. ai-writing-detector prefers running `scripts/detect.js` with Node. Skill scripts were not run in this exercise, so scan.md is model-only. In real use the autopilot should say whether Node is needed; without it the skill falls back to the avoid-ai-writing rulebook (it did here, cleanly).
2. ai-writing-detector and avoid-ai-writing reference sibling skills (`../avoid-ai-writing-router/...`, `references/pattern-catalog.md`). A user who installs only the 4 named skills may miss those references. The skills degrade gracefully, but the conductor should install each skill folder whole.
3. Step 2 `avoid-ai-writing` already rewrites, then step 3 `humanizer` rewrites again, then step 4 copy-editing. Result shrank 250 -> ~95 words with placeholders. The autopilot never warns that content may be cut, nor that [NEED] placeholders may appear.
4. Step 1 scan takes the draft "unchanged" but nothing in scan.md tells step 2 a context profile; the rewrite step re-inferred it. Minor.
5. Checkpoint placement: checkpoint after `human` is fine, but a checkpoint after `rewrite` would be where content loss is most visible.

## Recommended autopilot.json changes
- steps[0] (scan) goal: "Scan for AI-writing patterns without changing the text. Works without Node (model-only); note which mode ran, and record the context profile (blog by default) at the top of scan.md."
- steps[1] (rewrite) goal: append "Never invent facts or numbers; mark gaps as [NEED: ...]."
- steps[3] (edit) goal: append "Report if the text got much shorter and keep any [NEED] placeholders."
- Add a top-level note or input `voice_sample` (optional) so humanizer can match a real voice; without it output is generic.
- Keep fallback human -> content-humanizer (exists in skills/writing/content-humanizer).
