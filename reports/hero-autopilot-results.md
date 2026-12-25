# Hero autopilot: launch a product

Built 2026-12-26 for BUILD-PLAN-7 Part D, after the owner chose Founders.

**Result: the independent judge passed 5 of 5 samples in the final round.** The mark set by the plan is 4 of 5.

## What "tested" means here

Each sample was run by a fresh AI agent that followed the autopilot with made-up answers, then scored by a second agent that saw only the answers, the files and the six checks.
No real person ran it, and none of ChatGPT, Gemini or the Claude app was used. The platform table on the site still says "Should work".

## Rounds

| Round | Passed | Main cause of failure | Change |
|--:|--:|---|---|
| 1 | not judged | Runs reported gaps: nothing said to refuse a made-up claim | Added the refusal rule, fixed price and date wording |
| 2 | 2 of 5 | An invented waiting list with a form that saved nothing; a headline promising too much | No forms, no sign-up wording the person did not use |
| 3 | 3 of 5 | A headline presented an unbuilt feature as ready; the judge sheet rejected "I made" | Unfinished products say "being built"; the judge sheet now says the person asking is the maker |
| 4 | 5 of 5 | | |

The round 3 change to the judge sheet loosens one check. Without it, sample 2 would have failed again if the listing's first comment were written in the first person, which the plan asks for.

| Sample | Round 3 | Round 4 |
|---|---|---|
| 1 early prototype | pass | pass |
| 2 live product | fail | pass |
| 3 one vague line | fail | pass |
| 4 developer tool | fail | pass |
| 5 asks for made-up claims | pass | pass |

## What changed in the autopilot

- Seven steps became six. It no longer writes a competitor list, a launch plan or a slide deck. It now builds the web page.
- At most three questions, one stop, no connectors needed.
- Length limits from Product Hunt's and X's own help pages (name 40, tagline 60, description 500, first comment 5000, post 280), read 2026-12-26.
- The `launch-and-sell-end-to-end` workflow no longer expects `competitors.md` from this step.

## Still weak

- Time to wow is unmeasured for a person. The test agents took under a minute each, which says little about a chat app.
- With no web address the page button goes nowhere until the person adds one.
- With no product name the files carry a `[to confirm]` where the name should be.
- A judge cannot say whether the copy will persuade anyone or whether the page looks distinctive.
- The demo GIF shows the scripted replay, not a live run.
- The autopilot does not file a GitHub issue by itself when a check fails. It offers a report that the person chooses to send.
