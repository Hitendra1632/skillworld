# skillworld job: Build software, end to end

Workflow `build-software-end-to-end`, version 1.0.0.

Map a codebase, fix a bug with tests, ship a feature, review it, document it and run a security check. This is several jobs in a row (2 weeks, about 1 hour a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Map the code. Feed `project_path` to project_path. Ask for threat_model; never invent facts about the code.
   - Use job `inherit-a-codebase`.
   STOP and ask: Continue, revise, or skip the next one (fix a bug)?
2. Fix a bug. Feed `project_path` to project_location and `test_command` to test_command, with inherit-a-codebase/risk-list.md as context. Ask for bug_report; never invent. Skippable if there is no bug.
   - Use job `bug-to-fix-with-tests`.
   STOP and ask: Continue, revise, or skip the next one (ship a feature)?
3. Ship a feature. Feed `project_path` and `test_command` to the same inputs, with inherit-a-codebase/architecture.md as context. Ask for feature_request; never invent. Skippable if there is no feature.
   - Use job `ship-a-feature`.
   STOP and ask: Continue, revise, or skip the next one (review the change)?
4. Review the change. Feed `project_path` to project_location, `test_command` to test_command (ask if blank), ship-a-feature/spec.md to change_goal and the diffs listed in ship-a-feature/code-and-tests.md to change (new code may not be in `project_path` yet); if there is no feature but a bug was fixed, use bug-to-fix-with-tests/root-cause.md and the diff in its fix-notes.md instead. Otherwise ask, never invent. Skippable if there is no change.
   - Use job `pr-review-and-cleanup`.
   STOP and ask: Continue, revise, or skip the next one (document the api)?
5. Document the API. Feed `project_path` to code_location, with inherit-a-codebase/architecture.md as context. Ask for public_functions and audience; never invent. Skippable if nothing is public.
   - Use job `api-docs-from-code`.
   STOP and ask: Continue, revise, or skip the next one (check before launch)?
6. Check before launch. Feed `project_path` to project_path and inherit-a-codebase/risk-list.md to worries. Ask for app_description and launch_setup; never invent. Skippable if it is not a web app.
   - Use job `pre-launch-security-check`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
