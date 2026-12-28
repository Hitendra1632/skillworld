# skillworld job: Thesis or long paper

Workflow `thesis-or-long-paper`, version 1.0.0.

Take a long paper from question to defence: scope, sources, outline, chapter by chapter writing, polish and a presentation. This is several jobs in a row (Several weeks, many sessions).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Question and scope.
   - Use single skill `interview-me` (find it in `jobs/skills.md`). Sharpen the question and what is out of scope.
   STOP and ask: Is the scope right?
2. Sources. Look sources up, then review them. The person must confirm the sources are real before anything is evaluated or cited.
   - Use single skill `paper-lookup` (find it in `jobs/skills.md`).
   - Use single skill `literature-review` (find it in `jobs/skills.md`).
   STOP and ask: Have you checked that these sources are real and relevant?
3. Outline.
   - Use single skill `research-paper-writing` (find it in `jobs/skills.md`). Outline only, no chapters yet. Keep only the general writing rules; ignore machine-learning-specific parts.
   STOP and ask: Approve the outline?
4. Write one chapter.
   - Use single skill `research-paper-writing` (find it in `jobs/skills.md`). One chapter at a time. Keep only the general writing rules; ignore machine-learning-specific parts.
   STOP and ask: Another chapter, or ready to polish?
5. Polish and citations.
   - Use job `make-writing-human`. Copy the autopilot's output back into the workflow folder.
   - Use single skill `literature-review` (find it in `jobs/skills.md`). Check that every claim has a source in sources.md.
6. Slides and defence prep.
   - Use single skill `presenting-conference-talks` (find it in `jobs/skills.md`). Keep the general talk-structure rules; ignore Beamer-specific parts.
   - Use single skill `pptx` (find it in `jobs/skills.md`). If a .pptx cannot be built, write a slide-by-slide outline instead.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
