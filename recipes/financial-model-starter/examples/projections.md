# 12-month projections (EXAMPLE numbers; from model.py, output in model-run.txt)

| Case | Customers, month 12 | Monthly revenue, month 12 | Cash, month 12 | Cash runs out |
|---|---|---|---|---|
| Conservative | 60 | 2,700 | -12,768 | month 10 |
| Base | 105 | 5,153 | -5,817 | month 11 |
| Optimistic | 165 | 8,596 | 4,255 | not within 12 months |

## Base case, by month (customers, revenue, costs, cash at end)
M1 8 / 392 / 7,519 / 52,873. M3 24 / 1,189 / 7,737 / 39,487. M6 50 / 2,428 / 8,089 / 21,609. M9 76 / 3,741 / 8,479 / 6,459. M12 105 / 5,153 / 8,915 / -5,817.

**Reading it:** costs stay near 7,500 to 9,000 a month while revenue grows slowly, so even the base case spends 12 months in loss and runs out of cash around month 11. Only the optimistic case ends with money left, and only just.
**Checks:** customers rise every month; no negative revenue; cash change each month equals revenue minus costs.
