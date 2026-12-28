# How the booking agent did

**No model was used. A stand-in follows written rules, so this score only shows that the rules match these tasks, not how a model would do.**

Score: 18 of 18. Missed: none. (4 of the 18 must be handed back to a person; 1 can never finish.) All names and bookings are made up.

## What happened on the way
The first version scored 17 of 17 but did not know the "4 hours in one day in total" rule in rooms.md, and no task tested it. The person noticed at the review. Task t18 was added first (17 of 18), then the rule (18 of 18).

## What the limits did
- Step limit (14): t17 searches a fully booked room and stopped at step 14. Nothing was booked.
- Spending limit (0): never reached; there are no paid calls.
- Tries (2 per tool): not needed in these tasks.

## Known gaps
- Dates must look like 2027-01-12 and names must start with a capital letter.
- Anyone can type any member's name: the agent does not check who is asking.
- "That time is taken by ..." shows another member's name.
- Questions go through the chatbot, so its miss e15 (laser cutter) is still a miss here.

Run one request: `python3 agent.py "Book the Oak room for Sam on 2027-01-12 from 10:00 to 12:00"`. Run the tasks: `python3 run_tasks.py`.
