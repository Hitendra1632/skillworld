# Feature ranking (RICE)

All scores are guesses except where noted. Reach is orders per quarter (EXAMPLE, from 20,000 weekly orders and a guessed small share). The script `rice_prioritizer.py` was really run on rice-input.csv.

| Rank (script) | Feature | RICE score | Effort |
|---|---|---|---|
| 1 | Confirmation message | 4000 | extra small |
| 2 | Show cutoff time and full-day messages | 2000 | extra small |
| 3 (tie) | Choose a new slot and move order | 1280 | medium |
| 3 (tie) | Warehouse capacity count | 1280 | medium |
| 5 | Support agent view of moved orders | 50 | small |
| 6 | Move-count dashboard | 16.7 | small |

## What the numbers miss
- The confirmation message is worthless without the move itself. Features 1 to 4 depend on each other, so read the first four as one block.
- The script counts effort as person-months. Its total (18) is far above the 3 person-months the team has (2 engineers, 6 weeks). The effort sizes are too big or the scope must shrink.

## Plain-English plan
**Build first:** move order + warehouse capacity count + confirmation + cutoff message (the smallest working version).
**Later:** support agent view.
**Not now:** move-count dashboard (a simple weekly query is enough).

**Assumption most likely to change the order:** how many support calls are really reschedules. If it is low, the whole project is lower priority than shown.
