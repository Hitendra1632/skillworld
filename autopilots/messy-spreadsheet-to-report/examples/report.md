# Weekly sales report: 1 to 7 March 2026 (invented data)

**Draft based on the cleaned file; 4 of 12 rows were left out (see the end).**

## Answer
- **Top store:** North, 239.50 of 362.00 (about two thirds).
- **Top product:** Latte, 157.50, then Espresso 127.50 and Mocha 77.00.

| Store | Revenue |
|---|---|
| North | 239.50 |
| South | 122.50 |

## What to fix at the source
1. Use one date format in the sheet (YYYY-MM-DD).
2. Pick fixed lists for store and product names, so `latte` and `Latte ` are the same thing.
3. Do not type `$` into number cells.
4. Check the possible refund: North, Tea, 7 March, -3 units, -12.00. If it is a real refund, the true weekly total is lower by 12.00.
5. Two rows have missing numbers (South Mocha 3 March, units blank; South Tea 5 March, revenue blank). They are not in the totals above, so South may be under-counted.

## Rows left out
| Date | Store | Product | Why |
|---|---|---|---|
| 2026-03-03 | South | Mocha | units blank |
| 2026-03-04 | North | Espresso | exact duplicate of the row above it |
| 2026-03-05 | South | Tea | revenue blank (7 units) |
| 2026-03-07 | North | Tea | negative values |

Draft for the shop owner to check before using for decisions.
