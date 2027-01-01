# Collect documents from clients

See which documents each client still owes you, and get one polite message per person that asks for everything missing at once.

**For:** legal-finance · **Time:** 25 min · **Needs:** nothing

## Steps

1. **xlsx** (anthropics): List every document you need, once.
2. **xlsx** (anthropics): Mark what arrived, with proof.
3. **copywriting** (coreyhaines31): Write one message per person.
4. **planning-and-task-breakdown** (addyosmani): Say who to ask today and what can start.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `every-item-once`: Every client and document the person listed has exactly one row per period in documents-needed.csv, and both CSV files have the same ids. Check it by: Count the listed items; compare ids with code.
- `received-proven`: Every row marked received has a file name or quoted words in proof that appear in the person's input. Check it by: Search each proof text in the received answer.
- `asked-once`: Every missing or wrong row is asked for in exactly one message, and no received row is asked for. Check it by: Match each row to the messages.
- `one-message-each`: request-messages.md has exactly one message per contact who owes something. Check it by: Count contacts with a missing or wrong row; count messages.
- `no-passwords`: No file asks for a password, PIN, login or card number. Check it by: grep -nwiE 'passwords?|PIN|logins?|card numbers?' in every file and read each hit; none may ask for one.
- `not-sent`: request-messages.md says 'Drafts, not sent'. Check it by: grep the line.

## Try it

> Run the collect-client-documents autopilot. I will paste what I need from each client and what has arrived.
