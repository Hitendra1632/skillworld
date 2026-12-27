# Model switching

Autopilot steps are labelled `fast`, `standard` or `deep` (`model_tier`), and `needs` says if a step must see images or hold a lot of text. Model names are only in [`models.json`](../models.json).

## Which apps can switch (checked 2026-12-26)

| App | Switching mid-job | Tested here | Where it says so |
|---|---|---|---|
| Claude Code | Documented | 2026-12-26 | [source](https://code.claude.com/docs/en/sub-agents) |
| Codex | Documented | Not tested | [source](https://learn.chatgpt.com/docs/agent-configuration/subagents) |
| Gemini CLI | Only through pre-made helper files | Not tested | [source](https://geminicli.com/docs/core/subagents/) |
| Claude app | Nothing found | Not tested | [source](https://code.claude.com/docs/en/skills) |
| ChatGPT app | Nothing found | Not tested | [source](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) |
| Gemini app | Nothing found | Not tested | [source](https://support.google.com/gemini/answer/17094296) |

Where an app cannot switch, the job runs on the model you are using and still finishes.

## What the test showed

On 2026-12-26 an agent in Claude Code followed `receipts-to-expense-sheet` with made-up receipts. It asked for a fast model for two steps and a standard one for the others; the run logs
show those steps were served by two different Claude models. The independent check passed 6 of 6.

On 2026-12-27 a second run of the same autopilot had two extra checks built to fail. The fast `sort` step was retried once, one level up, and then passed. The check that needed an image only the
person can supply was not retried, and the run ended as FAIL, as it should.

Not shown by those runs: a second provider and a `deep` step. The rules for these are tested with made-up providers in `tests/test_models.py`.
The rules are written instructions that the AI follows, so a different AI may follow them less exactly.

## Finding the best level

`python3 scripts/model_bench.py <autopilot>` prints an estimated cost and stops; `--yes` runs it. It has not been run, so no level here comes from measured results,
and no autopilot is marked "tested on". Levels were assigned by hand from each step's goal.

## Levels worth a second look

- `ab-test-readout/numbers`: statistics; wrong maths would mislead
- `audit-my-ads/read`: vision only if a screenshot is supplied
- `chase-unpaid-invoices/list`: extraction, but money balances
- `choose-between-job-offers/compare`: weighted pay comparison could be deep
- `cut-my-cloud-bill/terraform`: infrastructure diff could be deep
- `cut-my-cloud-bill/kubernetes`: infrastructure diff could be deep
- `deploy-my-app/rollback`: rollback commands could be deep
- `dispute-a-bill/next`: may involve court or appeal dates
- `edit-talking-head-video/export-youtube`: fixed export command, fast assumed safe
- `idea-to-explainer-video/captions`: caption splitting has timing rules
- `idea-to-short-video/captions`: caption splitting has timing rules
- `launch-video/plan`: long_context depends on project size
- `pricing-page/plan`: first price choice, financial
- `review-the-literature/write`: synthesis could be standard
- `validate-an-idea/demand`: demand and risk judgement
- `validate-an-idea/pricing`: pricing advice could be deep
- `video-to-written-content/clean`: transcript cleanup could be fast
- `weekly-business-report/table`: simple table, but wrong numbers propagate
- `win-a-client/pricing`: pricing advice could be deep
- `win-a-client/word`: fast assumes docx conversion is routine
