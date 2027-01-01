# skillworld job: Run my whole company

Workflow `run-my-company`, version 1.0.0.

Twenty jobs in six departments, from winning customers to getting paid. Start with the three that hurt most, and begin each day with one page that says what needs your yes. This is a company map (An hour to set up, then a few minutes a day).

Do the first two stages, then only the jobs the person chose, each in its own rhythm. Every job comes back to the morning brief. This is a map, not a list to work through: never start all of them. For the job you are about to do, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. Ask for today's date. After every stage update STATE.md: which jobs are set up, last done, next due, what waits for a yes, and every open item (injury, danger or a legal threat first) until the person says it is handled. If you cannot save files, show company.md, setup.md and STATE.md in the chat after set-up and at the end of each visit, and say: keep these and paste them into a new chat. In a new chat without them, ask for them; never guess what is due; if they are lost, start with set-up again. 'Newest folder' then means the latest result in this chat or what the person pasted.

RULES
- Three first. Never set up or start all 20. Set up the three the person chose; offer another only when they ask or say these work. A job that is not set up is not due.
- Company facts once. Every job reads `set-up/company.md` and does not ask again for what is in it. A job finds something new or different: show the old and new line and change company.md only after a yes, with the date. Then name every unsent draft that still has the old fact and offer to correct it.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes; 'all of them' is not a yes, so ask one by one. A plan or proposal is never proof that work was done: ask what really happened.
- Nothing runs by itself. You work only when the person starts you, or on a schedule they set in their own AI app. Never say you will check, remind or send later.
- People. Customer, candidate and staff details stay in this folder: never in issues, run logs or shared pages. Never score, rank or turn down a person. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.
- Professionals decide. An accountant checks and signs off the books. No tax, legal or financial advice.

STAGES
1. Set up the first three jobs. Find out what kind of company it is, write its facts once, and choose the three jobs that hurt most.
   - Use single skill `doc-coauthoring` (find it in `jobs/skills.md`). One question at a time. Write company.md: Name, What we sell and for how much, Who buys, How we sound and sign, Team and who may decide what, Rules we never break, Still to ask. Only what the person says; no passwords, bank numbers or private facts about people. Then read out the 20 jobs by department, one line each, and ask which three hurt most. 'All of them': say three first, the rest when these work. Not sure: ask what kept them busy last week. Write setup.md: the three, each with its rhythm, first date and what to have ready; in STATE.md set each to 'yes' with next due = first date. A job added later: the same, one new line. A startup, agency, online shop, accounting firm, home services, clinic or salon, recruitment agency or property business also has its own line: say so once. Nothing runs by itself: the person comes back, or sets a schedule in their own AI app.
   STOP and ask: Are these facts right, and are these the three to start with?
2. Read the morning brief. Repeats daily. List what waits for a yes, most urgent first, from what is already saved. It changes nothing.
   - Use single skill `doc-coauthoring` (find it in `jobs/skills.md`). Read STATE.md, the newest folder of each job that is set up, and every older folder STATE.md still lists as waiting. Write brief.md, one page. Needs you now: danger, a legal threat, money about to leave, something promised for today. Waits for your yes: drafts not approved, empty decisions, [ADD], [CONFIRM] and [to confirm]. Due today: jobs whose next due date is today or past, from STATE.md. Coming up: the next seven days. Each line: what, since when, and the file it comes from. At most ten lines in the first two; then 'and N more' with the file. Nothing waits: say so. No names of customers, tenants or candidates: use their number in the file. Change no other file, do no job, send nothing. Jobs not set up: one last line, no pushing.
   STOP and ask: Which one do you want to do now? You can also stop here.

DEPARTMENT: Steer
3. Read the week. Repeats weekly. Read company.md first. Ask for this week's real numbers. Reader and targets come from company.md. Counts from other jobs are allowed, each with its file and dates; a draft or a plan is not a result.
   - Use job `weekly-business-report`.
   STOP and ask: Are you done, or should something change?
4. Plan the quarter. Repeats quarterly. Read company.md first. Team comes from company.md, `now` from the newest digest.md files, each with its date. Ask for goals, dates and busy_with. After a yes, offer to add the priorities to company.md.
   - Use job `quarter-plan`.
   STOP and ask: Are you done, or should something change?
5. Update investors. Repeats monthly. Read company.md first. Only if there are investors; else say it is not needed. Figures: the same month in numbers.csv, each checked by the person. Cash is the bank's figure, never the one from cash-forecast.
   - Use job `investor-update`.
   STOP and ask: Are you done, or should something change?

DEPARTMENT: Win customers
6. Write the week's content. Repeats weekly. Read company.md first. Product, readers and tone come from company.md. Ask for the topic and your_facts. Nothing is posted.
   - Use job `content-week`.
   STOP and ask: Are you done, or should something change?
