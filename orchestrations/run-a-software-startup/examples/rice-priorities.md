# What to build first
Reach = how many hairdressers it touches; impact = how much it helps; confidence = how sure we are; effort = person-weeks. Each of the first three is 1 (low) to 3 (high). For example, 3 x 2 x 2 / 0.5 = 24.
There are fewer than 5 features. Reach is equal everywhere, so effort decides much of the order.

| rank | feature | story no. | reach | impact | confidence | effort | score | depends on |
|---|---|---|---|---|---|---|---|---|
| 1 | Tomorrow's list with reminder texts (includes: saving) | 1, 2 | 3 | 3 | 3 | 0.4 | 67.5 | - |
| 2 | Tick off who has been texted | 3 | 3 | 2 | 2 | 0.2 | 60 | 1 |
| 3 | Change a wrong time (nice to have) | 4 | 3 | 2 | 2 | 0.3 | 40 | 1 |

Effort figures: my guess; check with your engineers.
Confidence 3 for row 1: "6 still gave me the list on day 3".
Build first is 0.6 person-weeks, about 24 hours. Two evenings a week for 4 weeks, at a guessed 3 hours each, is also 24 hours. It looks like it fits if these guesses hold, with nothing to spare.

## Build first
- Tomorrow's list with reminder texts
- Tick off who has been texted (leave this one out if time runs short)
## Later
- Change a wrong time
## Not now
- The app sends the texts itself: ruled out, because each text would cost money
