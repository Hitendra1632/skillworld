# Savings

Current bill: 155.20 US dollars a month (matches your 155.20). Prices read 2026-12-28: [pricing](https://platform.claude.com/docs/en/about-claude/pricing), [caching minimums](https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
Price per million tokens (input / output): Claude Sonnet 5.6 2 / 10, cache write 2.50, cache read 0.10; Claude Haiku 5.5 0.10 / 0.50 (prompts up to 100,000 tokens).

**Recommendation: apply `routing.diff` only, after the quality test.** Estimated saving 112.29 a month (72% of the bill), leaving about 42.91.

The two diffs are alternatives, not additions. Each is made against your current code. After trimming, the repeated instructions are about 26 tokens, below the 512-token minimum for caching on both models, so caching would save nothing. Do not add the two savings together.

## Estimated savings (nothing here has been measured)

Token sizes are estimates (characters divided by 4): repeated instructions 690 tokens before, 26 after. Saving = requests × tokens × price difference per million.

### routing.diff (steps are counted in order, so nothing is counted twice)

| Change | Sum (requests × tokens × price) | USD a month | Score before | Score after | Price source and date |
|---|---|---|---|---|---|
| Say the shop rules once, not 40 times | 55,000 × 664 × 2.00/1,000,000 | 73.04 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| Stop sending the text three extra times: summaries | 12,000 × 608 × 2.00/1,000,000 | 14.59 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| Stop sending the text three extra times: reply_drafts | 3,000 × 382 × 2.00/1,000,000 | 2.29 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| Stop sending the text three extra times: tagging | 40,000 × 158 × 2.00/1,000,000 | 12.64 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| Tagging to Haiku 5.5: input | 40,000 × 78 × (2.00 − 0.10)/1,000,000 | 5.93 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| Tagging to Haiku 5.5: output | 40,000 × 10 × (10.00 − 0.50)/1,000,000 | 3.80 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| **Total** | | **112.29** | not measured | not measured | |

### caching.diff (only if you do not use routing.diff)

| Case | Sum (requests × tokens × price) | USD a month | Score before | Score after | Price source and date |
|---|---|---|---|---|---|
| Ceiling: every request reads the cache, write cost ignored | 55,000 × 690 × (2.00 − 0.10)/1,000,000 | 72.11 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |
| 90% read, 10% write | 55,000 × 690 × (0.9 × 1.90 − 0.1 × 0.50)/1,000,000 | 63.00 | not measured | not measured | [pricing](https://platform.claude.com/docs/en/about-claude/pricing), 2026-12-28 |

The share of requests that hit the cache is [to confirm]: the cache lasts 5 minutes from last use, and your traffic pattern is not in the usage file. Rarely reused prompts can cost more, because writing costs 2.50 instead of 2.00.

## Measured savings

| Change | Measured saving |
|---|---|
| routing.diff | none: not measured (no model call made) |
| caching.diff | none: not measured (no model call made) |

## Quality and risks

No drop was observed because nothing was scored; a drop is possible. Test with `quality-baseline.md` first, above all tagging on the smaller model, and summaries and replies without the "History" text.

- [to confirm] "History" is only three copies of the current message in `app/llm.py`. If your real app puts actual past messages there, keep them; that part of the saving (29.52) then does not apply.
- [to confirm] Haiku 5.5 may count tokens or write output differently (for example thinking tokens). Check the usage numbers on a few real calls.
- The code only builds requests; it never sends them. `fallback_request` must be called by your sending code if the cheap model fails. It does not detect wrong tags.
- In both diffs the user id stays per request; in `caching.diff` it sits after the cache mark, so only the shared shop text is cached.
