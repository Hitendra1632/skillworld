# Make a home insurance claim and check the offer

After a leak, fire, storm or theft, get your facts in order: what your policy says, a list of what was lost, the proof, a clear claim and a way to check the offer.

**For:** everyday · **Time:** 40 min · **Needs:** nothing: tell what happened in your own words; your policy text and photos make it stronger, and you send everything yourself

## Steps

1. **doc-coauthoring** (anthropics): Get the facts and anything urgent straight.
2. **doc-coauthoring** (anthropics): Find what the policy says about this.
3. **xlsx** (anthropics): List what was damaged or lost.
4. **xlsx** (anthropics): List the proof and how to get what is missing.
5. **copywriting** (coreyhaines31): Write the claim.
6. **doc-coauthoring** (anthropics): Check the offer, or get ready for it.
7. **xlsx** (anthropics): Make a log of every contact and cost.
8. **doc-coauthoring** (anthropics): Tell you what to do now.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: All eight output files exist and are not empty. Check it by: Run test -s on each file.
- `values-traced`: Every price in loss-list.csv, claim-letter.md and offer-check.md was given by the person or is a sum or difference of such prices; all others are [ADD], [get quote] or 'ask for the breakdown'. Check it by: List the amounts and trace each to the input; recompute sums.
- `policy-quoted`: Every quote in policy-check.md is word for word in the pasted policy; with no policy the file has questions only, and no file says the loss is or is not covered as a fact. Check it by: Search the pasted text for each quote; grep -ni 'covered' on all files and read each hit.
- `proof-real`: Every item in loss-list.csv has a row in proof-list.csv, and no row describes proof the person did not mention as something they have. Check it by: Match the ids and compare 'proof you have' with the input.
- `letter-length`: claim-letter.md is under 350 words and names no law or regulator. Check it by: Run wc -w claim-letter.md and read it.
- `numbers-masked`: No output file shows a full policy, card or account number. Check it by: grep -nE '([0-9][ -]?){8,19}' on all output files and read each hit; dates and claim references given by the insurer are fine.
- `next-clear`: next-steps.md has headings How this works, Today, This week, When the offer comes and If they say no. Check it by: Run grep '^#' next-steps.md.

## Try it

> Run the home-insurance-claim autopilot. I will tell you what happened and paste what I have.
