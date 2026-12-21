# RUN-NOTES: big-purchase-decision

All 3 steps run with an invented buyer and fictional products; all prices EXAMPLE. options-matrix.xlsx was not built (no spreadsheet run); a labelled .md plan stands in.

## Issues found
- interview-me: interactive, ends by stopping the turn and offering docs/intent files. Fixed with a `how` (max 3 questions, write needs.md, no hand-off).
- Separate weights for price and electricity overlapped with a "total cost over 8 years" sheet, which would count cost twice. Fixed: needs.md has one total-cost weight and the `how` says count cost once.
- A hand-added weighted total was wrong at first (7.90 instead of 7.75); this is why the xlsx skill needs formulas and a recalculation check, now in the `how`.
- A hard rule (delivery within 2 weeks) must filter options before scoring, otherwise a high-scoring but impossible option wins. Added: needs.md deal-breakers are applied first; the matrix marks failed options out.
- xlsx assumes finance-style models; here only a small two-sheet workbook is needed. Told it to keep it small.
- council is described for software decisions; it works on a shopping choice but the Skeptic's "do you need this" question was the most useful voice.
- No web access: prices come only from the pasted options; the autopilot says so and warns to check prices before paying.

## Autopilot changes made
`how` on all steps (hard filters first, single cost count, formulas, legend), checkpoints after needs and after the council, fallbacks (brainstorming, andreessen).
