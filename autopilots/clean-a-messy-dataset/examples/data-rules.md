# Data quality rules

File: orders.csv, 11 data rows. SHA-256: 18a025b2ca12c38adcac73d41d75a7b2efe1e9f27a14915e23bce28c45da6e2b

| Rule | Must be true | Fails today | What happens |
|---|---|---|---|
| R1 | No two rows are identical | 1 | drop the later copy |
| R2 | customer_email is present and shaped like name@domain | 3 | flag, keep the row, do not guess |
| R3 | customer_email is lower case with no outer spaces | 1 | change |
| R4 | order_date is a real date written YYYY-MM-DD (slashes are day first) | 2 | convert slash dates, flag impossible ones |
| R5 | country is one of IN, US, GB | 6 | map known spellings |
| R6 | quantity is a whole number above 0 | 1 | flag (could be a return) |
| R7 | unit_price is present and above 0 | 1 | flag, never fill |

Approved (example): "yes, but keep the flagged rows".
