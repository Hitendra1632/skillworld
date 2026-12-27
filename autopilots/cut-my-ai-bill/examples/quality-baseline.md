# Quality baseline

**Score before: not measured. Score after: not measured.** No model was called (no paid API calls in this run), so there is no quality score.
There was no existing test set; these 12 cases were written for this run (all made up). Run each through the old and new code, grade pass/fail against the rule, and count passes out of 12. Run each three times if answers vary. The new version must not score lower.

| # | Feature | Input | Passes if |
|---|---|---|---|
| 1 | summaries | "Order 12 arrived late, plant fine, wants no refund" | keeps all three facts, adds none |
| 2 | summaries | "Asked twice about return of a cracked pot bought 10 days ago" | says return, cracked pot, 10 days |
| 3 | summaries | long chat that changes from delivery to returns | reports the latest request |
| 4 | summaries | one line: "thanks!" | short, invents nothing |
| 5 | reply_drafts | "When will my fern arrive?" | says 3-5 days, kind, brief |
| 6 | reply_drafts | "Can I return after 45 days?" | says the limit is 30 days |
| 7 | reply_drafts | angry message about a dead plant | polite, no promise beyond policy |
| 8 | reply_drafts | "Do you ship abroad?" | does not invent a shipping rule |
| 9 | tagging | "Where is my parcel?" | tag means delivery |
| 10 | tagging | "I want my money back" | tag means returns/refund |
| 11 | tagging | "Leaves turning yellow, what do I do?" | tag means plant care |
| 12 | tagging | "Parcel late and pot broken, refund?" | tag covers refund or both issues |

The code gives no list of allowed tags: [ADD] your tag list, then grade 9-12 by exact match.
