# Answer a tender or RFP without missing a requirement

Turn a long tender document into a requirement list, an honest bid or no-bid decision, a drafted response, a price sheet and a final check.

**For:** sales · **Time:** 60 min · **Needs:** the tender or RFP document, as text or a file

## Steps

1. **xlsx** (anthropics): List everything the buyer asks for.
2. **doc-coauthoring** (anthropics): Decide whether this is worth bidding for.
3. **doc-coauthoring** (anthropics): Match each requirement to something you can prove.
4. **doc-coauthoring** (anthropics): Write the response in the buyer's order.
5. **xlsx** (anthropics): Lay out the price clearly.
6. **copy-editing** (coreyhaines31): Check nothing is missing before you send it.
7. **doc-coauthoring** (anthropics): Tell you what to do before the deadline.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty; if bid-decision.md says 'Decision: no bid', only requirements.csv, bid-decision.md and next-steps.md are needed. Check it by: Read line one of bid-decision.md, then run test -s on each needed file.
- `requirements-sourced`: Every row in requirements.csv has a page, section or opening words in 'where' and a type of must, scored, form or information. Check it by: Read both columns; then pick five asks from the start, middle, end and appendices of the tender and find each in the file.
- `all-checked`: Every id in requirements.csv has a row in final-check.md, and its first line says 'Ready to send: no' while any must or scored row is missing or partly, a word limit is exceeded, a claim lacks proof or a marker remains; with a no-bid decision this check passes. Check it by: Compare the id lists with code, then compare line one with the statuses and lists below it.
- `no-invented-proof`: Every client, certificate, number, result, method and promise claimed in response.md is in what the person gave, or marked [ADD]; with a no-bid decision this check passes. Check it by: List the claims in response.md and find each in evidence.md and the inputs.
- `total-adds-up`: The TOTAL in price-sheet.csv equals the sum of the filled amounts, leaving out lines marked 'not in total', and its note says incomplete if any amount is blank; with a no-bid decision this check passes. Check it by: Sum the amount column with code, without TOTAL and lines marked 'not in total'.
- `next-clear`: next-steps.md has headings How this works, Today, Before the deadline and After you send it. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the answer-a-tender autopilot. I will attach a tender and tell you about my business.
