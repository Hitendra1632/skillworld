# Make sense of your user research

Turn a pile of interview notes into clear themes, a ranked list of opportunities and a short readout for your team.

**For:** pm · **Time:** 40 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Find the recurring pains, goals and surprises across the notes and say how sure you can be of each. Notes written later or unsure are left out of the counts and listed separately.
2. **product-manager-toolkit** (davila7): Turn the themes into problems worth solving, rank them with a simple score, then let the researcher change the guessed scores before the readout.
3. **doc-coauthoring** (anthropics): Write a short readout that tells the team what you learned and what to do next.

## Done when

Every check must hold before the job counts as done:

- `three-files-exist`: research-themes.md, opportunities.md and research-readout.md all exist and are non-empty. Check it by: Run ls -l on the output folder and confirm all three files have size greater than 0.
- `question-verbatim`: The research question appears character for character under '(your words)' in research-themes.md, with no added product name or question mark. Check it by: grep -F the exact research_question text from the user's inputs against research-themes.md and confirm a match on the '(your words)' line.
- `p-ids-match-notes`: Every P-ID cited in research-themes.md and opportunities.md exists among the people labelled in interview_notes, and each 'Raised by N of M' count equals the number of P-IDs listed. Check it by: Extract all P\d+ tokens with grep -o, compare the set to the labels in the input notes, and count the listed IDs per theme against its stated N.
- `no-unmarked-confirm`: Every inferred job to be done and every missing readout_audience is marked [to confirm]; no guessed score is described as 'set by you'. Check it by: grep -n 'job to be done\|when I' opportunities.md and confirm each inferred want carries [to confirm]; grep -c 'set by you' opportunities.md and confirm any hit is the top pick only.
- `confidence-rules`: Confidence labels follow the key: no theme is rated high when fewer than 6 people were interviewed, and each one-person point carries the text 'low confidence: only one person said it'. Check it by: Count people in interview_notes; grep -i 'high' research-themes.md for confidence labels when count is under 6; grep -c 'low confidence: only one person said it' and compare with the number of single-person points.
- `quotes-verbatim`: Every passage in quotation marks in the three files appears word for word in interview_notes. Check it by: Extract quoted strings with grep -o '"[^"]*"' from each output file and grep -F each one against the input notes; any non-match fails.
- `readout-length-and-sections`: research-readout.md is at most 2 pages (about 900 words or fewer), has a one-line verdict with counts, at most 5 findings, a next-steps section, and ends with 'Draft for the researcher to review before sharing.' Check it by: Run wc -w research-readout.md (900 or fewer), count numbered findings (5 or fewer), grep for a counts pattern like 'N of M' in the first lines, and tail -1 the file to match the closing line.
- `readout-numbers-match`: Counts, P-IDs and the research question in research-readout.md equal those in research-themes.md, and the people count equals the number of people in interview_notes. Check it by: grep -o '[0-9]* of [0-9]*' on both files and diff the sets; compare the 'who we talked to' count with the number of labelled people in the input.

## Try it

> Run the user-research-synthesis autopilot. I was trying to find out: <your research question>. My notes are: <paste notes>
