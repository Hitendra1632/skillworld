The binary clean-data.xlsx was not generated: openpyxl is not importable in this environment. Equivalent tidy data is in clean-data.csv.

# Step 1 (xlsx skill) - cleaning log
Following the skill's "clean messy data" guidance (tidy header, consistent types, no junk rows):
- Region text trimmed and title-cased (" north" -> "North", "SOUTH" -> "South").
- Dropped the repeated row for order S1033 (exact duplicate).
- Dropped S1021 (revenue missing; not guessed).
- 60 rows in, 58 rows out. Columns: order_id, date (ISO), region, product, qty, revenue_usd.
- Intended workbook: sheet "Data" (frozen header, number format $#,##0.00), sheet "Cleaning log".
