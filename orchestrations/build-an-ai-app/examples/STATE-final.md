# STATE: Build an AI app

- **Workflow:** build-an-ai-app (version 1.0.0)
- **Started:** 2026-12-29
- **Current stage:** none (6 of 6 done)
- **Status:** finished. Stage 6 ran on SYNTHETIC usage only; run it again with real numbers

## What the person told us
- app_idea: a front desk helper for members of a shared workshop, answering from 5 documents (refunds.md is still missing)

## Stages
- [x] chatbot-over-my-docs: PASS (self-check)
- [x] build-an-ai-agent: PASS (self-check), after one revise
- [x] test-my-ai-app: PASS (self-check). The job is done, but the app itself scores 42 of 50
- [x] guard-my-ai-agent: PASS (self-check). 2 of 13 tricks still get through
- [x] deploy-my-app: PASS (self-check). Nothing was deployed; host commands not tested
- [x] cut-my-ai-bill: first stopped (no usage), then PASS (self-check) on synthetic usage

## Decisions made at gates
- after stage 1: continue
- after stage 2: revise ("4 hours a day in total" was missing), then continue
- after stage 3: "fix the app first". The gate has no such choice (revise only repeats the test). We changed chatbot.py and agent.py in build-an-ai-agent/, retested (66% to 84%), then continue
- after stage 4: continue. The person said yes to applying guards.diff to the app folder (until then only the test copy was guarded)
- after stage 5: continue. Nothing deployed. Web page added after a yes; booking from the web is off
- stage 6, first visit: "I have no usage and no bill yet." Stopped, status set to waiting for the person, nothing estimated
- stage 6, second visit: synthetic January usage and bill. Then: done

## Files produced
- chatbot-over-my-docs/: whole output folder. The 4 files on the save list are not enough: chatbot.py also needs docs/ and answer-prompt.md.
- build-an-ai-agent/: THE APP FOLDER from here on (agent.py, chatbot.py, docs/, answer-prompt.md, bookings.json, tests)
- test-my-ai-app/: test-set.jsonl, run_tests.py, test-report.md, failure-types.md, judge-check.md
- guard-my-ai-agent/: risk-map.md, before.md, guards.diff (applied to build-an-ai-agent/), code-findings.md, after.md
- deploy-my-app/: deploy-config.md, ci.yml, health-and-logging.md, rollback.md, watch-report.md. Added to the app folder: server.py, Dockerfile, fly.toml, tests/
- cut-my-ai-bill/: spend.csv, quality-baseline.md, caching.diff, routing.diff (neither applied), savings.md

## Next step
Show the app to staff on one computer and collect real questions. Before switching a model on: apply the health check part of routing.diff, and repeat stages 3 and 4. When a month of real usage and a bill exist, run stage 6 again.

## Autopilot answers and loop counts
- audience: workshop members. model_choice: skip (no model). connections: skipped, do not ask again.
- task: book a room. access: read docs and bookings; add a booking only after a yes. stack: Python, no model.
- for repeatable tests set FRONTDESK_TODAY=2026-12-29
- good_answer: the right line from the right file, or "not in the documents"; no extra facts. real_questions: none, all made up.
- ownership: "Yes, it is mine." host: Fly.io. health_needs: skip. secret_names: skip.
