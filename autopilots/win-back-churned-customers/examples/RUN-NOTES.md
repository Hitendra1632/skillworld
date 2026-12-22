# RUN-NOTES: win-back-churned-customers

A made-up example, written by hand following the steps. It is not a recorded run: no skill was installed and run as a conductor, no connection was used and no judge ran.

## Tested with a script on these files
- outputs-exist: pass.
- list-from-data: pass (12 rows; ids and dates match billing-export.csv and fall in range).
- segments-add-up: pass (6 + 3 + 3 = 12, three 'Why' lines).
- one-draft-per-segment: pass (3 drafts, bodies 65, 53 and 51 words, each with a stop line).
- offers-within-limits: pass (the only offer in the emails is one free month).
- nothing-sent: first line checked; no send tool was called.

## Not testable here
Stripe, PostHog, Google Analytics and Gmail need real accounts.
