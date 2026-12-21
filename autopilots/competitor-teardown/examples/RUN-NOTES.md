# RUN-NOTES: competitor-teardown

All 4 steps run on an invented product and invented competitors. No web access; every competitor fact is "from the founder" and marked [to confirm].

## Issues found
- competitor-profiling expects live scraping (Firecrawl / DataForSEO) and saves raw data to a `competitor-profiles/raw/...` folder tree. Without those, `how` forces one combined file and "not observed" wording.
- competitive-intel is a whole tracking system (cadence, hiring, funding). Only the feature gap table and strengths list were used; `how` limits it. It needs code execution per its card but nothing here ran code.
- competitive-landscape is long on frameworks (Five Forces, Blue Ocean). `how` keeps it to a map and 3 options.
- sales-enablement is a very big skill (decks, playbooks). `how` limits it to a battle card, and says every claim must be defensible.
- Handoffs worked: profiles -> gaps -> map -> battlecard.

## Simulated
Nothing binary. The map is a text sketch.

## autopilot.json changes already made
`how` on all 4 steps; fallbacks for the first three; profiles is a checkpoint so wrong facts get corrected before they spread.
