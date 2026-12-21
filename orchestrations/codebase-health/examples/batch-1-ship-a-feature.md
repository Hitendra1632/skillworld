# Batch 1: pricing (autopilot ship-a-feature, adapted)
- spec/plan: 2 lines each (no new feature; fix + dedupe). The autopilot's "feature_request" input was filled with the backlog item.
- build: tests first: logs/batch1-red.log (1 failure: default list mutated), fix, logs/batch1-green.log (5 OK).
  Honest note: after the fix I edited one assertion (from `== []` to `assertIsNone`) because the fixed signature uses None; the behavioural tests were unchanged.
- simplify (code-simplification, only with green tests): extracted `_net`, removed duplicate; behaviour identical per tests.
- review: OK. PR text: SIMULATED, not opened. Launch checklist: N/A (library).
Code: messy-project/shop/pricing.py, tests/test_pricing.py
