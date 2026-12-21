# RUN-NOTES: financial-model-starter

Ran all 4 steps with an invented business. Numbers are EXAMPLE and were really calculated in plain Python (model.py, output in model-run.txt). financial-model.xlsx is SIMULATED (outline only; no spreadsheet tools in this run).

## Issues
- startup-financial-modeling is built for 3-5 year investor models; for a first model it is too big. `how` limits the first pass to 12 months, three cases, and a short assumptions table. Its benchmarks (growth targets, gross margin ranges) must not be presented as facts about the person's business.
- Its detailed steps live in references/details.md; the `how` keeps the conductor from loading everything.
- startup-metrics-framework has benchmarks for stages; used only for the unit-economics formulas (LTV, cost to win). No benchmark numbers copied.
- Missing inputs are likely (founder pay, tax). They are listed as gaps rather than guessed.
- xlsx skill requires formulas (not typed numbers) and recalculation; tool missing, so simulated.
- This is a draft for an accountant or adviser to review; it says so in the first prompt and the final file.

## Simulated
financial-model.xlsx (outline). Everything else real.

## Autopilot changes made
- Checkpoint on assumptions.md (the numbers matter more than the maths).
- Reordered: assumptions, projections, metrics, workbook.
- `how` on every step; metrics.md ends with questions for a professional and a not-financial-advice line.
