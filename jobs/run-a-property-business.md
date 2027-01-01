# skillworld job: From a new tenant to a calm month

Workflow `run-a-property-business`, version 1.0.0.

Run a property business: answer people who want a place, get repairs sorted, keep track of rent and leases, and read the month on one page. This is several jobs in a row (First week, then weekly and monthly).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Tenant details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- Safety and law. Gas, fire, flooding or anyone in danger: tell the person to call the emergency services before anything else. No legal threats, eviction advice or choice of tenant.

STAGES
1. Answer people who want a place. Repeats weekly. Feed `places` to business, with real rents and dates. Ask for enquiries. Group by what they ask for, budget and date only, and say that in lead-scores.csv; never by family, origin, religion, health or income type. Give everyone the same facts and the same questions. The person chooses.
   - Use job `answer-new-leads`.
   STOP and ask: Continue, revise, or skip the next one (get repairs sorted)?
2. Get repairs sorted. Repeats daily. Feed `places` to properties. Ask for requests, today and contractors. From the second time, feed the last repair-log.csv to open_repairs.
   - Use job `repair-request-to-fix`.
   STOP and ask: Continue, revise, or skip the next one (check rent and leases)?
3. Check rent and leases. Repeats monthly. Ask for tenancies, payments and today. Repairs open more than 14 days in repair-request-to-fix/repair-log.csv go to agreed as 'repair open', so the person talks to that tenant first.
   - Use job `rent-and-renewals`.
   STOP and ask: Continue, revise, or skip the next one (sort the costs)?
4. Sort the costs. Repeats monthly. Ask for the real bills; a repair in repair-log.csv or an agreed price is not a cost yet. Use the place as the category the person gives.
   - Use job `receipts-to-expense-sheet`.
   STOP and ask: Continue, revise, or skip the next one (read the month)?
5. Read the month. Repeats monthly. Feed totals from rent-check.csv and expenses.csv, and counts of open repairs from repair-log.csv, each with its file and dates. 'Not seen' rent is not called lost. No tenant names or initials.
   - Use job `weekly-business-report`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
