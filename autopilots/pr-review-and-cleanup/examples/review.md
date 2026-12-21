## Review: SHOP-12 low-stock alerts (invented example)

### Context
The change adds `restock_alerts(items, threshold)`. Ticket rule: alert at OR BELOW the threshold, once per name, skip items with no count.

### Critical
None.

### Required
- **Correctness, `stock.py` line 8:** `qty < threshold` misses items exactly at the threshold. A shop with threshold 5 and 5 pens left gets no alert. Ticket says "at or below". No test covers the boundary, which is why it slipped through. Fix: `<=` plus a test for qty == threshold.

### Suggestion
- **Readability:** three nested `if`s and a list scan for duplicates (`name not in alerts`). A condition plus `dict.fromkeys` says the same in two lines and keeps first-seen order. Optional, behaviour must stay identical.
- **Performance:** the duplicate check is slow on very long lists. Not a concern for a small shop.

### Nit
- Docstring is on the module, not the function. Fine.

### Checks
- [x] Tests pass today (3/3), but they do not cover the ticket's boundary.
- [x] No security concerns: no outside input is executed or stored.

### Verdict
**Request changes.** One Required fix, one optional simplification.

**Approve the fix list before cleanup starts.**
