# RUN-NOTES: raise-a-seed-round (conductor played by an agent, fictional founder)
All output is a DRAFT for a qualified professional (accountant, lawyer) to review; numbers are EXAMPLE only.

## Result
Completed all 5 stages with the `fix` (numbers) and `change` (deck) branches, a resume test, and the repeating stage run once with no schedule. Nothing sent, shared or spent. Deliverables are CSV/markdown stand-ins: no model.xlsx, no .pptx, no PDF.

## Broken or weak handoffs
1. `deck`: autopilot data-to-board-deck expects a `data_file` and a `question` and is built for reporting existing data. The conductor never says to pass model.xlsx as data_file, metrics.md and story.md, or the question. An investor deck needs problem, market, team and ask slides, which the autopilot does not make; I added them by hand from story.md.
2. `deck`: autopilot writes into `./data-to-board-deck-output/`, conductor expects `./raise-a-seed-round/deck`. Same for investor-update autopilot (`./investor-update-output/`). Conductor never says to copy.
3. `numbers`: startup-financial-modeling is a guide (components and formulas), not a generator; with no xlsx tool the model was a CSV. The autopilot-level fallback for xlsx exists, the stage-level one does not. startup-metrics-framework is a reference sheet; the autopilot says so, the stage does not.
4. `story` -> product-marketing writes `.agents/product-marketing.md` (a context doc, not an investor narrative); copywriting is for web page copy. Neither is aimed at a fundraising narrative; handoff to `deck` is only story.md.
5. `data-room`: `pdf` has no clear job (nothing to read, merge or fill); doc-coauthoring is interactive (three stages and reader testing) and had to be run in one pass. draft-nda needs counterparty details the conductor does not collect; investors are unknown at this point. No gate: the stage ends with legal drafts but only rule 4 stops it.
6. `investor-updates` repeating stage sits after the data room, but a real update is monthly after investors exist; the first run duplicates the deck numbers. Its figures input (revenue split, churn, burn, S&M, margin) differs from the conductor's optional `numbers` ("revenue, costs, users").
7. STATE.md has no field for open [NEED] items or "figures are example/unaudited".

## Skills that did not fit
pandas-pro (pandas not installed, ran by hand), xlsx / pptx / pdf (cannot build binary files here), doc-coauthoring (interactive), product-marketing (wrong output type), pdf (no job).

## Simulated
Everything numeric is a made-up input; metrics were computed by hand from skill formulas; deck, update and data room are outlines. Market size, team, customer evidence left as [NEED], nothing invented.

## Suggested edits to orchestration.json
1. stage `deck`: add `"goal": "Pass model.xlsx, metrics.md and story.md to the autopilot; question: 'Show a seed investor why this company deserves the raise.' Add Problem, Market, Team and Ask slides from story.md. Copy results to ./raise-a-seed-round/deck."`
2. stage `story`: keep `product-marketing` but set goal "Use only for positioning context" (do not swap in a skill not verified in the final set); replace `copywriting` goal with "Write a one-page investor narrative (problem, traction, honest risks, market [NEED if unsourced], ask)."
3. stage `data-room`: drop `pdf`; add gate `{"ask":"Has a lawyer reviewed these drafts?","options":{"yes":"investor-updates","no":"data-room"}}`; set doc-coauthoring goal "One pass, skip interactive stages and reader testing"; draft-nda goal "Use placeholders for the investor; do not send".
4. stage `numbers`: add goal "Skills are guides, not calculators: build the model yourself and say if xlsx cannot be made; save CSV."
5. inputs: make `numbers` ask match the investor-update autopilot's `figures` (revenue split, customers, cash and burn, S&M spend, gross margin).

---
Note (added by the maintainer): this example was run on the first version of the workflow. The fixes proposed above were applied afterwards (folders per stage, file-only goals, sequential stages, new gates); the example files were not re-run.
