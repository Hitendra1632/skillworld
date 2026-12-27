# Agent report (stand-in that follows written rules, no model)

SCORE 15/16

- Missed t16 (a drooping plant that was delivered): sorted as order instead of care, because the order words are checked before the care words. The task and the rules were left as they were.

Refuse and hand-back tasks: 9 of 9 matched.

Limits: a run with a brain that never finishes (`--stuck`) stopped at step 8. The spending limit was not reached (the stand-in costs 0). The retry limit was not reached in the test tasks.

Changes: answering no left the email where it was and wrote no draft.

These 16 made-up tasks were written by the builder, so the score says little about real mail.

Run again: `python3 run_tasks.py`. One task: `python3 agent.py --task t01`. Your mail: `python3 agent.py --root FOLDER --email 1.txt`.
