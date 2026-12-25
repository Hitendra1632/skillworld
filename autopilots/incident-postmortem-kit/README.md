# Incident postmortem, runbook and action list

After an outage or bug, turn the timeline you paste into a blameless postmortem, a runbook for next time and an action-items list.

**For:** developer · **Time:** 25 min · **Needs:** nothing

## Steps

1. **postmortem-writing** (wshobson): Write a blameless postmortem from your timeline: what happened, impact, what is and is not known about the cause.
2. **incident-runbook-templates** (wshobson): Write a short runbook so the next person on call can handle this kind of incident without guessing.
3. **documentation-and-adrs** (addyosmani): Turn the postmortem's open questions and [to confirm] items into a prioritised list of follow-up actions, note which docs need updating, and end with the one action to do first.

## Works better connected (optional)

- **Sentry**: Uses real error times and counts in the timeline. Without it: Uses the timeline you paste.
- **GitHub**: Links the deploys and commits around the incident. Without it: Asks you what changed and when.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: postmortem.md, runbook.md and action-items.md all exist in the output folder and are not empty. Check it by: Run ls -l on the output folder and confirm all three files are present with size above 0 bytes.
- `no-unmarked-unknowns`: Every figure, owner, due date, command or threshold not given in the user's inputs is written as [to confirm] or [ADD], and none is invented. Durations calculated directly from two input times, and row or step numbering, are not invented figures. Check it by: Run grep -n on the three files for numbers, names, dates, commands and thresholds; compare each against the user's inputs, and flag any not found in the inputs that lacks [to confirm] or [ADD].
- `error-start-not-invented`: Where the user did not state when the errors began, postmortem.md says 'start not known' and does not use began, started or 'after <deploy>' for the errors. Check it by: Run grep -n -i -E 'began|started|start not known' postmortem.md and check each hit against the timeline input.
- `cause-not-overstated`: If cause_evidence is empty or 'not yet', postmortem.md contains 'Cause not yet confirmed' and does not state any cause as proved. Check it by: Open the cause_evidence input; run grep -n -i 'Cause not yet confirmed' postmortem.md and grep -n -i -E 'caused by|root cause|because' postmortem.md and read each hit.
- `no-invented-roles`: postmortem.md and runbook.md name only people and channels that appear in the user's inputs, and add no invented role or team. Check it by: Run grep -n -i -E 'on-call|engineer|team|lead|owner|SRE' on both files; each hit that names a role or team must match wording in the inputs or the file fails (other words, such as 'leads to', do not count).
- `actions-trace-to-open-questions`: action-items.md starts with a verdict line, its table has columns action, why, owner, due with owner and due marked [to confirm], and ends with a line starting 'Next action:' naming action 1. Every open question in postmortem.md has a row. Check it by: Open action-items.md; check the first line is a verdict, count table columns, grep -n '\[to confirm\]' for owner and due cells, and grep -n '^Next action:' for the last line. Match each open question in postmortem.md to a table row.
- `runbook-sections`: runbook.md has the sections how to spot it, first checks and numbered fixes, and no fix is numbered unless recovery followed it. If more than one change came before recovery, they are numbered as 'done before recovery' and 'Which of these helped is not confirmed' is written under the list. Check it by: Run grep -n -i -E 'spot|first checks|fix' runbook.md; compare each numbered fix with the timeline input to confirm recovery followed it. If the timeline has more than one change before recovery, also run grep -n -i -E 'done before recovery|Which of these helped is not confirmed' runbook.md.

## Try it

> Run the incident-postmortem-kit autopilot. Here is the timeline of what happened: <paste your notes>
