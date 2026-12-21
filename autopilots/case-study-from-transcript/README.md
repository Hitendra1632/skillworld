# Case study from a customer call

Turn a recorded or typed customer conversation into a case study that uses their real words, plus a social post, with a checklist for getting their approval.

**For:** marketer · **Time:** 35 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Pull out the customer's situation before, why they chose you, what changed, and their exact quotes. Flag every claim that needs their approval.
2. **copywriting** (coreyhaines31): Write the case study: challenge, solution, results, with two or three real quotes.
3. **copy-editing** (coreyhaines31): Tighten the draft and make sure each quote is unchanged.
4. **social** (coreyhaines31): Write a post for LinkedIn and two short quote posts that point to the case study, and end by telling the person the real folder and the first thing to do.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All four output files exist and are non-empty: case-study-facts.md, case-study-draft.md, case-study.md, case-study-posts.md. Check it by: Run ls -l in the output folder (or wc -c on each) and confirm all four names are present with size above 0.
- `draft-word-limit`: case-study-draft.md is at most 700 words. Check it by: Run wc -w case-study-draft.md and confirm the count is 700 or less.
- `quotes-verbatim`: Every quoted passage in case-study.md and case-study-posts.md appears word for word in the user's transcript (or in the quotes listed in case-study-facts.md, which come from it), with none widened. Check it by: Extract each quoted passage from case-study.md and case-study-posts.md and grep it (whitespace-normalised) against the transcript input; every one must match as a contiguous substring.
- `quote-count`: case-study.md contains 2 or 3 customer quotes, each appearing once, and one is the 'Why they looked for something new' quote from case-study-facts.md. Check it by: Count the quote blocks in case-study.md (expect 2 or 3), check no quote text repeats via grep -c, and grep that the quote under 'Why they looked for something new' in case-study-facts.md is present in case-study.md.
- `unconfirmed-tagged`: Every missing or unconfirmed name, company, or number scope is marked with a [to confirm] tag, and no number in case-study.md or case-study-posts.md appears without the scope or tag given in case-study-facts.md. Check it by: List every digit-bearing figure in case-study.md and case-study-posts.md; for each, check it appears in the transcript or extra_facts input and carries the same scope or a [to confirm] / [number pending approval] tag. Grep for 'unknown' name or company inputs and confirm [CUSTOMER FULL NAME: to confirm] or [COMPANY: to confirm] is present.
- `approval-gating`: case-study-draft.md starts with 'Draft: not approved by the customer.', case-study-posts.md starts with 'Do not post until the customer has approved.', and posts contain no number quote unless permission (d) was answered yes. Check it by: Run head -n 3 on case-study-draft.md and case-study-posts.md and grep for the exact opening lines; read the customer_permission input for item d and, if not yes, grep the posts file for digits inside quotes.
- `no-banned-links`: case-study-draft.md and case-study.md contain none of the phrases 'the day that changed', 'then came', 'which led to', 'that is why'. Check it by: Run grep -i -E 'the day that changed|then came|which led to|that is why' case-study-draft.md case-study.md and confirm there are no matches.
- `about-and-next`: case-study-draft.md ends with an 'About' section containing my_product word for word, and case-study-posts.md contains a 'Notes for you' section with 'Folder:' and 'Do this first:' lines. Check it by: grep -n 'About' case-study-draft.md and check the user's my_product text appears verbatim after it with grep -F; grep -n -E 'Notes for you|Folder:|Do this first:' case-study-posts.md and confirm all three are present.

## Try it

> Run the case-study-from-transcript autopilot. My product: <one sentence>. I will paste the customer transcript and tell you what the customer agreed to.
