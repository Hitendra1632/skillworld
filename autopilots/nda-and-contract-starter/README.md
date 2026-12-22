# NDA starter

Answer a few plain questions and get a Word draft of a confidentiality agreement to take to a lawyer. Not legal advice.

**For:** legal-finance · **Time:** 25 min · **Needs:** code execution

## Steps

1. **doc-coauthoring** (anthropics): Collect the facts of the agreement in one plain table.
2. **draft-nda** (phuryn): Draft the agreement from the facts table.
3. **doc-coauthoring** (anthropics): Read the draft as someone who has never seen it and list what is unclear or still missing.
4. **docx** (anthropics): Turn the draft into a Word file with signature fields and the note at the top.

## Works better connected (optional)

- **Google Drive**: Follows your own earlier agreements and uses the exact company details in them. Without it: Asks you the questions it needs, and you can attach an old agreement.
- **DocuSign or Dropbox Sign**: Can set up an unsent draft with the signature boxes in the right places. Without it: The Word file has blank signature lines you can use in any signing tool.

## Done when

Every check must hold before the job counts as done:

- `docx-exists`: nda.docx exists in ./nda-and-contract-starter-output/, opens as a ZIP and contains word/document.xml with the agreement text. Check it by: unzip -l nda.docx; unzip -p nda.docx word/document.xml and strip the XML tags
- `not-advice-first`: The first paragraph of both nda-draft.md and nda.docx is 'Not legal advice, have a lawyer review this draft before anyone signs.' Check it by: read the first line of nda-draft.md (ignoring a heading marker) and the first w:p of document.xml
- `fields-filled-or-marked`: Every party name, address, signer, signer title, effective date, length and governing law in nda-draft.md equals the value in terms-sheet.md, and every value not given is [ADD]; no '$COMPANY', '$JURISDICTION' or '______' stands where a term should be. Check it by: compare each terms-sheet.md row with the draft; grep -n '\$[A-Z_]' nda-draft.md
- `signature-fields`: nda.docx has a Signature, Name, Title and Date line for each of the two parties, and no signature line is filled in. Check it by: extract the document.xml text and count lines starting 'Signature:' (2) with only underscores after them, and 'Name:', 'Title:', 'Date:' (at least 2 each)
- `docx-matches-draft`: Every non-empty line of nda-draft.md appears in nda.docx. Check it by: strip markdown marks from each line and search for it in the document.xml text
- `lawyer-notes-cover`: Every clause tagged [LEGAL REVIEW REQUIRED] in nda-draft.md has an entry in lawyer-notes.md naming its section number. Check it by: list section numbers holding the tag and grep each in lawyer-notes.md

## Try it

> Run the nda-and-contract-starter autopilot: <who the two sides are and what you want to share>
