# RUN-NOTES: messy-spreadsheet-to-report

Ran all 4 steps on an invented 12-row coffee shop CSV. Cleaning and totals were really computed with plain Python (clean_sales.py, output in clean-run-output.txt). pandas and openpyxl are not installed here.

## Issues
- pandas-pro assumes pandas is available and is code-oriented. Used the same logic with the csv module; autopilot `how` says "use pandas if present, otherwise plain Python", and to write no code files in the output folder.
- Needed a human look before cleaning: an ambiguous date (03/02/2026) and what to do with dropped rows. Added an audit step with a checkpoint before any change.
- pandas-pro has no report output; summary.xlsx and report.md are separate steps.
- xlsx skill needs openpyxl and LibreOffice recalculation; neither was available, so summary.xlsx is SIMULATED (outline file summary.xlsx.md).
- doc-coauthoring is interactive; `how` makes it write one pass and ask only for missing facts.
- Dropped rows must be shown in the report, otherwise totals look more certain than they are.

## Simulated
summary.xlsx (outline only). Everything else is real.

## Autopilot changes made
- Audit step (data-issues.md) first with checkpoint; clean step uses it as the rulebook.
- `how` on every step; report must list rows left out and say "draft, check before using".
