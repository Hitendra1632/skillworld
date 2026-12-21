# Root cause: split_bill loses cents

**Symptom:** `split_bill(1000, 3)` returns `[333, 333, 333]`, which adds up to 999 cents instead of 1000.

## Reproduced
- `split_bill(1200, 4)` -> `[300, 300, 300, 300]` (correct, divides evenly).
- `split_bill(1000, 3)` -> total 999 (wrong).
- `split_bill(1001, 4)` -> `[250, 250, 250, 250]` = 1000 (wrong, loses 1 cent).

## Evidence trail
1. Error is a wrong value, not a crash, so I read `splitter.py` (8 lines).
2. The only arithmetic is `round(total_cents / people)` followed by `[share] * people`.
3. Every person gets the same rounded share, so the total is only right when `total_cents` divides evenly. Python rounds halves to even, so `split_bill(1002, 4)` (250.5 each) also gave 4 x 250 = 1000, losing 2 cents.

## Root cause
The code rounds one share and repeats it. It never checks that the shares add up to the total, so the remainder is dropped (or invented) on any bill that does not divide evenly.

## Proposed fix (not applied yet)
Use `divmod`, and give one extra cent to the first `remainder` people. Add two regression tests: total is preserved, and remainder goes to the first people.

**Please approve this cause before the fix is written.**
