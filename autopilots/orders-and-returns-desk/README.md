# Handle orders and returns

Sort order questions and return requests, check each one against your own policy, and get a reply drafted for every message.

**For:** founder · **Time:** 35 min · **Needs:** code execution

## Steps

1. **doc-coauthoring** (anthropics): Turn the policy into clear rules.
2. **pandas-pro** (Jeffallan): Match each message to its order.
3. **xlsx** (anthropics): Suggest an outcome with the rule it rests on.
4. **copywriting** (coreyhaines31): Draft a reply for each message.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `each-message-once`: Every pasted message has exactly one row in orders-matched.csv and returns-queue.csv, and one heading in reply-drafts.md. Check it by: Count the messages; compare the M ids in all three files.
- `rule-quoted`: Every suggestion other than 'ask for more' names a rule, and rule_words appears word for word in the policy or goodwill answer, or says 'not covered'. Check it by: Search each rule_words text in the inputs.
- `doubt-to-person`: Every row that is outside the rules, not covered, without a sure order match, or about safety or a legal threat has needs_person yes. Check it by: Filter returns-queue.csv and read each row.
- `no-unapproved-promise`: No reply promises a refund, replacement, credit or exception unless that row's decision, filled in by the person, says so. Check it by: grep -niE 'refund|replace|credit|exchange|exception' reply-drafts.md and compare each hit with decision.
- `nothing-done`: The done column is empty and reply-drafts.md says 'Drafts, not sent'. Check it by: Read the column; grep the line.

## Try it

> Run the orders-and-returns-desk autopilot. I will paste my policy, the messages and the orders.
