# Ads audit

**SAMPLE DATA. The export and answers are made up for this example.**

Source: sample-export.csv, November 1 to 30, 2026, USD. Nothing was paused, changed or spent.

**Profit:** no profit judgement was made. Your margin answer ("maybe half-ish, depends on the product") is not a figure to calculate with. What can be said without it: a return below 1.00 means the recorded order value was less than the ad cost, before product costs. This looks at recorded orders only, not repeat purchases.

**Target:** you don't know what you would pay for a customer, so no campaign is judged against a target.

## Failed checks

FAIL | Return of 1.00 or more | Generic | spend 5,400.00 | 18 conversions, value 1,500.00, return 0.28, cost per conversion 300.00 against an average order of 83.33
FAIL | Return of 1.00 or more | PMax | spend 3,900.00 | 40 conversions, value 2,900.00, return 0.74, cost per conversion 97.50 against an average order of 72.50
FAIL | Spend with no conversions | Competitor | spend 1,200.00 | 300 clicks at 4.00 each, 0 conversions

On Competitor: this is enough data to act on. Zero orders in 300 clicks suggests the true conversion rate is below about 1.0% (95% confidence). Even to match the non-Brand average of 181.03 per order, which is itself poor, a 4.00 click would need a 2.21% conversion rate. Late-arriving conversions could still change this.

## The campaign that hides the rest

Brand spent 450.00 (4.1% of cost) and recorded 5,400.00 of value (55.1% of all value), a return of 12.00. Brand campaigns mostly reach people already looking for you, so some of those orders might have happened without the ad. Without Brand, the other three spent 10,500.00 for 4,400.00 of value: return 0.42, cost per conversion 181.03. Judge the account on that, not on 0.89.

## All checks

| Check | Result | Why |
|---|---|---|
| Brand is in its own campaign | Pass | A separate Brand campaign exists. Whether brand searches also reach Generic or PMax is not known. |
| PMax has enough conversions to learn from (about 30 to 50 a month) | Pass | 40 in the month. |
| Return of 1.00 or more | Fail | Generic, PMax. |
| Spend with no conversions | Fail | Competitor. |
| Conversion tracking | Unknown | The file does not show how orders are counted. |
| Cost against a target | Unknown | No target given. |
| Bidding strategy | Unknown | Not in the export. |
| Search term coverage | Unknown | No search terms report. |
| Ad copy | Unknown | No ad-level data. |
| Quality Score | Unknown | Not in the export. |
| Landing pages | Unknown | Not in the export. |
| Customer list and audiences | Unknown | Not in the export. |
| Product feed and Merchant Center | Unknown | Not in the export. |
| Demand Gen checks | Not applicable | No Demand Gen campaign in the export. |

Only 4 of 13 applicable checks (31%) could be verified, so there is no account health score.

No negative keywords are suggested: no search terms report was supplied.

## Facts

- Total cost 10,950.00, 118 conversions, value 9,800.00, return 0.89 (export, November 1 to 30, 2026).
- Generic, PMax and Competitor together spent 10,500.00 (95.9% of cost) and each returned less than 1.00.
- Competitor had 300 clicks and no conversions.

## Hypotheses

- Brand's return overstates what advertising adds (likely, not tested).
- PMax may be getting some of its orders from people searching your name, which would make it weaker than 0.74 suggests (low confidence).
- Generic clicks may be landing on a page that does not match the search (low confidence; no page or search data seen).

## Missing data

- Margin as a figure: needed to say whether any campaign makes a profit.
- Maximum cost per customer: needed to set targets.
- Search terms report: MISSING.
- Conversion settings, bidding settings, ad-level and landing page results: MISSING.
- Earlier months and recent account changes: MISSING. One month may not be typical.
