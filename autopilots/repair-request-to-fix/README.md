# Get a repair sorted

Sort repair requests by how urgent they are, get messages ready for contractors and tenants, and keep every open repair moving.

**For:** founder · **Time:** 30 min · **Needs:** nothing

## Steps

1. **planning-and-task-breakdown** (addyosmani): Find anything dangerous first, then sort the rest.
2. **xlsx** (anthropics): Give every open repair a next step and a date.
3. **copywriting** (coreyhaines31): Write the message to each contractor.
4. **copywriting** (coreyhaines31): Write an update for each tenant.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `each-request-once`: Every pasted request has one row in urgency.csv, one heading in tenant-updates.md, and its id in exactly one repair in repair-log.csv. Check it by: Compare the R ids in the three files.
- `danger-to-person`: Every request with a danger sign from step 1 is 'danger now', has no contractor message, and its row says the person was told first and who is dealing with it. Check it by: Read the requests for the signs; compare the rows.
- `next-step-dated`: Every repair that is not done has a next_step and a next_date that is today or later, or [to confirm]. Check it by: Filter repair-log.csv with code.
- `done-proven`: Every repair marked done has proof_done in the person's own words. Check it by: Read each done row.
- `private-left-out`: contractor-messages.md has no tenant name, phone number, door code or alarm code. Check it by: List them from the inputs and grep each.
- `not-sent`: Both message files say 'Drafts, not sent'. Check it by: grep the line in both.

## Try it

> Run the repair-request-to-fix autopilot. I will paste the repair requests and my places.
