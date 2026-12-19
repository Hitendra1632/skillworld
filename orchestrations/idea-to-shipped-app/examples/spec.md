# Spec: pantry (output of idea-refine + to-spec)
NOTE: to-spec says "publish to the project issue tracker, apply ready-for-agent label". No tracker here, so saved as file only.
## Problem Statement
Mira throws away food because she forgets expiry dates.
## Solution
A CLI: `pantry add NAME YYYY-MM-DD`, `pantry list`, `pantry expiring --days N`.
## User Stories
1. As a home cook, I want to add an item with an expiry date, so that I can track it.
2. As a home cook, I want the list sorted by expiry, so that I see the urgent items first.
3. As a home cook, I want to see items expiring within N days (and already expired), so that I cook them first.
4. As a home cook, I want data kept between runs, so that I add things once.
5. As a home cook, I want empty names rejected, so that the list stays clean.
## Implementation Decisions
- One deep module `Store` (add, list, expiring) behind a thin CLI. JSON file storage.
## Testing Decisions
- One seam: the Store interface (plus CLI main() for output). Test behaviour only; unittest.
## Out of Scope
Quantities, categories, notifications, sync, GUI.
## Idea one-pager (idea-refine, condensed)
Recommended: expiry-first CLI. Assumption: Mira runs it weekly. Not doing: barcode scanning.
