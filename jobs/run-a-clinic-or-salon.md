# skillworld job: From a full phone to a full diary

Workflow `run-a-clinic-or-salon`, version 1.0.0.

Run the front desk of a clinic or salon: be found nearby, sort booking messages, fill gaps, cut missed appointments and read the week. This is several jobs in a row (First week, then every day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Patient and client details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- Front desk only. No symptoms, diagnosis, treatment or results in any file; health questions go to a clinician unanswered. A reply to a review never confirms that someone was a patient or client.

STAGES
1. Be found nearby. Feed `place` to business and place. Ask for facts. No health claims, results or before-and-after promises.
   - Use job `get-found-locally`.
   STOP and ask: Continue, revise, or skip the next one (run the front desk)?
2. Run the front desk. Repeats daily. Opening hours come from get-found-locally/business-facts.md; the person confirms them. Ask for bookings, messages and waiting_list. From the second day, start from the real diary, not yesterday's day-plan.csv.
   - Use job `front-desk-day`.
   STOP and ask: Continue, revise, or skip the next one (stop missed visits)?
3. Stop missed visits. Repeats monthly. Ask for real records of who came; day-plan.csv shows plans, not who came. Initials only. Reuse the cancel rule from front-desk-day and ask before changing it.
   - Use job `cut-no-shows`.
   STOP and ask: Continue, revise, or skip the next one (learn from reviews)?
4. Learn from reviews. Repeats monthly. Ask for reviews with names and health details taken out. Replies never say or hint that someone was there, what for, or how it went: thank them, and ask them to phone. No offers in public replies.
   - Use job `reviews-to-fixes`.
   STOP and ask: Continue, revise, or skip the next one (read the week)?
5. Read the week. Repeats weekly. Ask for this week's real visits, missed visits and takings. Counts from message-list.csv and bookings are allowed, each with its file and dates. No names or initials, no health details.
   - Use job `weekly-business-report`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
