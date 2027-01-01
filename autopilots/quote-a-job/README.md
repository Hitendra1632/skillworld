# Quote a job and follow it up

Turn a customer's request and your own prices into a clear written quote: what is included, what is not, a total that adds up, and messages to follow up.

**For:** freelancer · **Time:** 30 min · **Needs:** your own prices or rates; nothing is sent for you

## Steps

1. **doc-coauthoring** (anthropics): Write down the job and what is still unclear.
2. **xlsx** (anthropics): Work out the price line by line.
3. **copywriting** (coreyhaines31): Write the quote the customer will read.
4. **doc-coauthoring** (anthropics): Check the quote before it goes out.
5. **docx** (anthropics): Make the quote a Word file.
6. **copywriting** (coreyhaines31): Write the messages that go with it.
7. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: job-brief.md, price-sheet.csv, quote.md, quote-check.md, messages.md and next-steps.md exist and are not empty; quote.docx exists too, or the person was told it could not be made. Check it by: Run test -s on each file.
- `prices-traced`: Every price, rate and quantity in price-sheet.csv was given by the person or is computed from what they gave; all others are [ADD] or [measure]. Check it by: Trace each number to the input and recompute sums.
- `totals-match`: Every total in quote.md equals the total in price-sheet.csv for the same option, and is called an estimate or 'so far' if any line is open. Check it by: Compare the totals and grep for [ADD] in price-sheet.csv.
- `scope-covered`: Everything the customer asked for in the job input appears in quote.md as included, not included or a question. Check it by: List the requests and find each in quote.md.
- `no-private-costs`: quote.md shows no mark-up or buying cost that the person gave as their own cost, unless it is also the price they charge. Check it by: Compare quote.md with the notes in price-sheet.csv.
- `no-invented-claims`: quote.md and messages.md claim no licence, insurance, guarantee, discount or start date the person did not give. Check it by: grep -niE 'licen|insur|guarant|discount|start' on both files and check each hit.
- `next-clear`: next-steps.md has headings How this works, Today, This week, If they say yes, If they want changes and If you hear nothing. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the quote-a-job autopilot. I will paste what the customer wants and tell you my prices.
