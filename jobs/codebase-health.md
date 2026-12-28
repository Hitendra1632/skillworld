# skillworld job: Codebase health programme

Workflow `codebase-health`, version 1.0.0.

Map and audit a codebase, rank the risks, fix them in test-first batches, tighten CI and docs, and report health every month. This is several jobs in a row (1 month, then monthly).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Map and audit. Copy the autopilot's output files into the workflow folder.
   - Use job `inherit-a-codebase`.
2. Risk-ranked backlog. Combine the risks into one ordered list.
   - Use single skill `triage` (find it in `jobs/skills.md`). Rank the risks into one ordered list. Write the result to a file; do not use an issue tracker; never open a pull request, publish or send anything.
   - Use single skill `security-audit` (find it in `jobs/skills.md`). Read-only review; save findings to a file.
   STOP and ask: Approve the order of work?
3. Fix one batch. Tests first, one small batch at a time.
   - Use single skill `test-driven-development` (find it in `jobs/skills.md`). Write failing tests for this batch, then the fix, then show the tests pass. Write the result to a file; do not use an issue tracker; never open a pull request, publish or send anything.
   - Use single skill `code-simplification` (find it in `jobs/skills.md`). Only where the tests already pass.
   STOP and ask: Another batch, or on to CI and docs?
4. CI and docs. One pass, no interactive stages. Draft CI and docs as files only. Never create workflows or push.
   - Use single skill `ci-cd-and-automation` (find it in `jobs/skills.md`).
   - Use single skill `documentation-and-adrs` (find it in `jobs/skills.md`).
5. Every month: health report. Repeats monthly.
   - Use single skill `doc-coauthoring` (find it in `jobs/skills.md`). One pass: a one-page report of what was fixed, what is still risky and what is next.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
