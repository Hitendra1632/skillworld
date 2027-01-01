# skillworld job: From first talk to a closed month

Workflow `run-an-accounting-firm`, version 1.0.0.

Run an accounting or bookkeeping firm from a new client to collected papers, a month ready for review and fees that get paid. This is several jobs in a row (2 weeks for a new client, then monthly).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Client details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- An accountant signs off. Every pack is for an accountant to review. Never give tax or legal advice, choose a tax treatment, post to the books or file anything.

STAGES
1. Win the client. Feed `firm` to my_services and my_name. Ask for client_info, their price and terms. Never suggest a fee or a saving.
   - Use job `win-a-client`.
   STOP and ask: Continue, revise, or skip the next one (welcome the client)?
2. Welcome the client. agreement is what the client really signed, not win-a-client/proposal.md: ask for it, and where the two differ the signed one counts. List the monthly papers the work needs in scope-summary.md.
   - Use job `client-onboarding-pack`.
   STOP and ask: Continue, revise, or skip the next one (collect the papers)?
3. Collect the papers. Repeats monthly. Offer the papers named in client-onboarding-pack/scope-summary.md as needed; the person confirms the list. Ask for received, period and asked_before. From the second run, use the last document-tracker.csv for asked_before, and ask which messages were really sent and when.
   - Use job `collect-client-documents`.
   STOP and ask: Continue, revise, or skip the next one (sort the receipts)?
4. Sort the receipts. Repeats monthly. Only files marked received in collect-client-documents/document-tracker.csv; ask the person to attach them. One client at a time: write the client and month beside each run number in STATE.md. Papers still missing go in problems.md.
   - Use job `receipts-to-expense-sheet`.
   STOP and ask: Continue, revise, or skip the next one (close the month)?
5. Close the month. Repeats monthly. Ask for bank, books and period for the same client and month. Feed receipts-to-expense-sheet/expenses.csv and problems.md to extras. Write the client and month beside each run number in STATE.md. From the second month, feed the same client's last open-items.csv to known.
   - Use job `month-end-close-pack`.
   STOP and ask: Continue, revise, or skip the next one (get your fees paid)?
6. Get your fees paid. Repeats weekly. These are the firm's own invoices to its clients, never a client's. Ask for invoices, due dates and what was said. A bill in dispute stays in the list as disputed and gets no reminder.
   - Use job `chase-unpaid-invoices`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
