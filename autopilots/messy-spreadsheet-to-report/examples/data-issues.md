# Data issues found in messy-sales.csv (nothing changed yet)

12 data rows, 5 columns.

| # | Issue | Rows | Proposed fix |
|---|---|---|---|
| 1 | Three date styles: `2026-03-01`, `03/02/2026`, `March 7 2026` | 3 | Convert all to YYYY-MM-DD. `03/02/2026` is read as month/day (2 March) because every other date is in March; **please confirm**. |
| 2 | Store and product names differ in case and trailing spaces (`south`, `latte`, `Mocha `) | 4 | Trim spaces, capitalise first letters. |
| 3 | Revenue has `$` signs and is sometimes blank | 11, 1 | Remove `$`, read as number. Blank stays blank. |
| 4 | Exact duplicate row (2026-03-04, North, Espresso, 20, $50) | 1 | Keep one copy. |
| 5 | Missing units (Mocha, South, 03-03, revenue $0.00) | 1 | Leave out of totals; list it. |
| 6 | Missing revenue (Tea, South, 03-05, 7 units) | 1 | Leave out of totals; list it. Revenue cannot be guessed. |
| 7 | Negative units and revenue (Tea, North, 03-07, -3, -$12.00) | 1 | Looks like a refund or typo. Leave out of totals; list it. |

**Effect:** 8 of 12 rows stay in the totals. Dropped rows are listed in the report so nothing disappears quietly.

**Please approve these choices (especially #1 and #5-#7) before the data is cleaned.**
