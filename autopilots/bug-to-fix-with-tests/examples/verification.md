# Verification

| Claim | Command | Result |
|---|---|---|
| Bug reproduced | `python3 -m unittest` before fix | 2 failures (red-run.txt) |
| Fix works | `python3 -m unittest` after fix | 5 tests OK (green-run.txt) |
| Test is real (fails without the fix) | the red run above is the same tests against the old code | yes |
| Original symptom gone | `split_bill(1000, 3)` | `[334, 333, 333]`, sums to 1000 |
| Nothing else broke | all 3 older tests | still pass |

**Not checked:** the app screen itself (not in this folder), and negative totals (not part of the bug report).
**Ready to commit:** yes, after you read the diff.
