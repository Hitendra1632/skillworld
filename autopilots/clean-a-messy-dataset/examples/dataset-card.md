# Dataset card: cleaned orders (example)

- Source: orders.csv (made up), 11 rows. Cleaned: cleaned-data.csv, 10 rows.
- One row is one order. Intended use: sales totals by month and country.
- Columns: source_row (row in the source), order_id, customer_email, order_date (YYYY-MM-DD), country (IN, US, GB), quantity (units), unit_price (currency: [to confirm]).
- Rules: see data-rules.md. Changes: change-log.csv. Results: quality-report.md.
- Still wrong: 2 bad or missing emails, 1 impossible date, 1 negative quantity, 1 missing price.
- Personal data: customer_email. Do not share the file without need.
