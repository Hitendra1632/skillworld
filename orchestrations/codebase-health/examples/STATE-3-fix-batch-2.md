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
- fix-batch gate after batch 1: another
- (batch 2 done, gate pending)

## Files produced
- batch-2-ship-a-feature.md, shop/db.py, tests/test_db.py, logs/batch2-*.log

## Next step
Ask: Another batch, or on to CI and docs?

## Rhythm (repeating stages only)
(not set; ask first, never create a schedule without a yes)
