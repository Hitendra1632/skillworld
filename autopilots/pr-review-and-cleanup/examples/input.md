# Input (invented example)

**change:** `examples/change.diff` (a new function in `examples/project/stock.py`; tests in `test_stock.py`).
**change_goal:** "Ticket SHOP-12 (invented): alert the owner about every item at or below the low-stock threshold, once per item name. Items with no count are skipped."
**project_location:** `examples/project/`, tests run with `python3 -m unittest`.

**Note:** `examples/project/stock.py` already holds the cleaned-up code and the 4th (boundary) test. The untouched change to review is `examples/change.diff`; treat the first 3 tests as the submitted ones and the boundary test as added during cleanup.
