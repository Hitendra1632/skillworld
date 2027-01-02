# Introduce a candidate to a client

Turn a CV and your notes into a fair one-page summary for your client, with every fact traced and the candidate's own yes on record.

**For:** freelancer · **Time:** 30 min · **Needs:** nothing

## Steps

1. **doc-coauthoring** (anthropics): Check that the candidate said yes.
2. **xlsx** (anthropics): List the facts and where each comes from.
3. **doc-coauthoring** (anthropics): Write the one-page summary.
4. **docx** (anthropics): Make the copy for the client.
5. **copywriting** (coreyhaines31): Write the note to the client.

## Done when

Every check must hold before the job counts as done:

- `files-exist`: If consent-note.md starts with 'Agreed: yes', all five files exist (the Word copy may be candidate-summary-client.md). If it does not, consent-note.md is the only result file (logs and the run record do not count). Check it by: List the folder and read the first line.
- `consent-recorded`: consent-note.md names the client, the job, the date and how the candidate said yes, all from the person's answer; or it records a clear no; or it holds a message asking for it, marked 'Draft, not sent'. Check it by: Compare with the agreed answer.
- `facts-traced`: Every exact_words text in fact-sheet.csv is in the CV, the notes or a later reply from the person, and every fact in the summary has an F number with share yes. Passes if there is no yes yet. Check it by: Search each text with code; compare the numbers.
- `gaps-shown`: Every must-have with nothing found is under 'Not shown yet' in the summary. Passes if there is no yes yet. Check it by: Compare the two lists.
- `private-left-out`: No row with share no appears in candidate-summary.md, the client copy or cover-note.md. Passes if there is no yes yet. Check it by: Search each private fact in the three files.
- `no-ranking`: No file calls the candidate best, perfect or ideal, scores them or compares them with someone else. Check it by: grep -niE 'best|perfect|ideal|score|rank|better than' and read each hit.

## Try it

> Run the candidate-pack autopilot. I will paste the CV, the job and how the candidate said yes.
