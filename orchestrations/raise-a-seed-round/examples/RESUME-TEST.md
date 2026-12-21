# RESUME-TEST: new session, no chat memory
Rule 1: `./raise-a-seed-round/STATE.md` exists -> read first. Reading STATE-2-story.md (stands in for STATE.md):

> "Welcome back. You're at stage 3 of 5 (Investor deck). Done: model and metrics (numbers gate passed after one fix), investor story draft. Still open: three [NEED] items in story.md. Reminder: everything here is a draft for an accountant or lawyer to review. Continue to the deck?"

Person: "Yes." -> conductor loads autopilot data-to-board-deck, uses model.csv, metrics.md, story.md from disk. Works. Gap: STATE does not record the fictional/real status of figures or the list of open [NEED] items except in prose.
