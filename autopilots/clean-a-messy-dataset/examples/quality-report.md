# Quality report (example)

Rows in: 11. Rows dropped: 1. Rows out: 10. Produced by `python3 check.py`.

| Rule | Fails before | Fails after | Result | source_row still failing |
|---|---|---|---|---|
| R1 no identical rows | 1 | 0 | PASS | |
| R2 email present and well formed | 3 | 2 | FAIL | 4, 8 |
| R3 email lower case, no outer spaces | 1 | 0 | PASS | |
| R4 real date, YYYY-MM-DD | 2 | 1 | FAIL | 9 |
| R5 country is IN, US or GB | 6 | 0 | PASS | |
| R6 quantity above 0 | 1 | 1 | FAIL | 5 |
| R7 price present and above 0 | 1 | 1 | FAIL | 6 |

The failures were flagged and kept, as approved. Nothing was filled in. Before totalling sales, decide what to do with rows 5 (possible return), 6 (no price) and 9 (impossible date).
