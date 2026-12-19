## Summary

```text
restock_alerts(items, threshold)
  keep items with a count AND qty <= threshold
  list each name once, in first-seen order
```

## Evidence

- **Before:** boundary test `test_item_exactly_at_threshold_is_flagged` fails (qty 5, threshold 5 returned `[]`).
  **After:** 4 of 4 tests pass.

## Merge Danger

**Door:** two-way (a pure function with no stored data; revert is one commit).

**Blast Radius:** more alerts. Items exactly at the threshold now appear, so the owner may see a few extra rows on the first day.
