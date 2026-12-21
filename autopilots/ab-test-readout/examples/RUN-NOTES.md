# RUN-NOTES: ab-test-readout

Ran all 3 steps with invented numbers (marked EXAMPLE). The statistics were really computed with plain Python (ab_numbers.py, output in numbers-run.txt); pandas and scipy are not installed.

## Issues
- ab-testing is mostly about setting up tests; only its "Analyzing Results" part is used. `how` says to follow the analysis checklist and not design a new test or ask setup questions.
- It asks for product-marketing context files; none exist, so the `how` says to skip that.
- pandas-pro is overkill for 2 numbers per variant but handles a raw CSV of visits. `how` says: with a summary table, calculate directly; use pandas only for a raw file; show the formulas; do not invent numbers.
- Peeking (looking at results on day 5 and 9) is a realistic trap; the interpretation step records it.
- doc-coauthoring is interactive; `how` makes it one pass.

## Simulated
Nothing; numbers are invented but the calculation is real.

## Autopilot changes made
- Interpretation step is a checkpoint (decision framing needs approval).
- `how` on all steps; one-pager ends with a "Draft for the analyst to review" line.
