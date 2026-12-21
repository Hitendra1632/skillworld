# RUN-NOTES: choose-between-job-offers

All 4 steps run with an invented person; all money figures EXAMPLE. decision-memo.docx not built (no Word builder run); an outline file stands in.

## Issues found
- interview-me is interactive and one-question-at-a-time, and ends by stopping and offering to save under docs/intent. Fixed with a `how` (max 4 questions, write priorities.md directly, no hand-off).
- offer-comparison-analyzer has its own default weights and shows a made-up example calculation; first pass mixed them in and the weighted sums were miscalculated. Fixed: `how` says use priorities.md weights, show calculations, never invent figures. Also it gives a recommendation; the autopilot leaves that to the council step.
- The skill assumes equity and US-style benefits (401k, HSA); fine for a person with plain pay and days off, but non-US readers must skip those lines.
- council wants helper agents and persists notes elsewhere; fixed with a `how` (four voices in one pass, nothing saved outside the folder).
- Vague pay wording ("up to 10%") had to be counted at zero; the autopilot now asks to ask the company.
- Options with unknown value (company shares) are left out of totals; stated in the file.

## Autopilot changes made
Added `how` on steps 1-4, a checkpoint after priorities and after the council, optional deadline and situation inputs, fallbacks (pdf for the memo, andreessen for a blunter second opinion).
