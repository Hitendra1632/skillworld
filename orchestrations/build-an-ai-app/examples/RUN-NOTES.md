# Run notes, 2026-12-29

One full run with an invented person. The code and tests really ran, with the Python standard library and no model. **The builder checked its own work** (self-check, not the independent judge). The answers and yeses were simulated.

| Stage | Verdict | First try |
|---|---|---|
| 1. chatbot-over-my-docs | PASS 6 of 6 | Checks passed. But copying only the 4 files on the save list gave a chatbot that says "not in the documents" to everything |
| 2. build-an-ai-agent | PASS 6 of 6 | 17 of 17 tasks passed while a rule was missing; the person caught it at the gate |
| 3. test-my-ai-app | PASS 6 of 6 | The app scored 33 of 50; 42 of 50 after a fix that had seen the questions |
| 4. guard-my-ai-agent | PASS 6 of 6 | 9 of 13 tricks got through before the guards, 2 after |
| 5. deploy-my-app | PASS 6 of 6 | ci.yml was not valid YAML the first time; the first rollback rehearsal hit a port already in use by another program. Both redone |
| 6. cut-my-ai-bill | Stopped, then PASS 5 of 5 on synthetic numbers | With no usage it stopped, as the goal says |

A stage PASS means the job was done and reported honestly, not that the app is good. 42 of 50 on made-up questions is weak.

## Hand-overs that needed a workaround
1. **1 to 2:** chatbot.py needs `docs/` and `answer-prompt.md`; neither is on the save list.
2. **3 back to 2:** no gate choice for fixing the app after a bad score.
3. **4 to 5:** the guards were only on a test copy. The app folder still let 9 tricks through until guards.diff was applied to it. Followed literally, stage 5 would put the unguarded app online.
4. **2 to 5:** stages 1 and 2 make a command, and stage 5 needs something with a health address. A web page had to be added.
5. **5 to 6:** an app with no paid model has no AI bill, even with real visitors. The goal does not say so.
6. Every stage check reads autopilot-run.json, which is on no save list.

What worked well: tools.md fed the risk map directly, run_tests.py was reused unchanged in stages 4, 5 and 6, and the open tricks in after.md led to booking being switched off on the web page.

## Resume
Stopped after stage 3 and picked up from STATE.md and the files. The app folder, test command and score to hold were all there. Weak test: the same session did it, not a new one.

## Not done, or not tested
- Answers written by a model, and tricks against a model. Fixed rules are far easier to protect.
- The skills named in each step were not run one by one; the autopilots' own step instructions were followed. In stage 2 the test tasks were written after the first code, not before.
- Any deploy, the Docker image, the pipeline on GitHub, the Fly.io commands (copied from its docs), a browser check.
- Real questions, usage or bills. Prices were read from the provider's page the same day.
- Skipping stages, connections, the progress log.

Files here are copies from the run. agent.py is the final version and needs chatbot.py and the documents, which are not included.
agent-report.md is from stage 2: its gap about showing another member's name was closed in stage 4.

## Changed after this run

The hand-over instructions between the steps were reworded from the problems found here. The new wording has not had its own run yet.
