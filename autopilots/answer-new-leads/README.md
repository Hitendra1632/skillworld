# Answer new enquiries before they go cold

Turn pasted enquiries into a scored lead list, reply drafts, a follow-up plan and a tracker.

**For:** sales · **Time:** 30 min · **Needs:** nothing: paste your enquiries; you send the replies yourself

## Steps

1. **product-marketing** (coreyhaines31): Write down what you sell and what makes a good lead.
2. **xlsx** (anthropics): Put every enquiry into one clean list.
3. **prospecting** (coreyhaines31): Score each enquiry so you know who to answer first.
4. **copywriting** (coreyhaines31): Draft a reply for each enquiry.
5. **sales-enablement** (coreyhaines31): Plan what to do if they go quiet or push back.
6. **xlsx** (anthropics): Make one sheet to follow every enquiry.
7. **doc-coauthoring** (anthropics): Tell you what to do now, today and every week.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `every-enquiry-listed`: Each pasted enquiry has one row in enquiries.csv, lead-scores.csv and lead-tracker.csv with the same id. Check it by: Count the pasted enquiries and compare the id column of the three files.
- `scores-reasoned`: Every row in lead-scores.csv has a score of Hot, Warm, Cold or Skip and a reason that is not empty. Check it by: Read the score and reason columns with a CSV reader.
- `replies-complete`: replies.md covers every id and each reply is under 120 words; a duplicate may point to the shared reply. Check it by: Match the headings to enquiries.csv and count the words under each.
- `no-invented-prices`: Every price, date of availability and promise in replies.md and follow-up-plan.md comes from the pasted input, or is marked [to confirm] or as a suggestion. Check it by: grep -nE '[0-9]+' on both files and trace each to the input; read the replies for promises.
- `tracker-columns`: lead-tracker.csv starts with a header row: id, name, score, status, next action, follow up on, last contact, notes. Check it by: Run head -n 1 lead-tracker.csv.
- `next-clear`: next-steps.md has headings What happens now, Today and Every week. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the answer-new-leads autopilot. I will paste what I sell and my new enquiries.
