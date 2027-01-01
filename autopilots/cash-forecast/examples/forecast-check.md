# Forecast check

Made-up example. Currency: EUR. Worked out by script from cash-lines.csv.

| week | starts | closing in the sheet | closing by code | same | if money comes 2 weeks late |
|---|---|---|---|---|---|
| 1 | 2027-01-04 | 6,940.00 | 6,940.00 | yes | 6,040.00 |
| 2 | 2027-01-11 | 7,220.00 | 7,220.00 | yes | 5,420.00 |
| 3 | 2027-01-18 | 10,940.00 | 10,940.00 | yes | 5,940.00 |
| 4 | 2027-01-25 | 9,610.00 | 9,610.00 | yes | 4,610.00 |
| 5 | 2027-02-01 | 10,230.00 | 10,230.00 | yes | 7,030.00 |
| 6 | 2027-02-08 | 8,650.00 | 8,650.00 | yes | 5,450.00 |
| 7 | 2027-02-15 | 8,930.00 | 8,930.00 | yes | 7,130.00 |
| 8 | 2027-02-22 | 7,600.00 | 7,600.00 | yes | 5,800.00 |
| 9 | 2027-03-01 | 6,820.00 | 6,820.00 | yes | 5,020.00 |
| 10 | 2027-03-08 | 7,340.00 | 7,340.00 | yes | 5,540.00 |
| 11 | 2027-03-15 | 7,620.00 | 7,620.00 | yes | 5,820.00 |
| 12 | 2027-03-22 | 6,290.00 | 6,290.00 | yes | 4,490.00 |
| 13 | 2027-03-29 | 5,510.00 | 5,510.00 | yes | 3,710.00 |

- First opening: 6,420.00. Bank balance given: 6,420.00 on 2027-01-04. Same: yes.
- 6,420.00 + in 16,300.00 less out 17,210.00 = 5,510.00. Last closing: 5,510.00. Same: yes.
- Lines: 39, each in one week (date matches week). Left out of the sums as "maybe": 1.
- Formulas in the Weeks sheet: 77 (51 for opening, in, out and closing; 13 week starts; 13 marks). Errors: 0. Checked by working out each formula text with a script; the file was not opened in Excel.
- Lowest week: week 13 (starts 2027-03-29), 5,510.00.
- Two weeks late: lowest week is week 13 (starts 2027-03-29), 3,710.00. 1,800.00 of income then falls after week 13.
- Weeks under 1,000.00: none. Two weeks late: none.
- This folder holds cash-forecast.csv (same formulas as text, lines below the weeks: 51 money formulas, 13 closings equal to the above). The Excel file was made too and is kept outside this folder.

(Made up for this example.)
