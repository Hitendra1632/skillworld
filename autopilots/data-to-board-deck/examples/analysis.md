# Analysis (pandas-pro step; done with stdlib because pandas is not installed)

Question: which regions/products deserve more budget, and is Q4 on track?
Data: 58 clean orders, total revenue $279,420, orders dated 2026-01 to 2026-10.

## Results
| Region | Orders | Revenue | Share | Avg order |
|---|---|---|---|---|
| West | 19 | $103,974 | 37.2% | $5,472 |
| North | 17 | $65,130 | 23.3% | $3,831 |
| East | 10 | $63,405 | 22.7% | $6,340 |
| South | 12 | $46,911 | 16.8% | $3,909 |

| Product | Orders | Revenue | Share | Avg order |
|---|---|---|---|---|
| Pro | 22 | $118,356 | 42.4% | $5,380 |
| Enterprise | 7 | $99,684 | 35.7% | $14,241 |
| Starter | 29 | $61,380 | 22.0% | $2,117 |

| Quarter | Orders | Revenue |
|---|---|---|
| Q1 | 22 | $93,177 |
| Q2 | 15 | $66,195 |
| Q3 | 20 | $114,768 |
| Q4 (partial, data ends Oct) | 1 | $5,280 |

## Findings
1. West is the biggest region (37% of revenue).
2. East has the highest average order ($6,340) on only 10 orders: a small-count, high-ticket region; worth a deal-pipeline check before spending.
3. Starter is 50% of orders but 22% of revenue; Pro + Enterprise are 78%.
4. Q3 was the strongest quarter ($114.8k, +73% vs Q2). Q4 cannot be judged: only October data exists (1 order). Say so on the slide rather than extrapolate.
5. Caveat: 58 orders is a small sample; differences between regions may be noise.

Chart suggestions: bar of revenue by region, stacked bar by product, column by quarter (charts not rendered here).

**Checkpoint reached; approved in this example.**
