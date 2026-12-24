# Get paid for overdue invoices

Turn a list of unpaid invoices into a clear overdue sheet, polite reminders, a follow-up plan and a tracker.

**For:** freelancer · **Time:** 25 min · **Needs:** nothing: paste your unpaid invoices; you send every message yourself

## Steps

1. **xlsx** (anthropics): Put every unpaid invoice into one clean sheet.
2. **churn-prevention** (coreyhaines31): Decide who to chase first and when.
3. **copywriting** (coreyhaines31): Draft the messages for each invoice.
4. **sales-enablement** (coreyhaines31): Prepare what to say if they push back.
5. **xlsx** (anthropics): Make one sheet to follow each invoice.
6. **doc-coauthoring** (anthropics): Tell you what to do today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six output files exist and are not empty. Check it by: Run test -s on each file.
- `every-invoice-listed`: Each pasted invoice, paid ones too, has one row in overdue.csv and payment-tracker.csv with the same customer and number (ROW-n if it had none). Check it by: Count the pasted invoices and compare the invoice column of both files.
- `figures-match`: Every amount, paid figure and due date in overdue.csv matches the input in any format or is marked calculated from agreed terms; unknowns are blank, and known balances equal amount minus paid. Check it by: Read the CSV and recompute each balance; trace each figure to the input.
- `no-invented-fees`: reminders.md and call-notes.md propose a late fee, interest or legal step only if the pasted terms contain it. Check it by: grep -niwE 'fees?|interest|legal|court|collections?' reminders.md call-notes.md, read each hit and compare with terms.
- `messages-short`: Every drafted message in reminders.md is under 100 words. Check it by: Count the words of each message.
- `next-clear`: next-steps.md has headings What happens now, Today, Every week and If they still do not pay. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the chase-unpaid-invoices autopilot. I will paste my unpaid invoices.
