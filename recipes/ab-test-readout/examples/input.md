# Input (invented example)

**hypothesis:** "Changing the checkout button from 'Continue' to 'Pay now' will raise the share of visitors who buy."
**results (EXAMPLE numbers, invented):**
| Variant | Visitors | Purchases | Average order value |
|---|---|---|---|
| A (Continue) | 4,800 | 288 | 41.20 |
| B (Pay now) | 4,800 | 336 | 40.90 |
**test_plan:** "Planned 4,000 visitors per variant, run 14 days, decide at the end. Primary metric: purchase rate. Guardrail: average order value must not drop by more than 5%." Ran 14 days; results were looked at on day 5 and day 9 as well.
