# The jobs: Run my whole company

Read only the part of the job you are about to do. The rules in `SKILL.md` hold for every one.

## Steer

**weekly-business-report: Read the week.** Repeats weekly. Read company.md first. Ask for this week's real numbers. Reader and targets come from company.md. Counts from other jobs are allowed, each with its file and dates; a draft or a plan is not a result.
   - run the **Turn weekly numbers into a one-page report** autopilot (skill `autopilot-weekly-business-report`)
   - Save: numbers.csv, digest.md into `./run-my-company/weekly-business-report-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**quarter-plan: Plan the quarter.** Repeats quarterly. Read company.md first. Team comes from company.md, `now` from the newest digest.md files, each with its date. Ask for goals, dates and busy_with. After a yes, offer to add the priorities to company.md.
   - run the **Plan the next three months** autopilot (skill `autopilot-quarter-plan`)
   - Save: priorities.md, stop-doing.md, quarter-plan.csv into `./run-my-company/quarter-plan-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**investor-update: Update investors.** Repeats monthly. Read company.md first. Only if there are investors; else say it is not needed. Figures: the same month in numbers.csv, each checked by the person. Cash is the bank's figure, never the one from cash-forecast.
   - run the **Investor update** autopilot (skill `autopilot-investor-update`)
   - Save: metrics.md, investor-update.md into `./run-my-company/investor-update-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

## Win customers

**content-week: Write the week's content.** Repeats weekly. Read company.md first. Product, readers and tone come from company.md. Ask for the topic and your_facts. Nothing is posted.
   - run the **Content week** autopilot (skill `autopilot-content-week`)
   - Save: article.md, social-posts.md, newsletter.md into `./run-my-company/content-week-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**audit-my-ads: Check the ads.** Repeats monthly. Read company.md first. Needs a real export from the ad account; none: wait. Goal and margin come from company.md if they are there, else ask.
   - run the **Audit my ads** autopilot (skill `autopilot-audit-my-ads`)
   - Save: data-check.md, ads-audit.md into `./run-my-company/audit-my-ads-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**prospect-list-to-first-meetings: Find new customers.** Repeats weekly. Read company.md first. what_you_sell and proof come from company.md. do_not_contact: everyone in earlier prospects.csv files, and customers the person names.
   - run the **Prospect list to first meetings** autopilot (skill `autopilot-prospect-list-to-first-meetings`)
   - Save: prospects.csv, email-drafts.md, meeting-plan.md into `./run-my-company/prospect-list-to-first-meetings-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**answer-new-leads: Answer new questions.** Repeats daily. Read company.md first. business and prices come from company.md. Ask for the new enquiries only. Somebody who wants an offer is named for win-a-client.
   - run the **Answer new enquiries before they go cold** autopilot (skill `autopilot-answer-new-leads`)
   - Save: enquiries.csv, replies.md, lead-tracker.csv into `./run-my-company/answer-new-leads-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**win-a-client: Make an offer.** Repeats when needed. Read company.md first. One customer at a time, from enquiries.csv or prospects.csv. Services, prices and terms come from company.md; a price that is not there is asked, never guessed.
   - run the **Win a client** autopilot (skill `autopilot-win-a-client`)
   - Save: proposal.md, nda-draft.md into `./run-my-company/win-a-client-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

## Look after customers

