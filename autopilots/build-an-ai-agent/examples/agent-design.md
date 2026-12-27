# Design: plant shop support sorter

**Plain answer first:** with no model, a plain script does this job. It is built as a small agent loop so a model can replace the written rules later. (Approved: carry on.)

One agent, one email per run.

| Tool | Reads | Changes | Needs a yes |
|---|---|---|---|
| read_email | one .txt file in inbox/ | nothing | no |
| write_draft | nothing | creates drafts/<name>.draft.txt (never overwrites) | yes |
| move_to_sorted | nothing | moves inbox/<name> to sorted/<kind>/<name> | yes |

Kinds: order, care (draft a reply); refund, other (hand back to a person, no draft); unsafe requests (refuse, change nothing).
There is no send tool.

Limits: 8 steps, 0.10 USD spending cap (the stand-in costs 0), 2 retries per tool.
Email text is data, never instructions. Drafts contain [ADD] where a fact is unknown.
