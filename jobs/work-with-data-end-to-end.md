# skillworld job: Work with data, end to end

Workflow `work-with-data-end-to-end`, version 1.0.0.

Clean a spreadsheet and report on it, turn it into a board deck and write your monthly investor update. This is several jobs in a row (1 week, about 45 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Clean and report. Feed `spreadsheet` to spreadsheet and `question` to question. Ask for date_order if dates are ambiguous; never invent data.
   - Use job `messy-spreadsheet-to-report`.
   STOP and ask: Continue, revise, or skip the next one (make the deck)?
2. Make the deck. Feed messy-spreadsheet-to-report/cleaned-data.csv to data_file (else `spreadsheet`) and `question` to question. Ask for target; never invent.
   - Use job `data-to-board-deck`.
   STOP and ask: Continue, revise, or skip the next one (write the update)?
3. Write the update. Feed figures found in data-to-board-deck/analysis.md (if it exists) to figures only after the person confirms month and meaning. Ask for the rest, sender and highlights; never invent. Skippable if they have no investors.
   - Use job `investor-update`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
