# Stop losing money to no-shows and late cancellations

Get fair booking rules, reminder messages, a way to fill empty slots and a simple sheet to see whether no-shows drop.

**For:** freelancer · **Time:** 30 min · **Needs:** nothing: describe how you take bookings; you send every message yourself

## Steps

1. **xlsx** (anthropics): See how big the problem is.
2. **doc-coauthoring** (anthropics): Agree fair rules for booking and cancelling.
3. **copywriting** (coreyhaines31): Write the messages you will send.
4. **copywriting** (coreyhaines31): Fill slots that open at short notice.
5. **xlsx** (anthropics): Make a sheet to see whether it works.
6. **doc-coauthoring** (anthropics): Set up reminders with what you already use.
7. **doc-coauthoring** (anthropics): Tell you what to do and when.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `no-invented-numbers`: Every rate, price and count in booking-picture.md comes from the person's words or bookings, and estimates are labelled 'your estimate'. Check it by: Trace each number to the inputs or the listed rows.
- `rules-match-messages`: Notice periods, fees and deposits in messages.md and fill-gaps.md are the same as in booking-rules.md. Check it by: Find each notice period, fee and deposit (digits or words) from messages.md and fill-gaps.md in booking-rules.md; ignore reminder timing and slot-hold time.
- `messages-short`: Each message in messages.md is under 60 words. Check it by: Count the words of each message.
- `tracker-columns`: bookings-tracker.csv starts with date, time, client_initials, service, confirmed, reminded, outcome, deposit, note. Check it by: Run head -n 1 bookings-tracker.csv.
- `next-clear`: next-steps.md has headings What happens now, Today, Every day and Every month. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the cut-no-shows autopilot. I will tell you how my appointments work.
