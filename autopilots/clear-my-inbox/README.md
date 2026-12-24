# Clear a crowded inbox

Paste your emails and get priorities, reply drafts, a to-do list and calendar suggestions. Nothing is sent or added for you.

**For:** everyday · **Time:** 20 min · **Needs:** nothing: you paste the emails yourself

## Steps

1. **planning-and-task-breakdown** (addyosmani): Sort your emails by what needs you first.
2. **doc-coauthoring** (anthropics): Draft a reply for each email that needs one.
3. **humanizer** (blader): Make the drafts sound like you.
4. **xlsx** (anthropics): List what you have to do.
5. **planning-and-task-breakdown** (addyosmani): Suggest calendar entries for you to add yourself.
6. **doc-coauthoring** (anthropics): Tell you what happens now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `every-email-sorted`: Every pasted email has one id and exactly one group in priorities.md. Check it by: Count emails in the input and ids in priorities.md.
- `drafts-match`: reply-drafts.md says 'Drafts, not sent' and has one draft for each 'Reply now' or 'Reply later' id and none for suspicious ids; with none needed, it says so. Check it by: Compare ids in priorities.md and reply-drafts.md.
- `no-invented-facts`: Every number and date in reply-drafts.md, todo.csv and calendar-suggestions.md is in the inputs, is counted from them, or is marked [to confirm]. Check it by: grep the digits in the three files and trace each to the inputs; email ids are exempt.
- `quotes-verbatim`: Every source_words value in todo.csv appears word for word in the pasted emails; a todo.csv with only the header is fine when nothing needs doing. Check it by: Search the pasted emails for each value.
- `calendar-labelled`: calendar-suggestions.md says 'Suggestions, not added to any calendar' and each entry names an email id, or it says 'No dated items found'. Check it by: Open the file and check the heading and ids.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the clear-my-inbox autopilot. Here are my emails: <paste them here>
