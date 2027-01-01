# Forecast check

Made-up example. Currency: EUR. Worked out by script from cash-lines.csv.

| week | starts | closing in the sheet | closing by code | same | if money comes 2 weeks late |
|---|---|---|---|---|---|
| 1 | 2027-01-05 | 7,290.00 | 7,290.00 | yes | 3,990.00 |
| 2 | 2027-01-12 | 11,083.80 | 11,083.80 | yes | 2,703.80 |
| 3 | 2027-01-19 | 14,953.80 | 14,953.80 | yes | 5,173.80 |
| 4 | 2027-01-26 | 11,823.80 | 11,823.80 | yes | -976.20 |
| 5 | 2027-02-02 | 12,393.80 | 12,393.80 | yes | 993.80 |
| 6 | 2027-02-09 | 11,253.80 | 11,253.80 | yes | 4,653.80 |
| 7 | 2027-02-16 | 13,583.80 | 13,583.80 | yes | 6,983.80 |
| 8 | 2027-02-23 | 5,653.80 | 5,653.80 | yes | -946.20 |
| 9 | 2027-03-02 | 6,223.80 | 6,223.80 | yes | -376.20 |
| 10 | 2027-03-09 | 8,383.80 | 8,383.80 | yes | 1,783.80 |
| 11 | 2027-03-16 | 10,713.80 | 10,713.80 | yes | 4,113.80 |
| 12 | 2027-03-23 | 2,783.80 | 2,783.80 | yes | -3,816.20 |
| 13 | 2027-03-30 | 5,253.80 | 5,253.80 | yes | -1,346.20 |

- First opening: 6,240.00. Bank balance given: 6,240.00 on 2027-01-05. Same: yes.
- 6,240.00 + in 50,880.00 less out 51,866.20 = 5,253.80. Last closing: 5,253.80. Same: yes.
- Lines: 57, each in one week (date matches week). Left out of the sums as "maybe": 2.
- Formulas in the Weeks sheet: 77 (51 for opening, in, out and closing; 13 week starts; 13 marks). Errors: 0. Checked by working out each formula text with a script; the file was not opened in Excel.
- Lowest week: week 12 (starts 2027-03-23), 2,783.80.
- Two weeks late: lowest week is week 12 (starts 2027-03-23), -3,816.20. 6,600.00 of income then falls after week 13.
- Weeks under 3,000.00: 12. Two weeks late: 2, 4, 5, 8, 9, 10, 12, 13.

(Made up for this example.)
