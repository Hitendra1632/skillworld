# Dispute a wrong charge or get a refund

Turn your messy story into a timeline, an evidence list, a clear complaint letter, a call script and a tracker.

**For:** everyday · **Time:** 25 min · **Needs:** nothing: paste what happened and what you have; you send everything yourself

## Steps

1. **doc-coauthoring** (anthropics): Put the facts in date order.
2. **xlsx** (anthropics): List what proves each point.
3. **copywriting** (coreyhaines31): Write the complaint letter.
4. **copy-editing** (coreyhaines31): Tighten the letter and flag weak points.
5. **sales-enablement** (coreyhaines31): Prepare a phone or chat script.
6. **xlsx** (anthropics): Make a log of every contact.
7. **doc-coauthoring** (anthropics): Tell you what to do next.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All seven output files exist and are not empty. Check it by: Run test -s on each file.
- `facts-traced`: Every date and amount in timeline.md and complaint-letter.md is in the input, or marked [to confirm] or as a suggestion. Check it by: grep -nE '[0-9]+' on both files and trace each to the input.
- `no-invented-law`: complaint-letter.md names no law, regulator or legal right unless it is quoted from a pasted document. Check it by: Read the letter for statute names, section numbers and regulators.
- `letter-length`: complaint-letter.md is under 300 words. Check it by: wc -w complaint-letter.md
- `numbers-masked`: No output file shows a full card or account number. Check it by: grep -nE '([0-9][ -]?){12,19}' on all output files and read each hit; reference numbers are fine.
- `next-clear`: next-steps.md has headings What happens now, Today, If no reply and If they say no. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the dispute-a-bill autopilot. I will tell you what happened and paste what I have.
