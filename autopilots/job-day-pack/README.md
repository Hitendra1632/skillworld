# Get ready for the job

Turn an agreed quote into a job sheet, a parts list, messages to the customer and a sign-off sheet for the day.

**For:** freelancer · **Time:** 25 min · **Needs:** nothing

## Steps

1. **doc-coauthoring** (anthropics): Settle what was agreed, where and when.
2. **xlsx** (anthropics): List the parts from the quote.
3. **planning-and-task-breakdown** (addyosmani): Write the sheet for the day.
4. **copywriting** (coreyhaines31): Write the messages to the customer.
5. **docx** (anthropics): Make the sheet the customer signs.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: job-facts.md, parts-list.csv, job-sheet.md and customer-messages.md exist and are not empty, and so does sign-off.docx or sign-off.md. Check it by: Run test -s on each file.
- `visit-confirmed`: Address, contact, date and time in job-sheet.md each match what the person confirmed, or show [CONFIRM]. Check it by: Compare each with the person's answers.
- `parts-from-quote`: Every row in parts-list.csv names a J item, and the part appears in the quote. Check it by: Search each part in the quote.
- `items-covered`: Every J item in job-facts.md is in job-sheet.md and in the sign-off sheet. Check it by: Compare the J numbers.
- `worries-sourced`: Every warning or safety line in job-sheet.md says which note, photo or own rule it comes from, or is marked 'your rule', or is one of the fixed lines 'No safety rules given: use your own.' and 'Check who is allowed to do this here.' Check it by: Read each line and trace it.
- `nothing-done-yet`: No box in the sign-off sheet is filled in, and customer-messages.md says 'Drafts, not sent'. Check it by: Open both files.

## Try it

> Run the job-day-pack autopilot. The customer agreed to: <paste the quote>. The visit is: <where, when>.
