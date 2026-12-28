# skillworld job: Idea to shipped app

Workflow `idea-to-shipped-app`, version 1.0.0.

Take an app idea through spec, architecture, building in tested slices, docs and a release, with a post-release fix pass. This is several jobs in a row (2 to 4 weeks, across many sessions).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Spec.
   - Use single skill `idea-refine` (find it in `jobs/skills.md`). Ask at most 3 questions, then write the concept to a file.
   - Use single skill `to-spec` (find it in `jobs/skills.md`). Write spec.md in the workflow folder. Write the result to a file; do not use an issue tracker; never open a pull request, publish or send anything.
   STOP and ask: Approve the spec?
2. Architecture.
   - Use single skill `codebase-design` (find it in `jobs/skills.md`).
   - Use single skill `api-and-interface-design` (find it in `jobs/skills.md`).
   - Use single skill `documentation-and-adrs` (find it in `jobs/skills.md`). Record the key decisions.
   STOP and ask: Approve the architecture?
3. Build one slice. Plan, test first, implement, review. Repeat per slice.
   - Use job `ship-a-feature`. The spec already exists: skip the autopilot's spec step and its pull request and launch steps. Plan one slice, write tests first, implement, review. Write the result to a file; do not use an issue tracker; never open a pull request, publish or send anything.
   STOP and ask: Another slice, or ready for docs and release?
4. Docs. One pass, no interactive stages. Draft the README as a file.
   - Use single skill `doc-coauthoring` (find it in `jobs/skills.md`). README and usage docs.
5. Release plan. Draft the CI configuration and the release checklist as files only. Never create workflows, push or deploy; the person does that.
   - Use single skill `ci-cd-and-automation` (find it in `jobs/skills.md`).
   - Use single skill `shipping-and-launch` (find it in `jobs/skills.md`).
   STOP and ask: Released, and ready for the post-release pass?
6. Post-release fixes.
   - Use single skill `triage` (find it in `jobs/skills.md`). Rank the fixes in a file. Write the result to a file; do not use an issue tracker; never open a pull request, publish or send anything.
   - Use single skill `observability-and-instrumentation` (find it in `jobs/skills.md`). Add the basics to see problems early.

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
