# Test numbers (all numbers are EXAMPLE data from input.md)

| | A (Continue) | B (Pay now) |
|---|---|---|
| Visitors | 4,800 | 4,800 |
| Purchases | 288 | 336 |
| Purchase rate | 6.00% | 7.00% |

- **Difference:** +1.00 percentage points (relative +16.7%).
- **Two-proportion z-test:** z = 1.99, p = 0.047.
- **95% confidence interval for the difference:** +0.01 to +1.99 percentage points.
- **Guardrail, average order value:** 41.20 vs 40.90, a drop of 0.7% (limit was 5%). Not tested for significance.
- **Sample size:** 4,800 per variant, above the planned 4,000.

Method: plain Python (normal approximation), run in ab_numbers.py; output in numbers-run.txt.
Caution: the interval starts almost at zero.
