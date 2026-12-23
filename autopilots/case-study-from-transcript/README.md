# Case study from a customer call

Turn a recorded or typed customer conversation into a case study that uses their real words, plus a social post, with a checklist for getting their approval.

**For:** marketer · **Time:** 35 min · **Needs:** nothing

## Steps

1. **customer-research** (coreyhaines31): Pull out the customer's situation before, why they chose you, what changed, and their exact quotes. Flag every claim that needs their approval.
2. **copywriting** (coreyhaines31): Write the case study: challenge, solution, results, with up to three real quotes, limited to what the customer allowed.
3. **copy-editing** (coreyhaines31): Tighten the draft and make sure each quote is unchanged.
4. **copy-editing** (coreyhaines31): Write the message that asks the customer to approve the case study, with the full text pasted in.
5. **social** (coreyhaines31): Write a post for LinkedIn and up to two short quote posts that point to the case study, and end by telling the person the real folder and the first thing to do.

## Works better connected (optional)

- **Zoom or Google Meet transcripts**: Takes the quotes straight from the recorded call. Without it: Asks you to paste the transcript.
- **HubSpot**: Fills in the customer's company facts from your CRM. Without it: Asks you for the customer details.

## Done when

Every check must hold before the job counts as done:

- `all-outputs-exist`: All five output files exist and are non-empty: case-study-facts.md, case-study-draft.md, case-study.md, case-study-message-to-customer.md, case-study-posts.md. Check it by: Run wc -c on the five names in the output folder and confirm each is present with size above 0.
- `draft-limits`: case-study-draft.md is at most 700 words, and neither it nor case-study.md contains 'the day that changed', 'then came', 'which led to' or 'that is why'. Check it by: Run wc -w case-study-draft.md, then grep -i -E 'the day that changed|then came|which led to|that is why' case-study-draft.md case-study.md and expect no matches.
- `quotes-verbatim`: Every quoted passage in case-study.md, case-study-message-to-customer.md and case-study-posts.md is a contiguous, unwidened run of the customer's own words: a speaker line or quoted text in the transcript, or a line the user confirmed as exact. Check it by: Extract each quoted passage and match it (whitespace-normalised) against the transcript; for typed notes, unmarked paraphrase counts only if the user confirmed it as exact at the facts checkpoint.
- `quote-count`: case-study.md has at most 3 quotes, none repeated or sensitive; at least 2 if case-study-facts.md lists 2 or more usable ones, else the facts file says why; the 'Why they looked for something new' quote is included if the facts file has one; none if permission c is no. Check it by: Count quoted passages in case-study.md and compare with the quote list and the 'Why they looked for something new' entry ('not said' means none is needed) in case-study-facts.md.
- `unconfirmed-tagged`: Every unknown name, company or number scope carries a [to confirm] or pending-approval tag (the message may ask it as a question instead), and every number in case-study.md and case-study-posts.md comes from the user's inputs with no wider scope. Check it by: List each digit-bearing figure (ignore list numbering and the folder path) and find it in the transcript, extra_facts, what_you_did, customer_details or my_product input; compare its scope or tag with case-study-facts.md.
- `approval-gating`: The draft starts 'Draft: not approved by the customer.' and the posts 'Do not post until the customer has approved.'. Outside facts and message files: a or b not yes, that name or company is absent; c no, no quote marks around their words; d not yes, no customer numbers in posts; d no, none in either case-study file. Check it by: Run head -n 3 on the draft and posts; read customer_permission, then grep case-study-draft.md, case-study.md and case-study-posts.md for the refused or unsure name, company, quotes and customer numbers.
- `message-ready`: case-study-message-to-customer.md opens 'Thanks for talking with me', ends with 'The case study:' followed by the case-study.md text (only internal tags and name placeholders differ), and its only bracket tags are [quote pending approval], [number pending approval], [YOUR NAME] and [ADD: one sentence on what you set up]. Check it by: Run head -n 3 on the message, diff the text after 'The case study:' against case-study.md, and run grep -o '\[[^]]*\]' on the message.
- `about-and-next`: case-study-draft.md ends with an 'About' section containing my_product word for word, and case-study-posts.md contains a 'Notes for you' section with 'Folder:' and 'Do this first:' lines. Check it by: grep -n 'About' case-study-draft.md and check my_product appears verbatim after it with grep -F; grep -n -E 'Notes for you|Folder:|Do this first:' case-study-posts.md and expect all three.

## Try it

> Run the case-study-from-transcript autopilot. My product: <one sentence>. I will paste the customer transcript and tell you what the customer agreed to.
