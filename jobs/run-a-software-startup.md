# skillworld job: From an idea to paying users

Workflow `run-a-software-startup`, version 1.0.0.

Take a software startup from an idea worth building to a launched product, happy users and a monthly investor update. This is several jobs in a row (2 to 3 months, a few hours a week).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

RULES
- Start anywhere. Ask what the person already has. They may begin at any stage: use their own files for what earlier stages would have given, and mark those stages 'not needed'.
- One yes, one action. Each send, booking, payment, refund, post or deploy needs its own yes. A plan or proposal is never proof that work was done: ask what really happened.
- People. Customer and client details stay in this folder: never in issues, run logs or shared pages. Danger, injury or a legal threat goes straight to a person. Never promise hours or money saved.

STAGES
1. Check the idea. Feed `company` to idea. Ask for known_competitors and customer_notes; never invent demand.
   - Use job `validate-an-idea`.
   STOP and ask: Continue, revise, or skip the next one (decide what to build)?
2. Decide what to build. Feed `company` and what validation-report.md found to rough_idea, who_its_for and problem. A no-go verdict: say so first and ask.
   - Use job `prd-from-rough-idea`.
   STOP and ask: Continue, revise, or skip the next one (build the first version)?
3. Build the first version. Feed the first item under 'build first' in rice-priorities.md, with its prd.md lines, to feature_request. One feature per run. Ask for project_path.
   - Use job `ship-a-feature`.
   STOP and ask: Continue, revise, or skip the next one (check it is safe)?
4. Check it is safe. Same project_path; feed prd.md to app_description. Unfixed Must do items: show them at the gate.
   - Use job `pre-launch-security-check`.
   STOP and ask: Continue, revise, or skip the next one (put it online)?
5. Put it online. Same project_path. Show open Must do items from prelaunch-checklist.md first. Ask for host. Going live needs its own yes.
   - Use job `deploy-my-app`.
   STOP and ask: Continue, revise, or skip the next one (launch it)?
6. Launch it. Feed what really works today (code-and-tests.md, watch-report.md), not all of prd.md, to product_brief. Ask for price_idea and target_timeline.
   - Use job `launch-a-product`.
   STOP and ask: Continue, revise, or skip the next one (keep new users)?
7. Keep new users. Feed positioning.md to product_and_signup. Ask for real sign-up numbers; none yet: pause and come back.
   - Use job `fix-signup-to-first-use`.
   STOP and ask: Continue, revise, or skip the next one (answer customers)?
8. Answer customers. Repeats daily. Feed positioning.md to business. facts: only what the person confirms is true. Ask for messages.
   - Use job `customer-support-desk`.
   STOP and ask: Continue, revise, or skip the next one (update investors)?
9. Update investors. Repeats monthly. Ask for this month's figures and sender. Offer, for highlights, finished stages in STATE.md and topics in triage.md; the person confirms each.
   - Use job `investor-update`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
