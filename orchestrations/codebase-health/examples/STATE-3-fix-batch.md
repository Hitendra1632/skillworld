# STATE: Codebase health programme

- **Workflow:** codebase-health (version 1.0.0)
- **Started:** 2026-12-20 (EXAMPLE run)
- **Current stage:** fix-batch (stage 3 of 5)
- **Status:** waiting at a gate

## What the person told us
- project_path: ./messy-project
- pain: prices wrong sometimes; scared of the database code; no tests

## Stages
- [x] map: Map and audit
- [x] backlog: Risk-ranked backlog
- [ ] fix-batch: Fix one batch
- [ ] ci-and-docs: CI and docs
- [ ] monthly-report: Every month: health report (repeats monthly)

## Decisions made at gates
- Start: yes
- backlog gate: revise once, then approve
- (batch 1 done, gate pending)

## Files produced
- batch-1-ship-a-feature.md, messy-project/shop/pricing.py, tests/test_pricing.py, logs/batch1-*.log

## Next step
Ask: Another batch, or on to CI and docs?

## Rhythm (repeating stages only)
(not set; ask first, never create a schedule without a yes)
