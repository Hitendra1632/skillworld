# RUN-NOTES: inherit-a-codebase

Result: ran end to end on `/Users/hitendrakumar/Documents/skillworld/scripts` (8 files, 1,525 lines), read-only. All 4 outputs produced and chained. No scripts executed, nothing outside examples/ modified. The risk list is from reading code only; none of R1-R12 was reproduced.

## Skill fit problems
1. **handoff (step 4) is the wrong tool.** It "compacts the current conversation into a handoff document", has `disable-model-invocation: true`, and saves to the OS temp directory, not the workspace. It does not read files and knows nothing about onboarding. It only worked because I adapted it (tell it to read the 3 files, link instead of copy, add "suggested skills", date stamp, redact). A real user would get a generic chat summary. Biggest mismatch.
2. **security-audit (step 2)** is a heavy multi-agent audit framework (`advise.cjs`, units of ~12 files, 50+ agents for large repos). For a 1.5k-line repo a focused review is right, but the skill's default says run `advise.cjs` for full audits and asks for user approval on network steps. Autopilot should say "focused review, not full audit" and note that Node may be needed.
3. **documentation-and-adrs (step 1)** is about writing ADRs and detecting doc drift, not mapping an unfamiliar codebase. It fit loosely (decisions, conventions, "match the existing convention"). It does not tell the agent how to explore. A mapping/explore skill would fit better.
4. **codebase-design (step 3)** fit well (deep modules, seams), but only receives `architecture.md`; the best suggestions needed `risk-list.md` too.
5. Handoff data flow: step 1 -> 2 -> 3 -> 4 passed cleanly as files. Step 1 output depended on reading the code, which is a `project_path` input only step 1 and 2 declare; step 3 and 4 cannot look at code.

## Recommended autopilot.json changes
- Step `map` (documentation-and-adrs): keep, but goal -> "Explore the code and write architecture.md: purpose, modules, data flow, conventions, oddities, inferred decisions". Add an alternative skill if available that maps code (an explore/onboarding skill).
- Step `risks` (security-audit): goal -> "Focused source-first review of the code for security and reliability risks; do not run bundled scripts; save risk-list.md".
- Step `ideas` (codebase-design): `takes` -> `["project_path", "architecture.md", "risk-list.md"]`.
- Step `guide` (handoff): replace the skill with one that writes onboarding docs (candidate: a documentation or onboarding skill from the engineering vertical), or keep handoff but set goal "Write onboarding-guide.md in the output folder from architecture.md, risk-list.md and improvement-ideas.md (not a chat summary, not the temp dir)". Add `takes` the `project_path`.
- Add a fallback for `guide` and for `map`; currently only `risks` has one (`security-reviewer`).
- Add a note to the autopilot: "read-only: do not modify the project or run its code".
