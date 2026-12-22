# Win a client

Understand the client, set a price, shape the offer and write a proposal and NDA draft.

**For:** freelancer · **Time:** 45 min · **Needs:** code execution, python-docx or node docx (optional; .md outline if missing)

## Steps

1. **customer-research** (coreyhaines31): Turn the client's notes into clear conclusions about what they need.
2. **offers** (coreyhaines31): Shape a clear offer: scope, plus only the extras and guarantee the freelancer stated.
3. **pricing** (coreyhaines31): Set a price and options for the work.
4. **doc-coauthoring** (anthropics): Write the proposal.
5. **docx** (anthropics): Produce the proposal as a Word document.
6. **draft-nda** (phuryn): Draft a confidentiality agreement (NDA) where both sides keep each other's information private, for a lawyer to review.

## Works better connected (optional)

- **HubSpot**: Uses the deal history and contact notes. Without it: Uses your discovery notes.
- **Gmail**: Saves the cover email as a draft. Without it: Writes the cover email to a file.
- **Google Drive**: Reuses your past proposals and terms. Without it: Uses the pricing and terms you type.

## Done when

Every check must hold before the job counts as done:

- `outputs-exist`: client-insights.md, pricing.md, offer.md, proposal.md and nda-draft.md exist and are non-empty in win-a-client-output/, and either proposal.docx exists or proposal-outline.md exists with the Word-file fallback line at its top. Check it by: Run ls -l in <pwd>/win-a-client-output/ and confirm each file has size above 0; if proposal.docx is missing, head -1 proposal-outline.md must read 'Word file could not be made on this computer. Paste this into Word or Google Docs.'
- `insights-headings`: client-insights.md contains the headings 'What the brief says', 'Best guesses' and 'Questions to ask the client', every best guess is labelled Likely, Possible or Unknown, and the words hypothesis, confidence and discovery do not appear. Check it by: grep -c for each of the three headings (each must be 1 or more); grep -Eic 'hypothesis|confidence|discovery' client-insights.md must print 0; grep -Ec 'Likely|Possible|Unknown' must be 1 or more.
- `proposal-last-line`: The last non-empty line of proposal.md is exactly 'Draft for the freelancer to review before sending.' and the freelancer's name (my_name) appears in the header and the About section only. Check it by: tail -n 3 proposal.md and confirm the final non-empty line matches exactly; grep -n the my_name value in proposal.md and confirm every hit is in the header or the About section.
- `confirm-markers-honest`: Every [to confirm] in proposal.md, pricing.md and offer.md sits on an item the user's inputs did not state (the line 'Rows marked [to confirm] are still open.' is allowed only when a table row is marked), and no figure or term the user gave in pricing_info or terms_info is marked [to confirm]. Check it by: grep -n '\[to confirm\]' proposal.md pricing.md offer.md; for each hit compare against the pricing_info and terms_info text the user gave; if pricing_info was 'skip' the price must be [to confirm].
- `numbers-match-inputs`: Every price, deposit or split, number of correction rounds, support length and freelancer start or finish date in pricing.md and proposal.md appears in pricing_info, terms_info or a change the user asked for, and no hourly rate appears behind a fixed price. Check it by: List only prices, deposit or split figures, correction rounds, support length and dates in pricing.md and proposal.md, and confirm each is in pricing_info, terms_info or a change the user asked for; a date stated as the client's wish may come from client_info or discovery_notes. Ignore other numbers if they appear in client_info, discovery_notes or my_services. Then grep -Ei 'per hour|hourly|/hr' on both files must print nothing when the input price is fixed.
- `no-invented-facts`: No quote, feature, deliverable, size word (small, large) or extra appears in the outputs that is absent from client_info, discovery_notes, my_services, pricing_info, terms_info and the changes the user asked for at a pause; client-insights.md mentions the user's notes only if discovery_notes was given. Check it by: grep -Ei '"' client-insights.md and confirm each quoted text exists in the inputs; grep -Eiw 'small|large|tier' across all .md outputs and confirm every hit is in the inputs; compare listed deliverables in offer.md and proposal.md line by line against client_info, discovery_notes, my_services, pricing_info, terms_info and the changes the user asked for at a pause.
- `proposal-docx-matches`: proposal.docx (or proposal-outline.md) contains every heading of proposal.md and the full pricing table. Check it by: Read word/document.xml from proposal.docx with Python's built-in zipfile (no python-docx needed); join the <w:t> text of each paragraph and confirm every # heading of proposal.md is present; the count of <w:tr> rows must equal the table lines in proposal.md minus the |---| separator lines. If there is no docx, grep '^#' proposal-outline.md and compare its headings and table rows with proposal.md.
- `nda-draft-rules`: nda-draft.md starts with 'Draft for a qualified lawyer to review. This is not legal advice.', unknown facts are square-bracket blanks such as [DATE] and the word 'placeholder' does not appear. Check it by: head -n 1 nda-draft.md must equal the required line; grep -c '\[' nda-draft.md must be 1 or more when nda_details was 'skip'; grep -ic placeholder nda-draft.md must print 0.

## Try it

> Run the win-a-client autopilot. The client is: <describe the client>
