# RUN-NOTES: design-critique-fix-list

Run on an invented screen described in text. Nothing was rendered, no browser opened.

## What did not fit
- impeccable is a large developer-oriented skill: its critique playbook runs a launcher, a detector script and two helper agents, and expects a browser and project files. None of that exists for a pasted description. `how` restricts it to the written design-review half and requires the line 'Review from the description only; nothing was rendered.' Without that line it would claim checks it never did.
- unslop wants to pick a direction, stop for approval and redesign. `how` limits it to the audit list. It also notes a CC-BY credit requirement; the audit file quotes none of the skill's text, but the repo's licence notice for it should stay.
- Contrast values in the fix list are estimates. A real user should check with a contrast tool; `how` asks for the assumed ratio.
- visual-design-foundations is a reference skill (tokens, scales), not a workflow; `how` tells it to write the ordered list directly.
- The autopilot suits web pages or app screens described in text or HTML; it does not read images.

## Simulated
- No rendering and no real detector run; contrast ratios are estimates.

## Changes made to autopilot.json
Added the 'description only' banner rule, the no-scripts rule, the audit-only rule, the fix-order rule and the contrast note; marked critique and fixes as checkpoints.
