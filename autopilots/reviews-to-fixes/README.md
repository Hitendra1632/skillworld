# Turn customer reviews into replies and fixes

Paste your reviews and get the main themes, reply drafts, an ordered fix list and marketing lines your customers' words support.

**For:** marketer · **Time:** 25 min · **Needs:** nothing: you paste the reviews and post any replies yourself

## Steps

1. **customer-research** (coreyhaines31): Group what customers praise and complain about.
2. **copywriting** (coreyhaines31): Draft a reply for each review.
3. **product-manager-toolkit** (davila7): Put the problems into an ordered fix list.
4. **copywriting** (coreyhaines31): Write marketing lines that the reviews and facts support.
5. **copy-editing** (coreyhaines31): Make the replies sound like a real person.
6. **doc-coauthoring** (anthropics): Tell you what happens now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All six files exist and are not empty. Check it by: Run test -s on each file.
- `quotes-exact`: Every customer quote in themes.md and marketing-lines.md appears word for word in the pasted reviews. Check it by: Search the reviews input for each quoted string.
- `every-review-answered`: replies-final.md has one reply under its R number for every pasted review. Check it by: Count the reviews and the R headings.
- `fixes-traced`: Every row in fix-list.md names at least one review number that reports that problem, or a count of customers given in facts, every problem raised in themes.md has a row, or the file says no problems were found. Check it by: Read each cited review.
- `lines-sourced`: Every line in marketing-lines.md names a review number or a stated fact, and every quote is marked 'ask permission first'. Check it by: Open the file and check each line against its source.
- `no-invented-facts`: The replies, fix list and marketing lines state no price, date, refund, discount or completed fix that is not in the inputs; unknowns are marked [to confirm]. Check it by: grep -nE '[0-9]|refund|discount|free|fixed' on the three files and trace each hit to the inputs.
- `next-clear`: next-steps.md has headings Now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the reviews-to-fixes autopilot. My business is <what you sell>. I will paste my reviews.
