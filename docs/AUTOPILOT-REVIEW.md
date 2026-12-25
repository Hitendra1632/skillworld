# The autopilot review cycle

Run it by asking Claude Code: "run the autopilot review cycle" (uses `docs/autopilot-review.workflow.js`;
set ROOT and TMP at the top to the current checkout and a scratch folder first).

1. **Automated checks:** `python3 scripts/autopilot_audit.py --out data/autopilots_audit.json` has 0 ERRORs.
2. **Role-play, then a second checker:** every autopilot is walked through as a confused, non-technical user,
   fixed, and then re-checked by a different agent.
3. **Real run:** run at least 3 autopilots end to end on real input, judged by an agent that did not write the fix.
   Rotate them; reading instructions does not find thin results.
4. **First-time-user walk:** website, install, start, finish.
5. **Rebuild and test:** the pipeline in CLAUDE.md, then every `tests/test_*.py`.
6. **Record:** dates in `data/autopilots_reviewed.json`; anything not fixed is listed for a person.

A defect is: the person gets stuck or misled; something invented is stated as true; a file is wrong, missing or
cut off; a check cannot be met; the result is far thinner than the card promises; it is too hard to use.

No review proves there are no mistakes. Real users' failure reports (issues labelled `autopilot-failure`)
are still the final check.
