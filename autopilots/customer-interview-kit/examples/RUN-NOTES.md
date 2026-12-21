# RUN-NOTES: customer-interview-kit

All 4 steps run on an invented idea. Nothing binary; nothing searched on the web.

## Issues found
- customer-research is a three-mode skill (analyse, online research, primary research). Without a `how` it could drift into online research or personas. Added `how`: primary research only, write the file directly.
- copywriting is a page-copy skill; for a short invite it works as a point edit. Added `how`: placeholders for name/company/gift, no invented gift-card amount.
- product-manager-toolkit has a notes analyzer script and a "Customer Interview Guide" outline, but no notes template. The step builds one from the guide; `how` says not to run scripts (the script is for finished transcripts).
- to-questionnaire interviews the person about the send and saves `to-questionnaire-<slug>.md` in the current folder. Added `how` to skip the interview and write followup-questionnaire.md in the output folder.
- Outreach advice in customer-research mentions a $50 incentive. Left as a placeholder so the person decides.

## Simulated
Notes template and questionnaire were not filled in: they need real calls.

## autopilot.json changes already made
`how` on all steps; script is the only checkpoint; fallbacks listed for script and invite.
