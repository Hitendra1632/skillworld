# Where the money goes, and what cuts it

**Everything about usage here is SYNTHETIC (invented for a test).** The person had no usage yet, and the app runs without a model, so today its real AI bill is zero. This shows what would happen in a month with a model switched on.

Usage adds up to $123.57; the invented bill says $124.56 (0.8% apart).
**The finding: 98% of the money is the health check.** The host calls `/health` every 30 seconds and each call would ask the model a question.

Prices per million tokens, read 2026-12-29 at https://platform.claude.com/docs/en/about-claude/pricing: Claude Sonnet 5.6 $2 in, $10 out. Claude Haiku 5.5 $0.10 in, $0.50 out.

## Estimated savings (requests x tokens x price, in this order, nothing counted twice)

| Change | Sum | Saves a month |
|---|---|---|
| 1. Health check reads the documents without a model (routing.diff) | 89,280 x (225 in x $2 + 90 out x $10) / 1M | $120.53 |
| 2. Booking rules read word for word, no model (routing.diff) | 700 x (215 in x $2 + 90 out x $10) / 1M | $0.93 |
| 3. Easy questions go to Haiku 5.5, with the bigger model as fallback (routing.diff) | 653 x (222.1 in x $1.90 + 109.6 out x $9.50) / 1M | $0.96 |
| 4. Same question, same answer from memory (caching.diff), on what is left | 638 easy x (222.1 in x $0.10 + 109.6 out x $0.50) / 1M + 706 hard x (224.1 in x $2 + 109.3 out x $10) / 1M | $1.14 |

Change 4 is flattering: the invented log has only 28 different questions. Real members will repeat themselves far less.
Provider prompt caching is not used: a request here is about 220 tokens and the smallest that can be cached is 512 (https://platform.claude.com/docs/en/build-with-claude/prompt-caching, read 2026-12-29).

## Measured (calls counted with a stand-in provider, nothing sent)

| Model calls for | Before | caching.diff | routing.diff | Both |
|---|---|---|---|---|
| one health check | 1 | 1 | 0 | 0 |
| one booking | 5 | 4 | 0 | 0 |
| the month's 1,372 questions | 1,372 | 28 | 719 big + 653 small | 13 big + 15 small |

No money saving has been measured.

## Quality before and after

| Change | Quoting mode | With a model |
|---|---|---|
| caching.diff | 42 of 50, then 42 of 50 | not measured |
| routing.diff | 42 of 50, then 42 of 50 | not measured |
| both | 42 of 50, then 42 of 50 | not measured |

No drop in quoting mode, but that mode never calls a model, so it says nothing about Haiku's answers. Test change 3 with real calls before using it.

## Do first
Apply change 1 before switching any model on. Change 2 also matters for safety: a model could reword a rule and the booking check would misread it.
Neither diff has been applied to the app.
