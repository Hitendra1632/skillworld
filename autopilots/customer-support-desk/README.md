# Clear your customer support inbox

Paste your customer messages and get them sorted by urgency, replies drafted, a help page and a list of what needs you.

**For:** founder · **Time:** 30 min · **Needs:** nothing: you paste the messages; you check and send every reply yourself

## Steps

1. **customer-research** (coreyhaines31): Sort every message by topic and urgency.
2. **incident-runbook-templates** (wshobson): List what a person must handle, and why.
3. **copywriting** (coreyhaines31): Draft one reply for each message.
4. **humanizer** (blader): Make the replies sound like a person wrote them.
5. **doc-coauthoring** (anthropics): Turn repeat questions into a help page.
6. **doc-coauthoring** (anthropics): Tell you what to do now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: triage.md, escalation-list.md, reply-drafts.md, help-page.md and next-steps.md exist and are not empty. Check it by: Run test -s on each file.
- `all-sorted`: Every pasted message has one row in triage.md with a topic and an urgency of now, today or later. Check it by: Count the pasted messages and match the table rows.
- `all-answered`: reply-drafts.md has one 'Message N' heading for every pasted message. Check it by: grep -cE '^#+ Message [0-9]+' reply-drafts.md and compare with the message count.
- `escalations-match`: Every message marked 'now' in triage.md appears in escalation-list.md; with none, the file says 'Nothing to escalate'. Check it by: Match message numbers between the two files.
- `no-invented-facts`: Every price, date, time limit and policy in reply-drafts.md and help-page.md is in the pasted input or marked [CHECK] or [ANSWER NEEDED]. Check it by: Read both files against the facts and messages.
- `next-clear`: next-steps.md has headings Now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the customer-support-desk autopilot. I will paste my customer messages and what replies may say.
