# skillworld job: From cold call to a placed candidate

Workflow `run-a-recruitment-agency`, version 1.0.0.

Run a recruitment agency from finding client companies to a signed job, fair facts on each candidate, a clear introduction and a paid fee. This is several jobs in a row (3 to 6 weeks, then ongoing).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- People. Client and candidate details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- People decide on people. Never score, rank, recommend or reject a candidate, and never share one without their own yes for that client and job. No advice on employment law.

STAGES
1. Find client companies. Repeats weekly. Feed `agency` to what_you_sell. Ask for ideal_customer and sender_name. Companies only; never list job seekers.
   - Use job `prospect-list-to-first-meetings`.
   STOP and ask: Continue, revise, or skip the next one (win the client)?
2. Win the client. Feed a company that really answered, from prospect-list-to-first-meetings/prospects.csv, to client_info. Ask for fee and terms. Promise no number of candidates and no date.
   - Use job `win-a-client`.
   STOP and ask: Continue, revise, or skip the next one (write the job)?
3. Write the job. Repeats for each new one. The job is at the client, not at the agency: work, conditions and company come from the client. Ask for what was really agreed; win-a-client/proposal.md is only an offer. Skip applications: CVs go to the next stage.
   - Use job `hire-someone`.
   STOP and ask: Continue, revise, or skip the next one (lay out the facts)?
4. Lay out the facts. Repeats for each new one. Feed hire-someone/job-post.md to job, and the must-haves from role-scorecard.md to must_haves; leave its scores out. Ask for cvs. The person decides who goes forward.
   - Use job `shortlist-candidates`.
   STOP and ask: Continue, revise, or skip the next one (introduce the candidate)?
5. Introduce the candidate. Repeats for each new one. Only for a candidate the person chose in shortlist-candidates/review-sheet.md, one at a time. Ask for the CV again and for the candidate's own yes. role is must-haves.md plus the client and job title; ask if either is not written down. No yes yet: stop at consent-note.md, write 'waiting' in STATE.md and do not judge the stage.
   - Use job `candidate-pack`.
   STOP and ask: Continue, revise, or skip the next one (get your fee paid)?
6. Get your fee paid. Repeats weekly. Ask who really started work, when, and what the signed terms say about the fee. An introduction is not a placement. Nobody started, or no bill sent yet: make no files, skip the judge, say what is missing and wait. Else work out the fee from the signed terms and agreed pay, and ask if the bill differs.
   - Use job `chase-unpaid-invoices`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
