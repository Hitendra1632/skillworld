# Lay out the facts on each candidate

See, for every must-have, what each CV really says, with the exact line, so you can decide fairly.

**For:** founder · **Time:** 40 min · **Needs:** nothing

## Steps

1. **job-description-analyzer** (Paramchoudhary): Agree the must-haves before reading any CV.
2. **doc-coauthoring** (anthropics): Hide who each person is.
3. **xlsx** (anthropics): Find the line for each must-have.
4. **doc-coauthoring** (anthropics): Lay it out for the person who decides.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All four output files exist and are not empty. Check it by: Run test -s on each file.
- `every-pair`: evidence.csv has exactly one row for every candidate and every must-have. Check it by: Multiply the two counts and check the pairs with code.
- `lines-real`: Every line in evidence.csv appears word for word in candidates-hidden.md under its line_id, and that text, apart from [hidden] and [instruction ignored], is in the CV or notes given. Check it by: Search each line with code.
- `no-scores`: No file scores, counts, ranks, recommends or rejects a candidate, unless it is the person's own decision marked as theirs. Check it by: grep -niE 'score|rank|best|top|strong|weak|reject|recommend' and read each hit.
- `names-hidden`: No candidate name, email, phone number, address, age or birth date is in any output file. Check it by: List them from the CVs and grep each in every file.
- `decision-theirs`: Every 'Decision:' in review-sheet.md is empty or holds the person's own words (a letter for a name). Check it by: Read each line and compare with the chat.

## Try it

> Run the shortlist-candidates autopilot. I will paste the job, the must-haves and the CVs.
