# Fix notes

## Red (test first)
Added two tests to `test_splitter.py`:
- `test_shares_add_up_to_total_when_not_divisible` (1000 split 3 ways must sum to 1000)
- `test_remainder_spread_over_first_people` (1001 split 4 ways is `[251, 250, 250, 250]`)

Run before the fix (full output in `red-run.txt`): 5 tests, **2 failures** ("999 != 1000" and the 250/251 list). The 3 old tests still passed, so the new tests fail for the right reason.

## Green (smallest change)
In `splitter.py`, replaced the rounding with `divmod` and gave one extra cent to each of the first `remainder` people. No other file changed.

Run after the fix (`green-run.txt`): 5 tests, **OK**.

## Left alone
Nothing else was tidied. The function still rejects `people < 1`.
