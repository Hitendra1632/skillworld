# skillworld job: From a call to a paid job

Workflow `run-a-home-services-business`, version 1.0.0.

Run a plumbing, electrical, cleaning or repair business from being found nearby to answered calls, clear quotes, ready job days and paid bills. This is several jobs in a row (First week, then every day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Customer details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- Safety. Never write a safety instruction or say work is allowed: use the person's own rules, or say who should check. Gas, fire, sparks or flooding: tell the owner at once to ring the customer, who should call the emergency line first.

STAGES
1. Be found nearby. Feed `trade` to business and place. Ask for facts. Claim no licence, certificate, insurance or years unless the person names it: which one, in whose name, what number or date.
   - Use job `get-found-locally`.
   STOP and ask: Continue, revise, or skip the next one (answer new calls)?
2. Answer new calls. Repeats daily. Feed get-found-locally/business-facts.md to business. Ask for enquiries. Read every message for danger before step 1, tell the person at once, and draft no reply to those. List jobs that want a price, with their words, for the next stage.
   - Use job `answer-new-leads`.
   STOP and ask: Continue, revise, or skip the next one (price the job)?
3. Price the job. Repeats for each new one. One job at a time, from answer-new-leads/enquiries.csv plus notes and photos from the visit. Every price comes from the person's own price list; unclear photos become questions.
   - Use job `quote-a-job`.
   STOP and ask: Continue, revise, or skip the next one (get ready for the job)?
4. Get ready for the job. Repeats for each new one. quote is quote-a-job/quote.md only if the customer said yes: ask how and when. Use the quote.md from this customer's own run. A yes to something different is 'Not agreed yet' until its price is agreed too. Ask for address, contact and time again.
   - Use job `job-day-pack`.
   STOP and ask: Continue, revise, or skip the next one (get paid)?
5. Get paid. Repeats weekly. Ask which jobs are really finished and billed; a quote or job sheet is not proof. Use the sum on the bill. A customer who is unhappy with the work is not chased: list them for the person.
   - Use job `chase-unpaid-invoices`.
   STOP and ask: Continue, revise, or skip the next one (learn from reviews)?
6. Learn from reviews. Repeats monthly. Ask for reviews. Feed get-found-locally/business-facts.md to facts. can_offer: only what the person allows. Never ask for good reviews only.
   - Use job `reviews-to-fixes`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
