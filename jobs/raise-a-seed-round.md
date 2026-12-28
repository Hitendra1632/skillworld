# skillworld job: Raise a seed round

Workflow `raise-a-seed-round`, version 1.0.0.

Prepare to raise: model and metrics, a story, an investor deck, a data room, and monthly investor updates. This is several jobs in a row (4 to 6 weeks).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Model and metrics.
   - Use single skill `startup-financial-modeling` (find it in `jobs/skills.md`). This is a guide. Produce the model as a spreadsheet, or as CSV files if a spreadsheet cannot be built.
   - Use single skill `startup-metrics-framework` (find it in `jobs/skills.md`). Write metrics.md.
   STOP and ask: Do the numbers hold up?
2. The story.
   - Use single skill `product-marketing` (find it in `jobs/skills.md`). This is a guide: apply it to write the positioning in story.md.
   - Use single skill `copywriting` (find it in `jobs/skills.md`). Write the investor narrative.
3. Investor deck.
   - Use job `data-to-board-deck`. Hand the autopilot the model, metrics.md and story.md, and ask for an investor deck with Problem, Market, Team and Ask slides. Copy its output into the workflow folder.
   STOP and ask: Happy with the deck?
4. Data room checklist. Draft only. The person and a lawyer review before anything is shared.
   - Use single skill `draft-nda` (find it in `jobs/skills.md`). Draft only.
   - Use single skill `doc-coauthoring` (find it in `jobs/skills.md`). One pass, no interactive stages: data room index and FAQ.
   STOP and ask: Has a lawyer reviewed these drafts, or do you want to stop here for now?
5. Every month: investor update. Repeats monthly.
   - Use job `investor-update`.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
