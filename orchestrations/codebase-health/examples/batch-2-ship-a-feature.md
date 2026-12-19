# Batch 2: db injection (gate answer "another" taken once)
- tests first: logs/batch2-red.log (1 failure + 1 error: quote breaks SQL, injection returns rows), fix = parameterised queries, secret read from env, bare except removed. logs/batch2-green.log: 8 tests OK total.
- Behaviour change (intended): find_user no longer returns None on SQL errors; it returns [].
- Not done: config.py bare except (batch 3, left in backlog).
Code: messy-project/shop/db.py, tests/test_db.py
