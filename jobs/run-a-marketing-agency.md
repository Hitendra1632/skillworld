# skillworld job: From cold prospect to paid client

Workflow `run-a-marketing-agency`, version 1.0.0.

Run a marketing agency from the first cold message to a signed client, good work, an honest report, a paid invoice and a case study. This is several jobs in a row (First client in about 6 weeks, then monthly).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Customer and client details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.

STAGES
1. Find clients. Feed `agency` to what_you_sell. Ask for ideal_customer, proof and sender_name. The person sends.
   - Use job `prospect-list-to-first-meetings`.
   STOP and ask: Continue, revise, or skip the next one (win one client)?
2. Win one client. Feed what the client said (ask for notes; prospects.csv is not their words) to client_info, `agency` to my_services.
   - Use job `win-a-client`.
   STOP and ask: Continue, revise, or skip the next one (welcome them)?
3. Welcome them. Ask what was signed: feed that to agreement, not proposal.md as it stood. Not signed: pause.
   - Use job `client-onboarding-pack`.
   STOP and ask: Continue, revise, or skip the next one (set the client's look)?
4. Set the client's look. For the client, not the agency. Feed scope-summary.md and their answers to business_description. They have a brand: use it and skip. Working rules only: promise no brand kit unless agreed.
   - Use job `brand-kit`.
   STOP and ask: Continue, revise, or skip the next one (make a week of content)?
5. Make a week of content. Repeats weekly. Only if in scope-summary.md. Use brand-guide.md for wording; ask for topic and the client's own facts. Newsletter not agreed: mark it 'do not send'.
   - Use job `content-week`.
   STOP and ask: Continue, revise, or skip the next one (write the ads)?
6. Write the ads. Only if in scope. Feed the client's offer and brand-guide.md. Ask how a result is counted and for real customer words; none: say so.
   - Use job `ad-creative-set`.
   STOP and ask: Continue, revise, or skip the next one (check the ads)?
7. Check the ads. Repeats monthly. Needs a real export after ads have run; else pause. goal: the target in scope-summary.md.
   - Use job `audit-my-ads`.
   STOP and ask: Continue, revise, or skip the next one (report to the client)?
8. Report to the client. Repeats monthly. Feed the same exports, data-check.md problems and scope-summary.md targets. what_you_did: what really went out; ask.
   - Use job `client-results-report`.
   STOP and ask: Continue, revise, or skip the next one (get paid)?
9. Get paid. Repeats weekly. Ask for invoices; amounts and terms as signed, not from pricing.md. Missed work in report-draft.md may explain a short payment: ask first.
   - Use job `chase-unpaid-invoices`.
   STOP and ask: Continue, revise, or skip the next one (tell their story)?
10. Tell their story. Needs a real client conversation and permission. extra_facts: figures from numbers.csv the client agrees to publish.
   - Use job `case-study-from-transcript`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
