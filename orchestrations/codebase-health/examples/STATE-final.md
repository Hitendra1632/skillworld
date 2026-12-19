# STATE: Codebase health programme

- **Workflow:** codebase-health (version 1.0.0)
- **Started:** 2026-12-20 (EXAMPLE run)
- **Current stage:** monthly-report (stage 5 of 5)
- **Status:** finished

## What the person told us
- project_path: ./messy-project
- pain: prices wrong sometimes; scared of the database code; no tests

## Stages
- [x] map: Map and audit
- [x] backlog: Risk-ranked backlog
- [x] fix-batch: Fix one batch
- [x] ci-and-docs: CI and docs
- [x] monthly-report: Every month: health report (repeats monthly)

## Decisions made at gates
- Start: yes
- backlog gate: revise once, then approve
- fix-batch gate: another, then done

## Files produced
all files in examples/; messy-project has 8 passing tests

## Next step
Done. Batch 3 (config.load) is the next task next month.

## Rhythm (repeating stages only)
Manual: say 'run my codebase-health loop'. No schedule created.
