# Code and tests, run 2: the three safety fixes
This was a small fix run: only the code, its tests and this page were made. The other files of a full feature run (spec, plan, review, change description, checklist) were not.
- Red run: 13 of 13 tests failed, 5 of them new. The 8 older ones failed too because the app is now started with a password.
- Green run: 13 of 13 tests pass.
- Run them again: `cd <your folder>/tidychair-app && python3 -m unittest`

| Request | Before | After, no login | After, with login |
|---|---|---|---|
| Open the page | 200 | 401 | 200 |
| Form sent from another site | 303, saved | 401 | 403 |
| 20,000 bytes | 400, all read | 401 | 413 |

The app does not start if TIDYCHAIR_PASSWORD is empty.
The first try of this table asked the wrong program: another one already used that port (404, 501, 501). It was asked again on a free port.
## Changed files
- `cd <your folder>/tidychair-app && diff -u <your folder>/run-a-software-startup/ship-a-feature-2/originals/app.py app.py`
- `cd <your folder>/tidychair-app && diff -u <your folder>/run-a-software-startup/ship-a-feature-2/originals/test_app.py test_app.py`
## What works today
Log in with one shared password; type in a name, time and phone for tomorrow; see the list in time order with a text to copy for each; the list is kept after a restart.
Added in the go-live stage: a health address and simple logs; 15 of 15 tests pass.
Not there: ticking off, changing or deleting an appointment, sending texts, more than one login.