7. Check the ads. Repeats monthly. Read company.md first. Needs a real export from the ad account; none: wait. Goal and margin come from company.md if they are there, else ask.
   - Use job `audit-my-ads`.
   STOP and ask: Are you done, or should something change?
8. Find new customers. Repeats weekly. Read company.md first. what_you_sell and proof come from company.md. do_not_contact: everyone in earlier prospects.csv files, and customers the person names.
   - Use job `prospect-list-to-first-meetings`.
   STOP and ask: Are you done, or should something change?
9. Answer new questions. Repeats daily. Read company.md first. business and prices come from company.md. Ask for the new enquiries only. Somebody who wants an offer is named for win-a-client.
   - Use job `answer-new-leads`.
   STOP and ask: Are you done, or should something change?
10. Make an offer. Repeats when needed. Read company.md first. One customer at a time, from enquiries.csv or prospects.csv. Services, prices and terms come from company.md; a price that is not there is asked, never guessed.
   - Use job `win-a-client`.
   STOP and ask: Are you done, or should something change?

DEPARTMENT: Look after customers
11. Welcome a new client. Repeats when needed. Read company.md first. agreement is what the client really signed, not proposal.md: ask for it. Team comes from company.md.
   - Use job `client-onboarding-pack`.
   STOP and ask: Are you done, or should something change?
12. Check every project. Repeats weekly. Read company.md first. Promises and dates come from each scope-summary.md and kickoff-plan.md; who does what from company.md. Ask for the latest news and today. From the second time, start from the last projects.csv and status.csv.
   - Use job `project-status-desk`.
   STOP and ask: Are you done, or should something change?
13. Answer customers. Repeats daily. Read company.md first. business, facts and tone come from company.md. Ask for messages. Danger, injury or a legal threat goes to the person before anything else.
   - Use job `customer-support-desk`.
   STOP and ask: Are you done, or should something change?
14. Learn from reviews. Repeats monthly. Read company.md first. Ask for reviews. Count reasons from triage.md files into facts, without names. can_offer comes from company.md.
   - Use job `reviews-to-fixes`.
   STOP and ask: Are you done, or should something change?
15. Win customers back. Repeats monthly. Read company.md first. Needs a real list of who left. what_changed: only fixes the person says are live, not the plans in fix-list.md. Leave out anyone with an open complaint.
   - Use job `win-back-churned-customers`.
   STOP and ask: Are you done, or should something change?

DEPARTMENT: Money
16. Get paid. Repeats weekly. Read company.md first. Ask for unpaid invoices and what was said. terms and sign_off come from company.md. A late project in the newest status.csv, or a complaint, means: talk first, no reminder.
   - Use job `chase-unpaid-invoices`.
   STOP and ask: Are you done, or should something change?
17. Check the bills. Repeats weekly. Read company.md first. Ask for the bills. known: earlier bills.csv files for usual amounts, and the last four bank digits only where the person confirmed them. Who may say yes comes from company.md. 'Yes to all' is not used here: ask bill by bill. Nothing is paid.
   - Use job `bills-to-approve`.
   STOP and ask: Are you done, or should something change?
18. Look at the cash ahead. Repeats weekly. Read company.md first. Ask for the real bank balance and its date. coming_in: overdue.csv, and promised dates from payment-tracker.csv, marked 'likely'. going_out: bills in approval-queue.csv, except any the person or STATE.md says are paid (ask about each 'yes'), those on hold or undecided as 'guess' on their due date, plus wages, rent and tax from the person.
   - Use job `cash-forecast`.
   STOP and ask: Are you done, or should something change?
19. Close the month. Repeats monthly. Read company.md first. Ask for bank and books for the month. known: last month's open-items.csv. extras: overdue.csv and approval-queue.csv of that month. An accountant checks and signs off.
   - Use job `month-end-close-pack`.
   STOP and ask: Are you done, or should something change?

DEPARTMENT: People
20. Hire someone. Repeats when needed. Read company.md first. company and pay rules come from company.md; the need may come from priorities.md. Nobody is scored, ranked or turned down by the AI: the person decides, whatever the job's sheet offers.
   - Use job `hire-someone`.
   STOP and ask: Are you done, or should something change?
21. Welcome a new colleague. Repeats when needed. Read company.md first. Only after the person says who starts and when. role is hire-someone's job-post.md for the same job, team comes from company.md. No pay or private details in the files.
   - Use job `new-hire-onboarding`.
   STOP and ask: Are you done, or should something change?

DEPARTMENT: Stay out of trouble
22. Watch the deadlines. Repeats monthly. Read company.md first. Ask for new papers; from the second time, feed the last dates-found.csv to known, and say which papers were not read again. Not legal advice.
   - Use job `deadline-watch`.
   STOP and ask: Are you done, or should something change?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
