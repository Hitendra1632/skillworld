Made up for a test run: the people, businesses, reviews and numbers are invented.

# Is the ad file right?
File: meta-ads-feb.csv, 4 weekly rows and 1 total row. Dates: 1 to 28 February 2027. Currency: GBP.
Columns found: campaign, start, end, cost, impressions (times shown), link clicks, results (booking requests).
Missing columns: conversion value

| Campaign | Cost GBP | Times shown | Clicks | Booking requests | Cost per request GBP | Return |
|---|---|---|---|---|---|---|
| Winter service | 189.55 | 16580 | 197 | 9 | 21.06 | no real value data |
| Spring ready | 198.45 | 18250 | 293 | 15 | 13.23 | no real value data |
| **All rows added up** | **388.00** | 34830 | 490 | **24** | **16.17** | no real value data |

## Problem: the file's own Total row does not match its rows
| | Rows added up | Total row in the file | Difference |
|---|---|---|---|
| Cost GBP | 388.00 | 412.00 | 24.00 |
| Booking requests | 24 | 27 | 3 |
| Times shown | 34830 | 34830 | 0 |
| Clicks | 490 | 490 | 0 |

This matters. By the rows, the target (25 requests, 16 GBP each or less) was missed and the 400 GBP limit was kept. By the Total row, the target was met (15.26 GBP each) and the limit was passed by 12.00 GBP. The file does not say which is right. **Everything after this uses the rows.** Nadia will look in Ads Manager.
