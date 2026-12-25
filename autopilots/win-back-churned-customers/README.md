# Win back churned customers

Find who cancelled, group them by why, and write one win-back email draft for each group.

**For:** founder · **Time:** 45 min · **Needs:** code execution, a list of cancelled customers (billing connection or CSV export)

## Steps

1. **analytics** (coreyhaines31): Build the list of customers who cancelled, with the date range and where the data came from.
2. **churn-prevention** (coreyhaines31): Group the churned customers by why they left (up to 3 reason segments, plus failed payments and 'No reason given' where present), using only reasons in the data.
3. **offers** (coreyhaines31): Choose one honest offer, or none, for each segment.
4. **copywriting** (coreyhaines31): Write one short win-back email per segment as a draft.

## Works better connected (optional)

- **Stripe**: Builds the churned list from your real subscriptions. Without it: Asks you to export your cancelled subscriptions as a CSV and attach it.
- **PostHog**: Shows what customers did before they left. Without it: Uses billing data and your own notes only.
- **Google Analytics**: Shows how often returning visitors still come to your site. Without it: Uses billing data and your own notes only.
- **Gmail**: Saves the win-back emails as drafts in your mailbox. Without it: Puts the drafts in a file for you to copy.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: churned-customers.csv, churn-segments.md, win-back-offers.md and win-back-emails.md exist in ./win-back-churned-customers-output/ and are non-empty. Check it by: ls -l the output folder
- `list-from-data`: churn-segments.md states the date range and source, and every row of churned-customers.csv has a cancel date inside that range and a customer id found in the input data (with no id column: the email or the input row number). Check it by: script: compare ids and dates with the export (or the connected tool's result)
- `segments-add-up`: churn-segments.md has at most 3 reason segments (none if every reason is empty; never padded), plus 'Failed payments' and 'No reason given' groups only where such rows exist, no empty-reason row sits in a reason segment, each has a 'Why' line, and their counts add up to the number of rows in churned-customers.csv. Check it by: count the segment headings and Why lines, sum the counts, compare with the CSV row count
- `one-draft-per-segment`: win-back-emails.md has exactly one email per segment, each with a subject, a body under 150 words and a way to stop emails. Check it by: script: count email headings, words per body, and find the opt-out line
- `offers-within-limits`: Every discount, free period or price in the emails appears in win-back-offers.md and is within offer_limits, or is labelled 'needs your approval'. Check it by: grep -nE '[%$€£]|free' both files and compare each hit with offer_limits
- `nothing-sent`: win-back-emails.md starts with 'Drafts only. Nothing has been sent.' and no send action was used in the run. Check it by: head -1 win-back-emails.md; read the run's tool calls for any send

## Try it

> Run the win-back-churned-customers autopilot for: <my product and my cancellation export>