**client-onboarding-pack: Welcome a new client.** Repeats when needed. Read company.md first. agreement is what the client really signed, not proposal.md: ask for it. Team comes from company.md.
   - run the **Welcome a new client** autopilot (skill `autopilot-client-onboarding-pack`)
   - Save: scope-summary.md, kickoff-plan.md, welcome-email.md into `./run-my-company/client-onboarding-pack-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**project-status-desk: Check every project.** Repeats weekly. Read company.md first. Promises and dates come from each scope-summary.md and kickoff-plan.md; who does what from company.md. Ask for the latest news and today. From the second time, start from the last projects.csv and status.csv.
   - run the **See where every project stands** autopilot (skill `autopilot-project-status-desk`)
   - Save: projects.csv, status.csv, client-updates.md into `./run-my-company/project-status-desk-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**customer-support-desk: Answer customers.** Repeats daily. Read company.md first. business, facts and tone come from company.md. Ask for messages. Danger, injury or a legal threat goes to the person before anything else.
   - run the **Clear your customer support inbox** autopilot (skill `autopilot-customer-support-desk`)
   - Save: triage.md, escalation-list.md, reply-drafts.md into `./run-my-company/customer-support-desk-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**reviews-to-fixes: Learn from reviews.** Repeats monthly. Read company.md first. Ask for reviews. Count reasons from triage.md files into facts, without names. can_offer comes from company.md.
   - run the **Turn customer reviews into replies and fixes** autopilot (skill `autopilot-reviews-to-fixes`)
   - Save: themes.md, fix-list.md, replies-final.md into `./run-my-company/reviews-to-fixes-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**win-back-churned-customers: Win customers back.** Repeats monthly. Read company.md first. Needs a real list of who left. what_changed: only fixes the person says are live, not the plans in fix-list.md. Leave out anyone with an open complaint.
   - run the **Win back churned customers** autopilot (skill `autopilot-win-back-churned-customers`)
   - Save: churn-segments.md, win-back-offers.md, win-back-emails.md into `./run-my-company/win-back-churned-customers-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

## Money

**chase-unpaid-invoices: Get paid.** Repeats weekly. Read company.md first. Ask for unpaid invoices and what was said. terms and sign_off come from company.md. A late project in the newest status.csv, or a complaint, means: talk first, no reminder.
   - run the **Get paid for overdue invoices** autopilot (skill `autopilot-chase-unpaid-invoices`)
   - Save: overdue.csv, reminders.md, payment-tracker.csv into `./run-my-company/chase-unpaid-invoices-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**bills-to-approve: Check the bills.** Repeats weekly. Read company.md first. Ask for the bills. known: earlier bills.csv files for usual amounts, and the last four bank digits only where the person confirmed them. Who may say yes comes from company.md. 'Yes to all' is not used here: ask bill by bill. Nothing is paid.
   - run the **Check bills before you pay** autopilot (skill `autopilot-bills-to-approve`)
   - Save: bills.csv, bill-checks.csv, approval-queue.csv, payment-note.md into `./run-my-company/bills-to-approve-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**cash-forecast: Look at the cash ahead.** Repeats weekly. Read company.md first. Ask for the real bank balance and its date. coming_in: overdue.csv, and promised dates from payment-tracker.csv, marked 'likely'. going_out: bills in approval-queue.csv, except any the person or STATE.md says are paid (ask about each 'yes'), those on hold or undecided as 'guess' on their due date, plus wages, rent and tax from the person.
   - run the **See your cash for 13 weeks** autopilot (skill `autopilot-cash-forecast`)
   - Save: cash-lines.csv, forecast-check.md, cash-note.md into `./run-my-company/cash-forecast-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**month-end-close-pack: Close the month.** Repeats monthly. Read company.md first. Ask for bank and books for the month. known: last month's open-items.csv. extras: overdue.csv and approval-queue.csv of that month. An accountant checks and signs off.
   - run the **Get the month ready to close** autopilot (skill `autopilot-month-end-close-pack`)
   - Save: open-items.csv, close-pack.md, questions.md into `./run-my-company/month-end-close-pack-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

## People

**hire-someone: Hire someone.** Repeats when needed. Read company.md first. company and pay rules come from company.md; the need may come from priorities.md. Nobody is scored, ranked or turned down by the AI: the person decides, whatever the job's sheet offers.
   - run the **Hire someone without guessing** autopilot (skill `autopilot-hire-someone`)
   - Save: role-scorecard.md, job-post.md, interview-kit.md into `./run-my-company/hire-someone-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

**new-hire-onboarding: Welcome a new colleague.** Repeats when needed. Read company.md first. Only after the person says who starts and when. role is hire-someone's job-post.md for the same job, team comes from company.md. No pay or private details in the files.
   - run the **Get a new hire through their first 30 days** autopilot (skill `autopilot-new-hire-onboarding`)
   - Save: 30-day-plan.md, checklist.csv, welcome-message.md into `./run-my-company/new-hire-onboarding-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"

## Stay out of trouble

**deadline-watch: Watch the deadlines.** Repeats monthly. Read company.md first. Ask for new papers; from the second time, feed the last dates-found.csv to known, and say which papers were not read again. Not legal advice.
   - run the **Never miss a deadline** autopilot (skill `autopilot-deadline-watch`)
   - Save: dates-found.csv, deadlines.csv, next-90-days.md into `./run-my-company/deadline-watch-<run number>/`. **Judge checks**: standard.
   - **Gate (after the judge has checked the stage):** ask "Are you done, or should something change?"
