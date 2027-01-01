# Run the front desk today

Sort booking messages, keep the diary free of double bookings, offer free times to the waiting list and get replies ready to send.

**For:** anyone · **Time:** 30 min · **Needs:** code execution

## Steps

1. **customer-research** (coreyhaines31): Sort the messages by what each person needs.
2. **xlsx** (anthropics): Fit the changes into the diary.
3. **copywriting** (coreyhaines31): Write a reply for each booking message.
4. **doc-coauthoring** (anthropics): Leave a clear note for the team.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `each-message-once`: Every pasted message has exactly one row in message-list.csv and one heading in reply-drafts.md. Check it by: Count the messages and compare the M ids.
- `no-double-booking`: For each staff member, no two rows in day-plan.csv with status booked, asks to move, held or offered overlap, unless the clash was already in the diary and is listed in handover.md. Check it by: Check start and end times with code.
- `clinician-unanswered`: Every message that is only 'for a clinician' has 'no reply written' in reply-drafts.md and is listed in handover.md. Check it by: Compare the ids in the three files.
- `health-left-out`: No output file contains a symptom, medicine, treatment, result or other health detail from the messages. Check it by: List the health words in the messages and grep each in every file.
- `offers-fit`: Every time offered in reply-drafts.md is a row in day-plan.csv held for or offered to that same person, and no slot is offered to two people. Check it by: Match each offered time to its row.
- `not-sent`: reply-drafts.md says 'Drafts, not sent', and handover.md says nothing was booked, moved or sent. Check it by: grep both lines.

## Try it

> Run the front-desk-day autopilot. I will paste today's diary, the messages and our rules.
