# Launch checklist and rollback plan: taskbox `--json`

Scaled to the change: a tiny CLI flag, no server, DB or UI. Sections of the skill that do not apply are marked N/A rather than invented.

## Pre-launch
- [x] All tests pass (7/7, whole suite)
- [ ] Review follow-ups logged as issues (error format under `--json`; non-UTF-8 stdout; test temp-file cleanup)
- [x] No secrets, no new dependencies
- [x] Default output unchanged (test-pinned)
- [ ] README / `--help` text: `--help` updated (tested); README mention TODO (no README in example project)
- [ ] Changelog entry: "Added `--json` to `taskbox list`" TODO
- N/A: migrations, DNS/SSL, CDN, accessibility, Core Web Vitals, rate limiting

## Rollout
- Ship in the next release; no feature flag needed (opt-in flag by nature, additive, default path untouched).
- Smoke test after release: `taskbox list --file sample.json --json | python3 -m json.tool` succeeds; text mode output unchanged.

## Monitor
- No telemetry in a CLI. Watch issue tracker for "--json" bug reports for one release cycle; the likely ones are the known follow-ups above.

## Rollback
- Trigger: any report that default text output changed, or crashes unrelated to `--json`.
- Action: revert the merge commit (two-way door) and cut a patch release; users can pin the previous version.
- Time to roll back: one revert plus one release.

## Success criteria
- Scripts can parse `--json` with `json.loads` on first try; zero regressions in text mode.
