# skillworld job: Ship mobile apps, end to end

Workflow `ship-mobile-apps-end-to-end`, version 1.0.0.

Health-check your mobile app, prepare a release and write the store launch kit, with your yes before anything ships. This is several jobs in a row (2 weeks, about 45 min a day).

Do the stages in order. For each job named in a stage, get its file the same way you got this one (`jobs/<name>.md`) and follow it.
Reuse earlier answers and results, never ask twice, and never invent what is missing. Where a stage says STOP, ask and wait; after the other stages, show the result and carry on only when the person says so.
A plan or a draft is not proof that something was done. If the chat ends, the person says which stage they reached.

STAGES
1. Check the app. Feed `project_path` to project_path. Ask for worries, test_command and crash_export; never invent.
   - Use job `mobile-app-health-check`.
   STOP and ask: Continue, revise, or skip the next one (prepare the release)?
2. Prepare the release. Feed `project_path` to project_path, with mobile-app-health-check/fix-report.md as context. Health-check fixes may sit on a copy or branch: first ask whether they are in the code being released; release notes list only what git or the person shows. Ask for release_goal, since, screen_captures and platforms; never invent. Nothing is submitted without a yes.
   - Use job `ship-a-mobile-release`.
   STOP and ask: Continue, revise, or skip the next one (store launch kit)?
3. Store launch kit. Feed `app_brief` to app_brief and, if the release stage ran, ship-a-mobile-release/store-listing.md to app_name and platforms and ship-a-mobile-release/screenshot-plan.md to screens (confirmed); otherwise ask. Ask for rivals, date, price and real_proof; never invent. Skippable if not a new launch.
   - Use job `app-store-launch-kit`.
   STOP and ask: Are you done, or should this be revised?

FINAL CHECK
Each job's own final check, then tell the person which stages are done, skipped or still open.
