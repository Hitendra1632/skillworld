SIMULATED: no spreadsheet library available in this run, so this is an outline of summary.xlsx instead of the real file.

# summary.xlsx (outline)

Sheet "Cleaned data" (8 rows): date, store, product, units, revenue. Input cells in blue font.
Sheet "By store": Store | Revenue (formula `=SUMIFS(Cleaned!E:E, Cleaned!B:B, A2)`)
  North 239.50 (EXAMPLE values from the cleaned file) | South 122.50
Sheet "By product": Latte 157.50 | Espresso 127.50 | Mocha 77.00
Sheet "Left out": the 4 dropped rows with the reason for each.
Total row: `=SUM(...)` = 362.00. Recalculation script must report 0 formula errors.
Assumption note on the sheet: dates like 03/02/2026 were read as month/day.
