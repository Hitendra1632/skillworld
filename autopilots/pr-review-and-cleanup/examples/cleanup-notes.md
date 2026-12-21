# Cleanup notes

Approved list: the Required boundary fix, and the optional simplification.

## 1. Tests before any change
`python3 -m unittest`: 3 tests OK (`tests-before.txt`).

## 2. Required fix, test first
- Added `test_item_exactly_at_threshold_is_flagged` (qty 5, threshold 5 -> flagged).
- Ran it against the old code: 1 failure, as expected (`tests-red.txt`).
- Changed `<` to `<=`.

## 3. Simplification (behaviour unchanged)
Replaced the three nested `if`s and the list scan with one generator and `dict.fromkeys(...)`. Same results for every existing test; first-seen order kept.

## 4. Tests after
`python3 -m unittest`: 4 tests OK (`tests-after.txt`).

## Not changed
Docstring placement, naming. No unrelated files touched.
